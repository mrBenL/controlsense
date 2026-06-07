"""
ControlSense — Gradio UI  (Phase 4 + Assessment Tab)
Run from project root with venv active:
    python3 app.py
Opens at http://localhost:7860
"""

import html as _html
import json
import shutil
import sys
import time
from pathlib import Path

import gradio as gr

sys.path.insert(0, str(Path(__file__).parent))

from rag.pipeline import get_pipeline
from assessment import (
    NIST_CSF_FUNCTIONS, nist_choices, cis_choices,
    get_ingested_sources, get_doc_chunks,
    extract_controls, filter_controls, strip_context_prefix,
    aggregate_results, render_assessment_html,
    export_gap_register, FUNCTION_COLORS,
)

# ── Startup: pre-load model ────────────────────────────────────────────────────
print("\n  ControlSense — Starting up")
print("  " + "─" * 52)
print("  Loading model (this takes ~2 minutes on first run)...")
PIPELINE = get_pipeline()
PIPELINE.load_model()
print("  ✓  Ready\n")

# Module-level scan state for threading coordination
SCAN_STATE: dict = {"running": False, "results": [], "aggregated": {}, "doc": ""}


# ── Analysis HTML rendering ────────────────────────────────────────────────────

CONFIDENCE_COLORS = {
    "Confirmed":   "#10b981",
    "Strong":      "#3b82f6",
    "Probable":    "#f59e0b",
    "Speculative": "#f97316",
}

def confidence_band(score: float) -> str:
    if score >= 0.90: return "Confirmed"
    if score >= 0.75: return "Strong"
    if score >= 0.60: return "Probable"
    return "Speculative"

def e(text) -> str:
    return _html.escape(str(text))

ANALYSIS_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=IBM+Plex+Sans:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap');
.cs-wrap * { box-sizing: border-box; margin: 0; padding: 0; }
.cs-wrap { font-family: 'IBM Plex Sans', sans-serif; color: #0f172a; line-height: 1.6; padding: 4px 0; }
.cs-top-bar { display: flex; align-items: center; flex-wrap: wrap; gap: 8px; margin-bottom: 20px; }
.cs-badge { font-size: 11px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; padding: 4px 12px; border-radius: 20px; }
.cs-badge-std { background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; }
.cs-badge-org { background: #eff6ff; color: #1d4ed8; border: 1px solid #93c5fd; }
.cs-sources-label { font-size: 11px; color: #64748b; font-weight: 500; }
.cs-source-chip { font-size: 11px; padding: 3px 10px; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 12px; color: #1e293b; font-family: 'IBM Plex Mono', monospace; }
.cs-rel { color: #3b82f6; margin-left: 4px; }
.cs-control-block { margin-bottom: 24px; padding: 16px 20px; background: #f8fafc; border-left: 3px solid #0f2244; border-radius: 0 6px 6px 0; }
.cs-label { font-size: 10px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #94a3b8; margin-bottom: 8px; }
.cs-control-text { font-size: 14px; color: #1e293b; font-style: italic; line-height: 1.7; font-family: 'DM Serif Display', serif; }
.cs-section { margin-bottom: 28px; border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; }
.cs-section-head { display: flex; align-items: center; gap: 10px; padding: 12px 16px; background: #f8fafc; border-bottom: 1px solid #e2e8f0; }
.cs-section-icon { font-size: 14px; color: #64748b; width: 20px; text-align: center; }
.cs-warn-icon { color: #d97706; }
.cs-action-icon { color: #1d4ed8; }
.cs-section-title { font-size: 13px; font-weight: 600; color: #0f172a; flex: 1; letter-spacing: 0.02em; }
.cs-count { font-size: 11px; font-weight: 600; background: #e2e8f0; color: #475569; padding: 2px 8px; border-radius: 10px; font-family: 'IBM Plex Mono', monospace; }
.cs-count-warn { background: #fef3c7; color: #92400e; }
.cs-count-action { background: #dbeafe; color: #1e40af; }
.cs-mapping-list { padding: 12px; display: flex; flex-direction: column; gap: 10px; }
.cs-mapping-card { display: flex; gap: 16px; padding: 14px 16px; background: white; border: 1px solid #e2e8f0; border-left: 4px solid var(--fn-color, #475569); border-radius: 6px; align-items: flex-start; }
.cs-mapping-left { flex: 1; min-width: 0; }
.cs-mapping-fw { font-size: 12px; font-weight: 600; color: #0f172a; margin-bottom: 6px; font-family: 'IBM Plex Mono', monospace; }
.cs-mapping-meta { display: flex; align-items: center; gap: 8px; margin-bottom: 8px; }
.cs-fn-badge { font-size: 10px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: white; padding: 2px 8px; border-radius: 3px; }
.cs-category-code { font-size: 12px; color: #475569; font-family: 'IBM Plex Mono', monospace; font-weight: 500; }
.cs-rationale { font-size: 12px; color: #64748b; line-height: 1.6; }
.cs-confidence-col { display: flex; flex-direction: column; align-items: flex-end; gap: 3px; min-width: 80px; }
.cs-conf-score { font-size: 20px; font-weight: 600; font-family: 'IBM Plex Mono', monospace; line-height: 1; }
.cs-conf-band { font-size: 10px; font-weight: 600; letter-spacing: 0.06em; }
.cs-conf-track { width: 72px; height: 4px; background: #e2e8f0; border-radius: 2px; overflow: hidden; margin-top: 4px; }
.cs-conf-fill { height: 100%; border-radius: 2px; }
.cs-numbered-list { padding: 12px 16px 16px 40px; display: flex; flex-direction: column; gap: 10px; }
.cs-gap-item::marker { color: #d97706; font-weight: 700; font-size: 13px; }
.cs-remed-item::marker { color: #1d4ed8; font-weight: 700; font-size: 13px; }
.cs-gap-text, .cs-remed-text { font-size: 13px; line-height: 1.7; color: #1e293b; }
.cs-risk-card { padding: 16px; }
.cs-risk-row { display: grid; grid-template-columns: 160px 1fr; gap: 8px 16px; padding: 8px 0; border-bottom: 1px solid #f1f5f9; }
.cs-risk-row:last-child { border-bottom: none; }
.cs-risk-label { font-size: 11px; font-weight: 600; letter-spacing: 0.05em; text-transform: uppercase; color: #94a3b8; padding-top: 2px; }
.cs-risk-val { font-size: 13px; color: #1e293b; line-height: 1.6; }
.cs-comp-list { font-size: 13px; color: #1e293b; padding-left: 18px; line-height: 1.8; }
.cs-xdi-card { margin: 10px 12px; padding: 12px 14px; background: #faf5ff; border: 1px solid #e9d5ff; border-radius: 6px; }
.cs-xdi-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
.cs-xdi-domain { font-size: 12px; font-weight: 700; color: #6d28d9; }
.cs-xdi-conf { font-size: 11px; color: #8b5cf6; font-family: 'IBM Plex Mono', monospace; }
.cs-xdi-desc { font-size: 12px; color: #4c1d95; line-height: 1.6; }
.cs-sup-card { margin: 10px 12px; padding: 12px 14px; background: #f0f9ff; border: 1px solid #bae6fd; border-radius: 6px; }
.cs-sup-header { display: flex; align-items: center; gap: 10px; margin-bottom: 4px; }
.cs-sup-fw { font-size: 11px; font-weight: 600; color: #0369a1; }
.cs-sup-id { font-size: 11px; font-family: 'IBM Plex Mono', monospace; color: #0284c7; background: #e0f2fe; padding: 1px 6px; border-radius: 3px; }
.cs-sup-link { font-size: 11px; color: #0369a1; text-decoration: none; margin-left: auto; font-weight: 500; }
.cs-sup-name { font-size: 12px; font-weight: 600; color: #0f172a; margin-bottom: 4px; }
.cs-sup-note { font-size: 12px; color: #0369a1; line-height: 1.6; }
.cs-error { padding: 20px; background: #fef2f2; border: 1px solid #fecaca; border-radius: 8px; }
.cs-error-title { font-weight: 700; color: #b91c1c; margin-bottom: 8px; }
.cs-error-body { font-size: 13px; color: #991b1b; margin-bottom: 12px; }
.cs-error-raw { font-size: 11px; font-family: 'IBM Plex Mono', monospace; color: #7f1d1d; background: #fee2e2; padding: 10px; border-radius: 4px; white-space: pre-wrap; word-break: break-all; }
</style>
"""


def render_analysis(result: dict) -> str:
    if not result:
        return ""
    analysis    = result.get("analysis", {})
    mode        = result.get("mode", "standard")
    org_sources = result.get("org_sources", [])
    if "error" in analysis:
        return f"""<div class="cs-error"><div class="cs-error-title">Analysis Error</div>
        <div class="cs-error-body">{e(analysis.get("error",""))}</div>
        <pre class="cs-error-raw">{e(analysis.get("preview",""))}</pre></div>"""
    lines = [ANALYSIS_CSS, '<div class="cs-wrap">']
    is_org       = "org" in mode.lower() and "no org" not in mode.lower()
    badge_class  = "cs-badge-org" if is_org else "cs-badge-std"
    badge_label  = "Org Mode" if is_org else "Standard Mode"
    lines.append(f'<div class="cs-top-bar"><span class="cs-badge {badge_class}">{badge_label}</span>')
    if is_org and org_sources:
        lines.append('<span class="cs-sources-label">Informed by:</span>')
        for src in org_sources:
            src_name = src.split("  ")[0]
            lines.append(f'<span class="cs-source-chip">{e(src_name)}</span>')
    lines.append('</div>')
    ctrl = analysis.get("control_text", "")
    if ctrl:
        lines.append(f'''<div class="cs-control-block"><div class="cs-label">Control Statement</div>
        <blockquote class="cs-control-text">{e(ctrl)}</blockquote></div>''')
    mappings = analysis.get("framework_mappings", [])
    if mappings:
        lines.append(f'''<div class="cs-section"><div class="cs-section-head">
        <span class="cs-section-icon">◈</span>
        <span class="cs-section-title">Framework Coverage</span>
        <span class="cs-count">{len(mappings)}</span></div>
        <div class="cs-mapping-list">''')
        for m in mappings:
            fn         = str(m.get("function","")).upper()
            framework  = e(m.get("framework",""))
            category   = e(m.get("category",""))
            rationale  = e(m.get("rationale",""))
            score      = float(m.get("confidence",0))
            band       = confidence_band(score)
            fn_color   = FUNCTION_COLORS.get(fn,"#475569")
            conf_color = CONFIDENCE_COLORS.get(band,"#6b7280")
            bar_pct    = int(score*100)
            lines.append(f'''<div class="cs-mapping-card" style="--fn-color:{fn_color}">
            <div class="cs-mapping-left">
              <div class="cs-mapping-fw">{framework}</div>
              <div class="cs-mapping-meta">
                <span class="cs-fn-badge" style="background:{fn_color}">{e(fn)}</span>
                <span class="cs-category-code">{category}</span>
              </div>
              <div class="cs-rationale">{rationale}</div>
            </div>
            <div class="cs-confidence-col">
              <div class="cs-conf-score" style="color:{conf_color}">{score:.2f}</div>
              <div class="cs-conf-band" style="color:{conf_color}">{band}</div>
              <div class="cs-conf-track"><div class="cs-conf-fill" style="width:{bar_pct}%;background:{conf_color}"></div></div>
            </div></div>''')
        lines.append("</div></div>")
    gaps = analysis.get("gaps_identified",[])
    if gaps:
        lines.append(f'''<div class="cs-section cs-gaps"><div class="cs-section-head">
        <span class="cs-section-icon cs-warn-icon">⚠</span>
        <span class="cs-section-title">Gaps Identified</span>
        <span class="cs-count cs-count-warn">{len(gaps)}</span></div>
        <ol class="cs-numbered-list">''')
        for g in gaps:
            lines.append(f'<li class="cs-gap-item"><span class="cs-gap-text">{e(g)}</span></li>')
        lines.append("</ol></div>")
    remeds = analysis.get("remediation_suggestions",[])
    if remeds:
        lines.append(f'''<div class="cs-section cs-remeds"><div class="cs-section-head">
        <span class="cs-section-icon cs-action-icon">→</span>
        <span class="cs-section-title">Remediation Suggestions</span>
        <span class="cs-count cs-count-action">{len(remeds)}</span></div>
        <ol class="cs-numbered-list">''')
        for r in remeds:
            lines.append(f'<li class="cs-remed-item"><span class="cs-remed-text">{e(r)}</span></li>')
        lines.append("</ol></div>")
    rac = analysis.get("risk_acceptance_criteria",{})
    if rac and isinstance(rac,dict):
        lines.append('''<div class="cs-section cs-risk"><div class="cs-section-head">
        <span class="cs-section-icon">⊕</span>
        <span class="cs-section-title">Risk Acceptance Criteria</span></div>
        <div class="cs-risk-card">''')
        field_labels = {"risk_description":"Risk","likelihood":"Likelihood","impact":"Impact",
            "risk_owner_role":"Risk Owner","acceptance_rationale_guidance":"Acceptance Guidance",
            "review_period":"Review Period","anchoring_standard":"Anchoring Standard"}
        for key,label in field_labels.items():
            val = rac.get(key)
            if val:
                lines.append(f'''<div class="cs-risk-row">
                <div class="cs-risk-label">{label}</div>
                <div class="cs-risk-val">{e(val)}</div></div>''')
        comp = rac.get("compensating_controls_required",[])
        if comp:
            lines.append('''<div class="cs-risk-row"><div class="cs-risk-label">Compensating Controls</div>
            <ul class="cs-comp-list">''')
            for c in comp:
                lines.append(f'<li>{e(c)}</li>')
            lines.append("</ul></div>")
        lines.append("</div></div>")
    xdi = analysis.get("cross_domain_inferences",[])
    if xdi:
        lines.append(f'''<div class="cs-section cs-xdi"><div class="cs-section-head">
        <span class="cs-section-icon">⇢</span>
        <span class="cs-section-title">Cross-Domain Inferences</span>
        <span class="cs-count">{len(xdi)}</span></div>''')
        for x in xdi:
            domain = e(x.get("domain",""))
            desc   = e(x.get("description",""))
            conf   = float(x.get("confidence",0))
            label  = e(x.get("label","").replace("_"," ").title())
            lines.append(f'''<div class="cs-xdi-card">
            <div class="cs-xdi-header">
              <span class="cs-xdi-domain">{domain}</span>
              <span class="cs-xdi-conf">{conf:.2f} — {label}</span>
            </div>
            <div class="cs-xdi-desc">{desc}</div></div>''')
        lines.append("</div>")
    lines.append("</div>")
    return "\n".join(lines)


# ── Gradio event handlers — Analyze tab ───────────────────────────────────────

def run_analysis(control_text: str, mode: str):
    if not control_text.strip():
        return "", {}, "⚠  Enter a control statement first."
    mode_key = "org" if mode == "Org Mode" else "standard"
    try:
        result   = PIPELINE.analyze(control_text.strip(), mode=mode_key)
        html_out = render_analysis(result)
        json_out = result.get("analysis", {})
        mode_used = result.get("mode", mode_key)
        org_sources = result.get("org_sources", [])
        parts = [f"✓ Complete — mode: {mode_used}"]
        if org_sources:
            parts.append(f"sources: {len(org_sources)}")
        return html_out, json_out, "  •  ".join(parts)
    except Exception as ex:
        err = f'<div class="cs-error"><div class="cs-error-title">Error</div><div class="cs-error-body">{e(str(ex))}</div></div>'
        return err, {"error": str(ex)}, f"✗ Error: {ex}"


def clear_analysis():
    return "", {}, ""


# ── Gradio event handlers — Document Library tab ──────────────────────────────

def upload_and_ingest(files) -> tuple:
    if not files:
        return "No files uploaded.", get_doc_status(), gr.update(choices=get_ingested_sources())
    docs_dir = Path("documents")
    docs_dir.mkdir(exist_ok=True)
    for file in files:
        shutil.copy2(file.name, docs_dir / Path(file.name).name)
    result  = PIPELINE.ingest_documents()
    n_files = result.get("files", 0)
    n_chunks = result.get("chunks", 0)
    errors  = result.get("errors", [])
    status  = f"✓ Ingested {n_files} file(s) → {n_chunks} chunks added."
    if errors:
        status += f"\n⚠ {len(errors)} error(s): {errors[0]}"
    sources = get_ingested_sources()
    return status, get_doc_status(), gr.update(choices=sources, value=sources[0] if sources else None)


def get_doc_status() -> str:
    status  = PIPELINE.status()
    count   = status.get("org_chunk_count", 0)
    sources = status.get("org_sources", [])
    if count == 0:
        return "Document store is empty."
    lines = [f"**{count} chunks** from {len(sources)} document(s):\n"]
    for s in sources:
        lines.append(f"• {s}")
    return "\n".join(lines)


# ── Gradio event handlers — Assessment tab ────────────────────────────────────

def refresh_doc_choices():
    sources = get_ingested_sources()
    return gr.update(choices=sources, value=sources[0] if sources else None)


def extract_and_preview(doc_name: str) -> str:
    if not doc_name:
        return "Select a document first."
    chunks   = get_doc_chunks(doc_name)
    controls = extract_controls(chunks)
    if not controls:
        return "No control statements found. Try re-ingesting the document as .txt for better chunking."

    analyzable, filtered = filter_controls(controls)

    preview  = f"**{len(analyzable)} controls ready for analysis**"
    if filtered:
        preview += f"  |  {len(filtered)} filtered (non-control language)"
    preview += f"\n\nSource: `{doc_name}`\n\n"

    # Show analyzable controls
    preview += "**Will analyze:**\n\n"
    for i, c in enumerate(analyzable[:8], 1):
        clean = strip_context_prefix(c)
        preview += f"{i}. {clean[:120]}{'...' if len(clean)>120 else ''}\n\n"
    if len(analyzable) > 8:
        preview += f"*...and {len(analyzable)-8} more*\n\n"

    # Show filtered controls with reasons
    if filtered:
        preview += "---\n\n**Filtered out (will not be analyzed):**\n\n"
        for item in filtered:
            clean = item['clean'][:100]
            reason = item['reason']
            preview += f"- ~~{clean}~~\n  *{reason}*\n\n"

    return preview.strip()
    return preview


def run_assessment_scan(
    doc_name,
    govern_sel, identify_sel, protect_sel, detect_sel, respond_sel, recover_sel,
    cis_sel,
):
    """
    Generator function — yields (progress_md, assessment_html, export_file)
    progressively as each control is analyzed.
    Gradio streams these updates to the UI in real time.
    """
    # Validate inputs
    all_selected = (govern_sel or []) + (identify_sel or []) + (protect_sel or []) + \
                   (detect_sel or []) + (respond_sel or []) + (recover_sel or []) + \
                   (cis_sel or [])

    if not doc_name:
        yield "⚠ Select a source document first.", "", gr.update(interactive=False), gr.update()
        return
    if not all_selected:
        yield "⚠ Select at least one framework category.", "", gr.update(interactive=False), gr.update()
        return

    # Extract and filter controls
    yield f"⟳ Extracting control statements from `{doc_name}`...", "", gr.update(interactive=False), gr.update()
    chunks   = get_doc_chunks(doc_name)
    raw_controls = extract_controls(chunks)

    if not raw_controls:
        yield "⚠ No control statements found. Re-ingest the document as .txt for better results.", "", gr.update(interactive=False), gr.update()
        return

    controls, filtered = filter_controls(raw_controls)

    if not controls:
        yield "⚠ All extracted statements were filtered as non-control language. Try a different document.", "", gr.update(interactive=False), gr.update()
        return

    filter_note = f"  ({len(filtered)} non-control statements filtered out)" if filtered else ""
    yield f"✓ **{len(controls)} controls** ready for analysis{filter_note} — estimated {len(controls)*30//60+1} min...", "", gr.update(interactive=False), gr.update()

    results = []
    n_valid, n_errors = 0, 0
    for i, control in enumerate(controls, 1):
        # Strip context prefix before sending to model — prefix aids retrieval
        # but confuses analysis; keep full text in results metadata
        clean_control = strip_context_prefix(control)
        short = clean_control[:70] + ("..." if len(clean_control) > 70 else "")
        status_line = f"⟳ Analyzing control **{i} of {len(controls)}**"
        if i > 1:
            status_line += f"  —  ✓ {n_valid} valid"
            if n_errors > 0:
                status_line += f"  ⚠ {n_errors} parse errors"
        yield (
            f"{status_line}\n\n`{short}`",
            "",
            gr.update(interactive=False),
            gr.update(),
        )
        parse_ok = False
        try:
            result = PIPELINE.analyze(
                clean_control,
                mode="standard",
                max_new_tokens=4096,  # 4096 headroom; native context is 32768
            )
            analysis = result.get("analysis", {})
            if isinstance(analysis, dict) and "error" not in analysis and "framework_mappings" in analysis:
                parse_ok = True
            results.append({"control": clean_control, "analysis": result})
        except Exception as ex:
            results.append({"control": control, "analysis": {"analysis": {"error": str(ex)}}})
        if parse_ok:
            n_valid += 1
        else:
            n_errors += 1
            print(f"PARSE_FAIL [{i}]: {clean_control[:120]}", flush=True)

    # Aggregate and render
    yield f"⟳ Aggregating results across {len(results)} controls...", "", gr.update(interactive=False), gr.update()
    aggregated = aggregate_results(results, all_selected)
    SCAN_STATE["results"]    = results
    SCAN_STATE["aggregated"] = aggregated
    SCAN_STATE["doc"]        = doc_name

    assessment_html = render_assessment_html(aggregated, doc_name)

    n_ctrl    = aggregated["total_controls"]
    n_gaps    = aggregated["total_gaps"]
    n_missed  = len(aggregated["not_addressed"])
    n_extra   = len(aggregated["unintended"])

    parse_warn = ""
    if n_errors > 0:
        pct = int(n_errors / len(results) * 100) if results else 0
        parse_warn = f"  ⚠ {n_errors} controls had parse errors ({pct}%)"
        if pct > 20:
            parse_warn += " — results may be incomplete. Try re-running the scan."

    summary = (
        f"✓ **Complete** — {n_ctrl} controls analyzed "
        f"({n_valid} valid, {n_errors} parse errors), "
        f"{n_gaps} total gaps, "
        f"{n_missed} framework area(s) not addressed, "
        f"{n_extra} additional area(s) detected (verify)."
        f"{parse_warn}"
    )
    yield summary, assessment_html, gr.update(interactive=True), {"results": results, "aggregated": aggregated, "doc": doc_name}


def do_export(state: dict):
    """Export gap register — writes to local gap_registers/ directory for reliability."""
    import time as _time
    results    = state.get("results", [])
    aggregated = state.get("aggregated", {})
    doc_name   = state.get("doc", "document")
    if not results:
        return None
    # Write to local directory instead of /tmp — more reliable in Gradio 6.x
    out_dir = Path("gap_registers")
    out_dir.mkdir(exist_ok=True)
    safe_name = doc_name.replace(" ", "_").replace("/", "_")
    out_path  = str(out_dir / f"gap_register_{safe_name}_{int(_time.time())}.csv")
    export_gap_register(results, aggregated, doc_name, out_path=out_path)
    return out_path


# ── Gradio layout ──────────────────────────────────────────────────────────────

CUSTOM_CSS = """
.gradio-container { max-width: 1300px !important; }
#analyze-btn { min-height: 48px; font-size: 15px !important; }
#scan-btn    { min-height: 48px; font-size: 15px !important; }
#status-bar  { font-size: 12px; color: #64748b; min-height: 24px; }
"""

HEADER_MD = """
# Lacunae ControlSense
### GRC Policy Analysis — Powered by Fine-Tuned Mistral 7B + Retrieval-Augmented Generation
"""

with gr.Blocks(
    title="Lacunae ControlSense",
    theme=gr.themes.Soft(
        primary_hue="blue",
        secondary_hue="slate",
        font=[gr.themes.GoogleFont("IBM Plex Sans"), "sans-serif"],
    ),
    css=CUSTOM_CSS,
) as app:
    gr.Markdown(HEADER_MD)

    with gr.Tabs():

        # ── Tab 1: Analyze ─────────────────────────────────────────────────────
        with gr.Tab("⊕  Analyze"):
            with gr.Row():
                with gr.Column(scale=4):
                    control_input = gr.Textbox(
                        lines=6,
                        placeholder=(
                            "Paste a security control statement here…\n\n"
                            "Example: The organization shall implement multi-factor "
                            "authentication for all privileged accounts."
                        ),
                        label="Control Statement",
                    )
                    mode_selector = gr.Radio(
                        choices=["Standard Mode", "Org Mode"],
                        value="Standard Mode",
                        label="Analysis Mode",
                        info="Org Mode enriches analysis with your uploaded policy documents.",
                    )
                    with gr.Row():
                        analyze_btn = gr.Button("Analyze →", variant="primary",
                                                elem_id="analyze-btn", scale=3)
                        clear_btn   = gr.Button("Clear", scale=1)
                    status_bar = gr.Markdown("", elem_id="status-bar")

                with gr.Column(scale=6):
                    analysis_html = gr.HTML(
                        label="Analysis",
                        value=('<div style="color:#94a3b8;font-family:IBM Plex Sans,sans-serif;' +
                               'padding:40px 20px;text-align:center;font-size:14px;">' +
                               'Analysis results will appear here.</div>'),
                    )
                    with gr.Accordion("Raw JSON", open=False):
                        raw_json = gr.JSON(label="ControlAnalysis JSON")

        # ── Tab 2: Assessment ──────────────────────────────────────────────────
        with gr.Tab("◈  Assessment"):
            with gr.Row():
                with gr.Column(scale=4):
                    gr.Markdown("### Source Document")
                    doc_selector = gr.Dropdown(
                        choices=get_ingested_sources(),
                        label="Select ingested document to assess",
                        interactive=True,
                    )
                    extract_btn = gr.Button("Preview Extracted Controls")
                    extract_preview = gr.Markdown("")

                    gr.Markdown("### What should this policy cover?")
                    gr.Markdown(
                        "Select the framework areas this policy is **intended** to address. "
                        "ControlSense will also surface any **additional** areas it detects."
                    )

                    with gr.Accordion("NIST CSF 2.0 — GOVERN", open=False):
                        govern_sel = gr.CheckboxGroup(
                            choices=nist_choices("GOVERN"), label="GOVERN", value=[])
                    with gr.Accordion("NIST CSF 2.0 — IDENTIFY", open=False):
                        identify_sel = gr.CheckboxGroup(
                            choices=nist_choices("IDENTIFY"), label="IDENTIFY", value=[])
                    with gr.Accordion("NIST CSF 2.0 — PROTECT", open=True):
                        protect_sel = gr.CheckboxGroup(
                            choices=nist_choices("PROTECT"), label="PROTECT", value=[])
                    with gr.Accordion("NIST CSF 2.0 — DETECT", open=False):
                        detect_sel = gr.CheckboxGroup(
                            choices=nist_choices("DETECT"), label="DETECT", value=[])
                    with gr.Accordion("NIST CSF 2.0 — RESPOND", open=False):
                        respond_sel = gr.CheckboxGroup(
                            choices=nist_choices("RESPOND"), label="RESPOND", value=[])
                    with gr.Accordion("NIST CSF 2.0 — RECOVER", open=False):
                        recover_sel = gr.CheckboxGroup(
                            choices=nist_choices("RECOVER"), label="RECOVER", value=[])
                    with gr.Accordion("CIS 18", open=False):
                        cis_sel = gr.CheckboxGroup(
                            choices=cis_choices(), label="CIS 18", value=[])

                    scan_btn = gr.Button(
                        "Scan for Gaps →",
                        variant="primary",
                        elem_id="scan-btn",
                    )
                    scan_status = gr.Markdown("")

                with gr.Column(scale=6):
                    assessment_html = gr.HTML(
                        value=('<div style="color:#94a3b8;font-family:IBM Plex Sans,sans-serif;' +
                               'padding:40px 20px;text-align:center;font-size:14px;">' +
                               'Select a document and framework areas, then click Scan for Gaps.</div>'),
                    )
                    export_btn  = gr.Button(
                        "Export Gap Register →",
                        variant="secondary",
                        interactive=False,
                    )
                    export_file = gr.File(label="Download Gap Register (CSV)")
                    scan_results_state = gr.State({"results": [], "aggregated": {}, "doc": ""})

        # ── Tab 3: Document Library ────────────────────────────────────────────
        with gr.Tab("◉  Document Library"):
            with gr.Row():
                with gr.Column(scale=5):
                    gr.Markdown("""
### Upload Organizational Documents
Drop your policy files here to enable **Org Mode** analysis
and **Assessment** scanning.

**Supported formats:** PDF · DOCX · TXT

Documents are processed locally — nothing leaves your machine.
""")
                    file_upload   = gr.File(
                        file_count="multiple",
                        file_types=[".pdf", ".docx", ".txt"],
                        label="Upload Documents",
                    )
                    ingest_btn    = gr.Button("Ingest Documents →", variant="primary")
                    ingest_status = gr.Textbox(label="Ingestion Status", lines=3, interactive=False)

                with gr.Column(scale=5):
                    gr.Markdown("### Document Store")
                    doc_status  = gr.Markdown(get_doc_status())
                    refresh_btn = gr.Button("Refresh Status")
                    gr.Markdown("""
---
**Workflow:**
1. Upload PDF, DOCX, or TXT files
2. Click **Ingest Documents**
3. Go to the **Assessment** tab to scan
4. Or go to **Analyze** → select **Org Mode**

**Tip:** For best results, save DOCX files as .txt
before uploading — produces more granular chunks
and better retrieval accuracy.
""")

    # ── Event wiring ───────────────────────────────────────────────────────────

    analyze_btn.click(
        fn=run_analysis,
        inputs=[control_input, mode_selector],
        outputs=[analysis_html, raw_json, status_bar],
        show_progress=True,
    )
    clear_btn.click(fn=clear_analysis, outputs=[analysis_html, raw_json, status_bar])

    extract_btn.click(
        fn=extract_and_preview,
        inputs=[doc_selector],
        outputs=[extract_preview],
    )

    scan_btn.click(
        fn=run_assessment_scan,
        inputs=[
            doc_selector,
            govern_sel, identify_sel, protect_sel,
            detect_sel, respond_sel, recover_sel,
            cis_sel,
        ],
        outputs=[scan_status, assessment_html, export_btn, scan_results_state],
    )

    export_btn.click(
        fn=do_export,
        inputs=[scan_results_state],
        outputs=[export_file],
    )

    ingest_btn.click(
        fn=upload_and_ingest,
        inputs=[file_upload],
        outputs=[ingest_status, doc_status, doc_selector],
        show_progress=True,
    )

    refresh_btn.click(fn=get_doc_status, outputs=[doc_status])

    # Refresh doc selector when Assessment tab is viewed
    doc_selector.focus(fn=refresh_doc_choices, outputs=[doc_selector])

    # Persistent footer (renders below the tab container, shown on every tab)
    gr.HTML(
        '<div style="text-align:center; color:#64748b; font-size:13px; '
        'padding:16px 0 6px; border-top:1px solid #e2e8f0; margin-top:10px;">'
        'Created by <a href="https://benluthy.com/" target="_blank" rel="noopener" '
        'style="color:#3b82f6; text-decoration:none; font-weight:600;">Ben Luthy</a>'
        '</div>'
    )


if __name__ == "__main__":
    app.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        show_error=True,
        favicon_path=None,
    )
