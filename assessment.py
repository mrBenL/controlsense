"""
ControlSense — Assessment Module
Handles document-level policy gap assessment:
  - Framework category definitions (NIST CSF 2.0, CIS 18)
  - Control statement extraction from ingested document chunks
  - Result aggregation (intended vs. unintended coverage)
  - HTML rendering for assessment output
  - CSV gap register export
"""

import csv
import html
import io
import tempfile
from pathlib import Path

# ── Framework definitions ──────────────────────────────────────────────────────

NIST_CSF_FUNCTIONS = {
    "GOVERN": [
        ("GV.OC", "Organizational Context"),
        ("GV.RM", "Risk Management Strategy"),
        ("GV.RR", "Roles, Responsibilities & Authorities"),
        ("GV.PO", "Policy"),
        ("GV.OV", "Oversight"),
        ("GV.SC", "Supply Chain Risk Management"),
    ],
    "IDENTIFY": [
        ("ID.AM", "Asset Management"),
        ("ID.RA", "Risk Assessment"),
        ("ID.IM", "Improvement"),
    ],
    "PROTECT": [
        ("PR.AA", "Identity Mgmt, Authentication & Access Control"),
        ("PR.AT", "Awareness & Training"),
        ("PR.DS", "Data Security"),
        ("PR.PS", "Platform Security"),
        ("PR.IR", "Technology Infrastructure Resilience"),
    ],
    "DETECT": [
        ("DE.CM", "Continuous Monitoring"),
        ("DE.AE", "Adverse Event Analysis"),
    ],
    "RESPOND": [
        ("RS.MA", "Incident Management"),
        ("RS.AN", "Incident Analysis"),
        ("RS.CO", "Incident Response Reporting & Communication"),
        ("RS.MI", "Incident Mitigation"),
    ],
    "RECOVER": [
        ("RC.RP", "Incident Recovery Plan Execution"),
        ("RC.CO", "Incident Recovery Communication"),
    ],
}

CIS_18_CONTROLS = [
    ("CIS 1",  "Inventory & Control of Enterprise Assets"),
    ("CIS 2",  "Inventory & Control of Software Assets"),
    ("CIS 3",  "Data Protection"),
    ("CIS 4",  "Secure Configuration"),
    ("CIS 5",  "Account Management"),
    ("CIS 6",  "Access Control Management"),
    ("CIS 7",  "Continuous Vulnerability Management"),
    ("CIS 8",  "Audit Log Management"),
    ("CIS 9",  "Email & Web Browser Protections"),
    ("CIS 10", "Malware Defenses"),
    ("CIS 11", "Data Recovery"),
    ("CIS 12", "Network Infrastructure Management"),
    ("CIS 13", "Network Monitoring & Defense"),
    ("CIS 14", "Security Awareness & Skills Training"),
    ("CIS 15", "Service Provider Management"),
    ("CIS 16", "Application Software Security"),
    ("CIS 17", "Incident Response Management"),
    ("CIS 18", "Penetration Testing"),
]

FUNCTION_COLORS = {
    "GOVERN":   "#6d28d9",
    "IDENTIFY": "#1d4ed8",
    "PROTECT":  "#065f46",
    "DETECT":   "#b45309",
    "RESPOND":  "#b91c1c",
    "RECOVER":  "#0369a1",
}

# Build checkbox choices for Gradio
def nist_choices(function: str) -> list[str]:
    return [f"{code} — {name}" for code, name in NIST_CSF_FUNCTIONS[function]]

def cis_choices() -> list[str]:
    return [f"{code} — {name}" for code, name in CIS_18_CONTROLS]

def get_code(choice_str: str) -> str:
    """Extract 'PR.AA' from 'PR.AA — Identity Mgmt...'"""
    return choice_str.split(" — ")[0].strip()


# ── Document chunk retrieval ───────────────────────────────────────────────────

def get_doc_chunks(doc_name: str) -> list[str]:
    """Retrieve all text chunks for a specific document from ChromaDB."""
    try:
        from rag.retriever import ControlSenseRetriever
        r = ControlSenseRetriever()
        if not r.has_documents():
            return []
        results = r.collection.get(
            where={"source": doc_name},
            include=["documents"],
        )
        return results.get("documents", [])
    except Exception as e:
        print(f"  Chunk retrieval error: {e}")
        return []


def get_ingested_sources() -> list[str]:
    """Return list of document names currently in the ChromaDB store."""
    try:
        from rag.retriever import ControlSenseRetriever
        r = ControlSenseRetriever()
        return r.source_list()
    except Exception:
        return []


# ── Control statement extraction ───────────────────────────────────────────────

CONTROL_KEYWORDS = [
    "shall", "must", "is required", "are required",
    "is prohibited", "are prohibited", "will be", "should be",
]

def extract_controls(chunks: list[str], min_length: int = 25) -> list[str]:
    """
    Extract candidate control statements from document chunks.
    Uses keyword heuristics — looks for 'shall', 'must', 'is required', etc.
    Returns deduplicated list of control statements.
    """
    import re
    candidates = []

    for chunk in chunks:
        # Split on sentence boundaries (rough but effective)
        sentences = re.split(r"(?<=[.!?])\s+", chunk)
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) < min_length:
                continue
            lower = sentence.lower()
            if any(kw in lower for kw in CONTROL_KEYWORDS):
                # Clean up: remove leading list markers like "4.1.1" or "•"
                cleaned = re.sub(r"^[\d\.]+\s+", "", sentence).strip()
                cleaned = re.sub(r"^[•\-\*]\s+", "", cleaned).strip()
                if len(cleaned) >= min_length:
                    candidates.append(cleaned)

    # Deduplicate preserving order
    seen: set[str] = set()
    unique: list[str] = []
    for c in candidates:
        key = c.lower()[:120]
        if key not in seen:
            seen.add(key)
            unique.append(c)

    return unique


# ── Control quality filtering ─────────────────────────────────────────────────

# Governance subjects — at least one must appear in a real control statement
GOVERNANCE_SUBJECTS = [
    "organization", "user", "employee", "account", "system",
    "data", "access", "vendor", "third-party", "third party",
    "administrator", "personnel", "staff", "contractor",
    "privileged", "password", "authentication", "network",
    "device", "endpoint", "information", "asset", "role",
]

# Patterns that identify enforcement/procedural/definitional language —
# not security controls worth analyzing
NON_CONTROL_PATTERNS = [
    "shall be reported to",
    "may result in",
    "disciplinary action",
    "is responsible for investigating",
    "at expiration and may be renewed",
    "up to and including termination",
    "the purpose of this",
    "this policy applies to",
    "this policy establishes",
    "the following definitions",
    "is defined as",
    "means the ability",
    "refers to the",
    "the process of verifying",
    "the process of granting",
    "the principle that",
    "shall be subject to the following",
    "subject to the following controls",
    "in accordance with the following",
    "are subject to the following",
    "shall be established through",
]


def filter_controls(controls: list[str]) -> tuple[list[str], list[dict]]:
    """
    Split extracted controls into analyzable and filtered lists.

    Filters out:
    - Controls too short to produce meaningful analysis (< 12 words)
    - Sentences with no governance subject
    - Enforcement, procedural, and definitional clauses

    Returns:
        analyzable: list of control strings ready for analysis
        filtered:   list of dicts {text, clean, reason} explaining each exclusion
    """
    import re as _re
    analyzable: list[str] = []
    filtered:   list[dict] = []

    for control in controls:
        # Strip context prefix for evaluation only
        clean = _re.sub(r"^\[.*?\]\s*", "", control).strip()
        lower = clean.lower()
        word_ct = len(clean.split())

        # Check 1: Minimum word count
        if word_ct < 12:
            filtered.append({
                "text":   control,
                "clean":  clean,
                "reason": f"Too short ({word_ct} words) — insufficient substance for analysis",
            })
            continue

        # Check 2: Must contain at least one governance subject
        has_subject = any(s in lower for s in GOVERNANCE_SUBJECTS)
        if not has_subject:
            filtered.append({
                "text":   control,
                "clean":  clean,
                "reason": "No governance subject found (organization/user/system/access/data/etc.)",
            })
            continue

        # Check 3: Skip known non-control language patterns
        matched = next((p for p in NON_CONTROL_PATTERNS if p in lower), None)
        if matched:
            filtered.append({
                "text":   control,
                "clean":  clean,
                "reason": "Enforcement, procedural, or definitional clause — not a security control",
            })
            continue

        analyzable.append(control)

    return analyzable, filtered


def strip_context_prefix(control: str) -> str:
    """
    Remove [Section > Subsection] heading context prefix before sending
    the control text to the model. The prefix helps retrieval but
    confuses the model's analysis — strip it for clean inference input.
    """
    import re as _re
    # Strip [Section > Name] prefix
    text = _re.sub(r"^[^\]]*\]\s*", "", control).strip()
    # Strip leading section numbers e.g. "4.1.1 " or "4.5 "
    text = _re.sub(r"^\d+\.\d+(\.\d+)?\s+", "", text).strip()
    return text


# ── Result aggregation ─────────────────────────────────────────────────────────

def matches_selection(mapping_category: str, selection_code: str) -> bool:
    """
    True if a mapping category matches a selection code.
    'PR.AA-05'.matches('PR.AA') → True
    'CIS 5.2'.matches('CIS 5') → True
    """
    cat = mapping_category.strip().lower()
    sel = selection_code.strip().lower()
    return cat == sel or cat.startswith(sel + "-") or cat.startswith(sel + ".")


def aggregate_results(
    results: list[dict],
    selected_choices: list[str],
) -> dict:
    """
    Aggregate per-control analysis results into document-level assessment.

    Args:
        results: List of {control, analysis_result} dicts
        selected_choices: List of "CODE — Description" strings from checkboxes

    Returns:
        {
            "intended":     {choice_str: {code, found, controls, gaps, confidences}},
            "not_addressed": [choice_str, ...],
            "unintended":   {cat_key: {framework, category, function, controls, gaps}},
            "all_gaps":     [str, ...],  (deduplicated, frequency-ranked)
            "total_controls": int,
        }
    """
    selected_codes = [get_code(c) for c in selected_choices]

    # Build raw coverage map from all results
    coverage: dict[str, dict] = {}
    for r in results:
        analysis = r.get("analysis", {}).get("analysis", {})
        if not isinstance(analysis, dict) or "error" in analysis:
            continue
        mappings = analysis.get("framework_mappings", [])
        gaps     = analysis.get("gaps_identified", [])
        control  = r.get("control", "")

        for m in mappings:
            cat = m.get("category", "").strip()
            fw  = m.get("framework", "").strip()
            fn  = m.get("function", "").strip().upper()
            key = f"{fw}||{cat}"

            if key not in coverage:
                coverage[key] = {
                    "framework":   fw,
                    "category":    cat,
                    "function":    fn,
                    "controls":    [],
                    "gaps":        [],
                    "confidences": [],
                }
            coverage[key]["controls"].append(control[:100])
            coverage[key]["gaps"].extend(gaps)
            coverage[key]["confidences"].append(float(m.get("confidence", 0)))

    # ── Intended: what was selected and whether it was found ──────────────────
    intended: dict[str, dict] = {}
    not_addressed: list[str] = []

    for choice in selected_choices:
        code = get_code(choice)
        matched = {k: v for k, v in coverage.items()
                   if matches_selection(v["category"], code)}
        if matched:
            # Merge all matched entries
            merged_controls: list[str] = []
            merged_gaps:     list[str] = []
            merged_confs:    list[float] = []
            merged_fn = ""
            for entry in matched.values():
                merged_controls.extend(entry["controls"])
                merged_gaps.extend(entry["gaps"])
                merged_confs.extend(entry["confidences"])
                merged_fn = entry["function"]

            intended[choice] = {
                "code":        code,
                "found":       True,
                "function":    merged_fn,
                "controls":    list(set(merged_controls)),
                "gaps":        merged_gaps,
                "avg_conf":    sum(merged_confs) / len(merged_confs) if merged_confs else 0,
                "gap_count":   len(merged_gaps),
                "status":      "Fully Addressed" if len(merged_gaps) == 0 else "Partial",
            }
        else:
            not_addressed.append(choice)
            intended[choice] = {
                "code":      code,
                "found":     False,
                "function":  "",
                "controls":  [],
                "gaps":      [],
                "avg_conf":  0,
                "gap_count": 0,
                "status":    "Not Addressed",
            }

    # ── Unintended: what was found but NOT selected ────────────────────────────
    unintended: dict[str, dict] = {}
    for key, data in coverage.items():
        cat = data["category"]
        is_intended = any(matches_selection(cat, c) for c in selected_codes)
        if not is_intended:
            unintended[key] = data

    # ── All gaps ranked by frequency ───────────────────────────────────────────
    from collections import Counter
    gap_counter: Counter = Counter()
    for r in results:
        analysis = r.get("analysis", {}).get("analysis", {})
        if isinstance(analysis, dict):
            for g in analysis.get("gaps_identified", []):
                # Use first 80 chars as key for frequency counting
                gap_counter[g[:80]] += 1

    all_gaps = [
        {"text": text, "count": count}
        for text, count in gap_counter.most_common(15)
    ]

    return {
        "intended":       intended,
        "not_addressed":  not_addressed,
        "unintended":     unintended,
        "all_gaps":       all_gaps,
        "total_controls": len(results),
        "total_gaps":     sum(len(r.get("analysis", {}).get("analysis", {})
                                  .get("gaps_identified", []))
                              for r in results),
    }


# ── HTML rendering ─────────────────────────────────────────────────────────────

def e(text) -> str:
    return html.escape(str(text))


ASSESSMENT_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap');

.as-wrap * { box-sizing: border-box; margin: 0; padding: 0; }
.as-wrap {
  font-family: 'IBM Plex Sans', sans-serif;
  color: #0f172a; line-height: 1.6;
  padding: 4px 0;
}

/* ── Summary bar ── */
.as-summary {
  display: grid; grid-template-columns: repeat(4, 1fr);
  gap: 12px; margin-bottom: 24px;
}
.as-summary-card {
  padding: 14px 16px; border-radius: 8px;
  border: 1px solid #e2e8f0; background: white;
  text-align: center;
}
.as-summary-num {
  font-size: 28px; font-weight: 700;
  font-family: 'IBM Plex Mono', monospace;
  line-height: 1;
}
.as-summary-label {
  font-size: 11px; font-weight: 500; color: #64748b;
  letter-spacing: 0.05em; text-transform: uppercase;
  margin-top: 4px;
}
.as-num-total   { color: #0f172a; }
.as-num-partial { color: #f59e0b; }
.as-num-missed  { color: #ef4444; }
.as-num-extra   { color: #6d28d9; }

/* ── Sections ── */
.as-section { margin-bottom: 24px; }
.as-section-head {
  display: flex; align-items: center; gap: 10px;
  padding: 12px 16px; background: #f8fafc;
  border: 1px solid #e2e8f0; border-radius: 8px 8px 0 0;
  border-bottom: none;
}
.as-section-icon { font-size: 14px; color: #64748b; }
.as-section-title { font-size: 13px; font-weight: 600; color: #0f172a; flex: 1; }
.as-count {
  font-size: 11px; font-weight: 600;
  background: #e2e8f0; color: #475569;
  padding: 2px 8px; border-radius: 10px;
  font-family: 'IBM Plex Mono', monospace;
}

/* ── Coverage rows ── */
.as-coverage-list {
  border: 1px solid #e2e8f0; border-radius: 0 0 8px 8px;
  overflow: hidden;
}
.as-coverage-row {
  display: grid; grid-template-columns: 180px 1fr 120px 80px;
  gap: 12px; align-items: center;
  padding: 12px 16px;
  border-bottom: 1px solid #f1f5f9;
  background: white;
}
.as-coverage-row:last-child { border-bottom: none; }
.as-coverage-row.as-missed { background: #fff5f5; }
.as-coverage-row.as-partial { background: #fffbeb; }
.as-coverage-row.as-found { background: #f0fdf4; }
.as-coverage-row.as-extra { background: #faf5ff; }

.as-cat-code {
  font-family: 'IBM Plex Mono', monospace;
  font-size: 12px; font-weight: 600; color: #0f172a;
}
.as-fn-badge {
  font-size: 10px; font-weight: 600; color: white;
  padding: 2px 6px; border-radius: 3px;
  letter-spacing: 0.06em; text-transform: uppercase;
  margin-left: 6px;
}
.as-gap-count { font-size: 12px; color: #64748b; }
.as-gap-count strong { color: #dc2626; }
.as-ctrl-count { font-size: 12px; color: #64748b; }
.as-status-badge {
  font-size: 11px; font-weight: 600;
  padding: 3px 10px; border-radius: 12px;
  text-align: center;
}
.as-status-full    { background: #dcfce7; color: #166534; }
.as-status-partial { background: #fef3c7; color: #92400e; }
.as-status-missed  { background: #fee2e2; color: #991b1b; }
.as-status-extra   { background: #ede9fe; color: #5b21b6; }

/* ── Top gaps ── */
.as-gap-list { border: 1px solid #e2e8f0; border-radius: 0 0 8px 8px; }
.as-gap-item {
  display: flex; align-items: flex-start; gap: 12px;
  padding: 10px 16px; border-bottom: 1px solid #f1f5f9;
  background: white;
}
.as-gap-item:last-child { border-bottom: none; }
.as-gap-rank {
  min-width: 24px; height: 24px;
  background: #fef3c7; color: #92400e;
  border-radius: 50%; font-size: 11px; font-weight: 700;
  display: flex; align-items: center; justify-content: center;
  flex-shrink: 0; margin-top: 1px;
}
.as-gap-text { font-size: 12px; color: #1e293b; line-height: 1.6; flex: 1; }
.as-gap-freq {
  font-size: 11px; color: #94a3b8;
  font-family: 'IBM Plex Mono', monospace;
  flex-shrink: 0; margin-top: 2px;
}

/* ── Summary paragraph ── */
.as-summary-para {
  padding: 16px 20px;
  background: #f0f9ff;
  border: 1px solid #bae6fd;
  border-left: 4px solid #0369a1;
  border-radius: 6px;
  font-size: 13px; line-height: 1.8; color: #0c4a6e;
  margin-bottom: 24px;
}
.as-summary-para strong { color: #0369a1; }

/* ── Empty state ── */
.as-empty {
  padding: 40px 20px;
  text-align: center;
  color: #94a3b8;
  font-size: 13px;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
}
</style>
"""


def render_assessment_html(aggregated: dict, doc_name: str) -> str:
    """Render the full assessment results as HTML."""
    if not aggregated:
        return f"""
        {ASSESSMENT_CSS}
        <div class="as-wrap">
          <div class="as-empty">No assessment results yet. Select framework categories and click Scan for Gaps.</div>
        </div>"""

    intended     = aggregated.get("intended", {})
    not_addressed = aggregated.get("not_addressed", [])
    unintended   = aggregated.get("unintended", {})
    all_gaps     = aggregated.get("all_gaps", [])
    total_ctrl   = aggregated.get("total_controls", 0)
    total_gaps   = aggregated.get("total_gaps", 0)

    n_selected  = len(intended)
    n_partial   = sum(1 for d in intended.values() if d["status"] == "Partial")
    n_missed    = len(not_addressed)
    n_full      = sum(1 for d in intended.values() if d["status"] == "Fully Addressed")
    n_unintended = len(unintended)

    lines = [ASSESSMENT_CSS, '<div class="as-wrap">']

    # ── Summary cards ──────────────────────────────────────────────────────────
    lines.append(f"""
    <div class="as-summary">
      <div class="as-summary-card">
        <div class="as-summary-num as-num-total">{total_ctrl}</div>
        <div class="as-summary-label">Controls Analyzed</div>
      </div>
      <div class="as-summary-card">
        <div class="as-summary-num as-num-partial">{n_partial}</div>
        <div class="as-summary-label">Partially Addressed</div>
      </div>
      <div class="as-summary-card">
        <div class="as-summary-num as-num-missed">{n_missed}</div>
        <div class="as-summary-label">Not Addressed</div>
      </div>
      <div class="as-summary-card">
        <div class="as-summary-num as-num-extra">{n_unintended}</div>
        <div class="as-summary-label">Additional (verify)</div>
      </div>
    </div>""")

    # ── Summary paragraph ──────────────────────────────────────────────────────
    doc_short = e(doc_name)
    if n_missed == 0 and n_partial == 0:
        verdict = "shows no gaps in the selected framework categories"
    elif n_missed > 0 and n_full == 0:
        verdict = f"does not fully address any of the {n_selected} selected framework categories"
    else:
        verdict = (f"partially addresses {n_partial} of {n_selected} selected "
                   f"framework categories and misses {n_missed} entirely")

    lines.append(f"""
    <div class="as-summary-para">
      <strong>{doc_short}</strong> was analyzed against {n_selected} selected framework
      categories across {total_ctrl} extracted control statements.
      The policy {verdict}.
      {total_gaps} total gaps were identified across all controls.
      {f"The tool also suggested {n_unintended} additional framework areas outside the selected scope. These are model-generated and should be verified before relying on them." if n_unintended > 0 else ""}
    </div>""")

    # ── Intended coverage ──────────────────────────────────────────────────────
    lines.append(f"""
    <div class="as-section">
      <div class="as-section-head">
        <span class="as-section-icon">◎</span>
        <span class="as-section-title">Intended Coverage — Selected Framework Areas</span>
        <span class="as-count">{n_selected}</span>
      </div>
      <div class="as-coverage-list">""")

    for choice, data in intended.items():
        code     = data["code"]
        status   = data["status"]
        fn       = data.get("function", "")
        gap_ct   = data["gap_count"]
        ctrl_ct  = len(data["controls"])
        fn_color = FUNCTION_COLORS.get(fn, "#475569")

        if status == "Not Addressed":
            row_class    = "as-missed"
            status_class = "as-status-missed"
        elif status == "Fully Addressed":
            row_class    = "as-found"
            status_class = "as-status-full"
        else:
            row_class    = "as-partial"
            status_class = "as-status-partial"

        fn_badge = (f'<span class="as-fn-badge" style="background:{fn_color}">{e(fn)}</span>'
                    if fn else "")
        gap_text = (f"<strong>{gap_ct}</strong> gaps" if gap_ct > 0
                    else '<span style="color:#22c55e">No gaps found</span>')

        lines.append(f"""
        <div class="as-coverage-row {row_class}">
          <div>
            <span class="as-cat-code">{e(code)}</span>
            {fn_badge}
          </div>
          <div class="as-gap-count">{gap_text} across {ctrl_ct} control(s)</div>
          <div></div>
          <div><span class="as-status-badge {status_class}">{e("No Gaps in Scope" if status == "Fully Addressed" else status)}</span></div>
        </div>""")

    lines.append("</div></div>")

    # ── Unintended coverage ────────────────────────────────────────────────────
    if unintended:
        lines.append(f"""
        <div class="as-section">
          <div class="as-section-head">
            <span class="as-section-icon">◈</span>
            <span class="as-section-title">Also Detected, Outside Selected Scope (verify)</span>
            <span class="as-count">{len(unintended)}</span>
          </div>
          <div class="as-coverage-list">""")

        for key, data in unintended.items():
            cat      = e(data["category"])
            fw       = e(data["framework"])
            fn       = data.get("function", "")
            ctrl_ct  = len(set(data["controls"]))
            fn_color = FUNCTION_COLORS.get(fn, "#475569")
            fn_badge = (f'<span class="as-fn-badge" style="background:{fn_color}">{e(fn)}</span>'
                        if fn else "")

            lines.append(f"""
            <div class="as-coverage-row as-extra">
              <div>
                <span class="as-cat-code">{cat}</span>
                {fn_badge}
              </div>
              <div class="as-ctrl-count">{fw} — detected in {ctrl_ct} control(s)</div>
              <div></div>
              <div><span class="as-status-badge as-status-extra">Verify</span></div>
            </div>""")

        lines.append("</div></div>")

    # ── Top gaps ───────────────────────────────────────────────────────────────
    if all_gaps:
        lines.append(f"""
        <div class="as-section">
          <div class="as-section-head">
            <span class="as-section-icon">⚠</span>
            <span class="as-section-title">Most Frequent Gaps Across All Controls</span>
            <span class="as-count">{len(all_gaps)}</span>
          </div>
          <div class="as-gap-list">""")

        for i, gap in enumerate(all_gaps[:10], 1):
            freq = gap["count"]
            text = e(gap["text"])
            freq_label = f"×{freq}" if freq > 1 else ""
            lines.append(f"""
            <div class="as-gap-item">
              <div class="as-gap-rank">{i}</div>
              <div class="as-gap-text">{text}</div>
              <div class="as-gap-freq">{freq_label}</div>
            </div>""")

        lines.append("</div></div>")

    lines.append("</div>")  # close as-wrap
    return "\n".join(lines)


# ── CSV export ─────────────────────────────────────────────────────────────────

def export_gap_register(
    results: list[dict],
    aggregated: dict,
    doc_name: str,
    out_path: str = None,
) -> str:
    """
    Generate a CSV gap register from assessment results.
    If out_path is provided, writes there directly.
    Otherwise writes to a temp file.
    Returns the file path.
    """
    if out_path:
        import io as _io
        tmp = open(out_path, "w", newline="", encoding="utf-8-sig")
    else:
        tmp = tempfile.NamedTemporaryFile(
            mode="w", suffix=".csv", delete=False,
            prefix=f"controlsense_gap_register_",
            newline="",
            encoding="utf-8-sig",
        )

    writer = csv.writer(tmp)
    writer.writerow([
        "Document", "Control Statement",
        "Framework", "Category", "Function", "Confidence", "Band", "Tier",
        "Gap", "Remediation",
        "Risk Likelihood", "Risk Impact", "Risk Owner",
        "Mode Used",
    ])

    def band(score: float) -> str:
        if score >= 0.90: return "Confirmed"
        if score >= 0.75: return "Strong"
        if score >= 0.60: return "Probable"
        return "Speculative"

    for r in results:
        control  = r.get("control", "")
        ar       = r.get("analysis", {})
        analysis = ar.get("analysis", {})
        mode     = ar.get("mode", "standard")

        if not isinstance(analysis, dict) or "error" in analysis:
            writer.writerow([doc_name, control, "", "", "", "", "", "", "Parse error", "", "", "", "", mode])
            continue

        mappings = analysis.get("framework_mappings", [])
        gaps     = analysis.get("gaps_identified", [])
        remeds   = analysis.get("remediation_suggestions", [])
        rac      = analysis.get("risk_acceptance_criteria", {}) or {}

        likelihood = rac.get("likelihood", "")
        impact     = rac.get("impact", "")
        owner      = rac.get("risk_owner_role", "")

        if not mappings:
            # No surviving framework mapping. Keep the control visible so the miss
            # is transparent to the reviewer, but never attach remediation or risk
            # without a real gap (that was producing orphaned remediation rows).
            has_gap = bool(gaps)
            writer.writerow([doc_name, control,
                             "", "No confident mapping", "", "", "", "",
                             gaps[0] if has_gap else "",
                             remeds[0] if (has_gap and remeds) else "",
                             likelihood if has_gap else "",
                             impact     if has_gap else "",
                             owner      if has_gap else "",
                             mode])
            continue

        # One row per mapping; gap/remediation/risk only on first row per control.
        # Highest-confidence mapping is the one the tool stands behind (Primary);
        # every other mapping is flagged for analyst verification.
        primary_idx = (
            max(range(len(mappings)), key=lambda j: float(mappings[j].get("confidence", 0)))
            if mappings else -1
        )
        max_rows = max(len(gaps), 1)
        first_row = True
        for i in range(max_rows):
            gap   = gaps[i] if i < len(gaps) else ""
            remed = remeds[i] if (i < len(remeds) and i < len(gaps)) else ""
            for mi, m in enumerate(mappings):
                conf = float(m.get("confidence", 0))
                writer.writerow([
                    doc_name,
                    control,
                    m.get("framework", ""),
                    m.get("category", ""),
                    m.get("function", ""),
                    f"{conf:.2f}",
                    band(conf),
                    "Primary" if mi == primary_idx else "Secondary (verify)",
                    gap   if first_row else "",
                    remed if first_row else "",
                    likelihood if (first_row and gaps) else "",
                    impact     if (first_row and gaps) else "",
                    owner      if (first_row and gaps) else "",
                    mode,
                ])
                first_row = False

    tmp.close()
    return tmp.name
