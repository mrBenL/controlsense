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

def is_valid_category(category: str) -> bool:
    """
    Reject categories that are document section numbers (e.g. 4.1.1, 5.2.4)
    or use invalid NIST CSF function prefixes (e.g. RM.CO-04).
    """
    import re as _re
    if not category:
        return False
    # Reject bare decimal section numbers like 4.1.1, 5.2, 4.6.3
    if _re.match(r"^\d+\.\d+(\.\d+)?$", category.strip()):
        return False
    # Reject invalid NIST CSF prefixes (e.g. RM.XX, TM.XX)
    prefix_match = _re.match(r"^([A-Z]{2})\.", category.strip())
    if prefix_match:
        prefix = prefix_match.group(1)
        if prefix not in VALID_NIST_CSF_PREFIXES:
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
        if is_valid_framework(framework) and is_valid_category(category) and confidence >= MIN_CONFIDENCE:
            valid.append(m)
    return valid
