"""
Lacunae ControlSense — Output Sanitization
Post-processing validation and normalization of model output.
"""

import re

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
    Categories are correct — only the version needs fixing.
    """
    # NIST CSF: any version other than 1.0, 1.1, 2.0 → normalize to 2.0
    # Also catches malformed variants like "NIST CSF 5.RM-01"
    if re.match(r"^NIST CSF\b", name):
        version_match = re.match(r"^NIST CSF\s+([\d.]+)$", name)
        if version_match and version_match.group(1) in {"1.0", "1.1", "2.0"}:
            return name
        return "NIST CSF 2.0"

    # NIST AI RMF: any version other than 1.0 → normalize to 1.0
    m = re.match(r"^NIST AI RMF\s+([\d.]+)$", name)
    if m:
        version = m.group(1)
        if version == "1.0":
            return name
        return "NIST AI RMF 1.0"

    # Known aliases
    aliases = {
        "NIST CSF": "NIST CSF 2.0",
        "NIST AI RMF": "NIST AI RMF 1.0",
        "CIS": "CIS 18",
    }
    return aliases.get(name, name)

def is_valid_framework(name: str) -> bool:
    return name in VALID_FRAMEWORKS

# Valid NIST CSF 2.0 function prefixes
VALID_NIST_CSF_PREFIXES = {"GV", "ID", "PR", "DE", "RS", "RC"}

# Minimum confidence threshold — drop speculative low-confidence mappings
MIN_CONFIDENCE = 0.65

# Valid NIST CSF 2.0 categories (Function.Category) — 22 total, per NIST CSF 2.0.
VALID_NIST_CSF_CATEGORIES = {
    "GV.OC", "GV.RM", "GV.RR", "GV.PO", "GV.OV", "GV.SC",
    "ID.AM", "ID.RA", "ID.IM",
    "PR.AA", "PR.AT", "PR.DS", "PR.PS", "PR.IR",
    "DE.CM", "DE.AE",
    "RS.MA", "RS.AN", "RS.CO", "RS.MI",
    "RC.RP", "RC.CO",
}

def is_valid_category(category: str, framework: str = "") -> bool:
    """
    Validate a category against the framework it claims to belong to.
    NIST CSF 2.0 and CIS codes must be well-formed AND resolve to a real
    category / control; fabricated functions, categories, or out-of-range
    control numbers are rejected. Other frameworks (NIST AI RMF, OWASP LLM
    Top 10, SP 800-53) keep the looser structural guard so valid codes survive.
    Note: the trailing subcategory/safeguard NUMBER is not checked against the
    official count (e.g. RS.AN-01, a retired CSF 1.1 number, still passes);
    that needs the full subcategory enumeration and is a planned hardening.
    """
    import re as _re
    if not category:
        return False
    cat = category.strip()
    fw  = framework.strip()

    if fw.startswith("NIST CSF"):
        m = _re.match(r"^(GV|ID|PR|DE|RS|RC)\.([A-Z]{2})-\d{1,2}$", cat)
        return bool(m) and f"{m.group(1)}.{m.group(2)}" in VALID_NIST_CSF_CATEGORIES

    if fw.startswith("CIS"):
        m = _re.match(r"^CIS\s+(\d{1,2})(?:\.\d{1,2})?$", cat)
        return bool(m) and 1 <= int(m.group(1)) <= 18

    # Other frameworks: unchanged looser guard
    if _re.match(r"^\d+\.\d+(\.\d+)?$", cat):
        return False
    prefix_match = _re.match(r"^([A-Z]{2})\.", cat)
    if prefix_match and prefix_match.group(1) not in VALID_NIST_CSF_PREFIXES:
        return False
    return True

def sanitize_framework_mappings(mappings: list) -> list:
    """
    Normalize and validate framework mappings.
    Filters out anything that can't be resolved to a known framework.
    """
    if not isinstance(mappings, list):
        return mappings
    valid = []
    for m in mappings:
        if not isinstance(m, dict):
            continue
        framework = normalize_framework(m.get("framework", ""))
        m["framework"] = framework
        category = m.get("category", "")
        confidence = float(m.get("confidence", 0))
        if is_valid_framework(framework) and is_valid_category(category, framework) and confidence >= MIN_CONFIDENCE:
            valid.append(m)
    return valid
