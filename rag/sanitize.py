"""
Lacunae ControlSense -- Output Sanitization
Post-processing validation and normalization of model output.

Hardened 2026-06-12 after the first full eval run measured a 5.2%
fabricated-ID rate (almost entirely retired NIST CSF 1.1 subcategory
numbers, e.g. DE.CM-07, RS.AN-01). Category ids are now validated
against the official enumerations in rag/framework_ids.py, generated
from the source PDFs in data/raw/ by evals/build_framework_ids.py:
    NIST CSF 2.0   106 subcategories
    NIST AI RMF    72 subcategories (native GOVERN/MAP/MEASURE/MANAGE n.n)
    OWASP LLM 2025 10 ids with canonical names
OWASP categories are canonicalized to "LLMxx: <official name>" -- the id
is trusted and a mismatched name label is corrected (the model mispaired
id and name in 15 of 211 mappings in the same eval run).
If rag/framework_ids.py is absent the module degrades gracefully to the
previous structural-only checks.
"""

import re

try:
    from rag.framework_ids import (CSF_SUBCATEGORIES, AIRMF_SUBCATEGORIES,
                                   OWASP_LLM_2025)
    _ENUM_AVAILABLE = True
except Exception:  # pragma: no cover - legacy deployments
    CSF_SUBCATEGORIES = frozenset()
    AIRMF_SUBCATEGORIES = frozenset()
    OWASP_LLM_2025 = {}
    _ENUM_AVAILABLE = False

VALID_FRAMEWORKS = {
    "NIST CSF 1.0", "NIST CSF 1.1", "NIST CSF 2.0",
    "NIST AI RMF 1.0", "NIST AI RMF 1.1",
    "CIS 18", "CIS Controls v8", "CIS 7", "CIS Controls v7",
    "OWASP LLM Top 10", "OWASP LLM Top 10 2025",
    "NIST SP 800-53", "NIST SP 800-171",
}


def normalize_framework(name: str) -> str:
    """
    Normalize framework version strings.
    The model sometimes picks up document section numbers as version numbers
    (e.g. 'NIST CSF 4.2' from a '4.2 Authentication' section heading).
    Categories are correct -- only the version needs fixing.
    """
    if re.match(r"^NIST CSF\b", name):
        version_match = re.match(r"^NIST CSF\s+([\d.]+)$", name)
        if version_match and version_match.group(1) in {"1.0", "1.1", "2.0"}:
            return name
        return "NIST CSF 2.0"

    m = re.match(r"^NIST AI RMF\s+([\d.]+)$", name)
    if m:
        if m.group(1) == "1.0":
            return name
        return "NIST AI RMF 1.0"

    aliases = {
        "NIST CSF": "NIST CSF 2.0",
        "NIST AI RMF": "NIST AI RMF 1.0",
        "CIS": "CIS 18",
    }
    return aliases.get(name, name)


def is_valid_framework(name: str) -> bool:
    return name in VALID_FRAMEWORKS


VALID_NIST_CSF_PREFIXES = {"GV", "ID", "PR", "DE", "RS", "RC"}

MIN_CONFIDENCE = 0.65

# Valid NIST CSF 2.0 categories (Function.Category) -- 22 total.
# Retained as the structural fallback when the enumeration is absent.
VALID_NIST_CSF_CATEGORIES = {
    "GV.OC", "GV.RM", "GV.RR", "GV.PO", "GV.OV", "GV.SC",
    "ID.AM", "ID.RA", "ID.IM",
    "PR.AA", "PR.AT", "PR.DS", "PR.PS", "PR.IR",
    "DE.CM", "DE.AE",
    "RS.MA", "RS.AN", "RS.CO", "RS.MI",
    "RC.RP", "RC.CO",
}

_CSF_RE = re.compile(r"^(GV|ID|PR|DE|RS|RC)\.([A-Z]{2})-(\d{1,2})$")
_AIRMF_RE = re.compile(r"^(GOVERN|MAP|MEASURE|MANAGE)\s+(\d+\.\d+)$",
                       re.IGNORECASE)
_OWASP_RE = re.compile(r"^LLM\s*(\d{1,2})\b[:\s]*(.*)$", re.IGNORECASE)
_CIS_RE = re.compile(r"^CIS\s+(\d{1,2})(?:\.(\d{1,2}))?$", re.IGNORECASE)


def canonicalize_category(category: str, framework: str = "") -> str:
    """
    Return the canonical form of a category string:
      NIST CSF   -> zero-padded subcategory (PR.AA-5 -> PR.AA-05)
      NIST AI RMF-> uppercase function, single space (govern 1.6 -> GOVERN 1.6)
      OWASP      -> "LLMxx: <official 2025 name>"; the numeric id is trusted
                    and a mismatched name label is corrected
      CIS        -> "CIS <n>" or "CIS <n>.<m>" with whitespace normalized
    Unrecognized formats are returned stripped but otherwise unchanged.
    """
    cat = (category or "").strip()
    fw = (framework or "").strip()

    m = _CSF_RE.match(cat.upper())
    if m and (fw.startswith("NIST CSF") or not fw):
        return f"{m.group(1)}.{m.group(2)}-{int(m.group(3)):02d}"

    m = _AIRMF_RE.match(cat)
    if m:
        return f"{m.group(1).upper()} {m.group(2)}"

    m = _OWASP_RE.match(cat)
    if m:
        ident = f"LLM{int(m.group(1)):02d}"
        if _ENUM_AVAILABLE and ident in OWASP_LLM_2025:
            return f"{ident}: {OWASP_LLM_2025[ident]}"
        return ident

    m = _CIS_RE.match(cat)
    if m:
        minor = f".{int(m.group(2))}" if m.group(2) else ""
        return f"CIS {int(m.group(1))}{minor}"

    return cat


def is_valid_category(category: str, framework: str = "") -> bool:
    """
    Validate a category against the framework it claims to belong to.
    With rag/framework_ids.py present (the normal case), subcategory ids
    must exist in the official enumeration extracted from the source
    documents -- fabricated and retired-CSF-1.1 numbers are rejected.
    Without it, the previous structural-only checks apply.
    """
    if not category:
        return False
    cat = canonicalize_category(category, framework)
    fw = (framework or "").strip()

    if fw.startswith("NIST CSF"):
        m = _CSF_RE.match(cat)
        if not m:
            return False
        if _ENUM_AVAILABLE:
            return cat in CSF_SUBCATEGORIES
        return f"{m.group(1)}.{m.group(2)}" in VALID_NIST_CSF_CATEGORIES

    if fw.startswith("NIST AI RMF"):
        if not _AIRMF_RE.match(cat):
            return False
        return cat in AIRMF_SUBCATEGORIES if _ENUM_AVAILABLE else True

    if fw.startswith("OWASP"):
        ident = cat.split(":")[0].strip()
        if not re.match(r"^LLM\d{2}$", ident):
            return False
        if _ENUM_AVAILABLE:
            return ident in OWASP_LLM_2025
        return 1 <= int(ident[3:]) <= 10

    if fw.startswith("CIS"):
        m = _CIS_RE.match(cat)
        return bool(m) and 1 <= int(m.group(1)) <= 18

    # Other frameworks (SP 800-53 etc.): unchanged looser guard
    if re.match(r"^\d+\.\d+(\.\d+)?$", cat):
        return False
    prefix_match = re.match(r"^([A-Z]{2})\.", cat)
    if prefix_match and prefix_match.group(1) not in VALID_NIST_CSF_PREFIXES:
        return False
    return True


def sanitize_framework_mappings(mappings: list) -> list:
    """
    Normalize and validate framework mappings.
    Filters out anything that cannot be resolved to a known framework or
    whose category id does not exist in the official enumeration.
    Stores the canonical category form on surviving mappings.
    """
    if not isinstance(mappings, list):
        return mappings
    valid = []
    for m in mappings:
        if not isinstance(m, dict):
            continue
        framework = normalize_framework(m.get("framework", ""))
        m["framework"] = framework
        category = canonicalize_category(m.get("category", ""), framework)
        m["category"] = category
        confidence = float(m.get("confidence", 0))
        if (is_valid_framework(framework)
                and is_valid_category(category, framework)
                and confidence >= MIN_CONFIDENCE):
            valid.append(m)
    return valid
