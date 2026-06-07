"""cs-0001 — PAM scope exclusion + developer credential gap"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from training.writer import validate_and_write

analysis = {
    "control_text": (
        "All privileged accounts shall be managed through "
        "the organization's PAM solution."
    ),
    "framework_mappings": [
        {
            "framework": "NIST CSF 2.0",
            "function": "PROTECT",
            "category": "PR.AA-05",
            "confidence": 0.94,
            "rationale": (
                "Directly addresses privileged access management. "
                "PR.AA-05 requires privileged access to be managed "
                "and protected — PAM is the primary control mechanism."
            ),
        },
        {
            "framework": "CIS 18",
            "function": "IG1",
            "category": "CIS 5.4",
            "confidence": 0.87,
            "rationale": (
                "CIS Control 5.4 restricts administrator privileges "
                "to dedicated administrator accounts — PAM is the "
                "canonical implementation mechanism."
            ),
        },
        {
            "framework": "CIS 18",
            "function": "IG1",
            "category": "CIS 5.6",
            "confidence": 0.82,
            "rationale": (
                "CIS 5.6 requires centralizing account management. "
                "A PAM solution is the standard centralization mechanism "
                "for privileged accounts."
            ),
        },
    ],
    "gaps_identified": [
        (
            "Linux root accounts are frequently excluded from PAM scope "
            "due to technical complexity of onboarding — the control says "
            "'all' but implementations routinely carve undocumented exceptions."
        ),
        (
            "No explicit language covering service accounts or application "
            "credentials. IAM teams commonly interpret 'privileged accounts' "
            "as user accounts only, leaving service accounts unmanaged."
        ),
        (
            "No defined enforcement mechanism or audit process to verify "
            "PAM coverage is complete. 'Shall be managed' without a "
            "verification requirement creates an unauditable control."
        ),
    ],
    "remediation_suggestions": [
        (
            "Explicitly enumerate account types in scope: user accounts, "
            "service accounts, application credentials, and Linux root accounts. "
            "Exclusions must be documented with CISO-level risk acceptance."
        ),
        (
            "Add a quarterly audit requirement: all accounts meeting the "
            "privileged definition must be verified in PAM inventory. "
            "Unmanaged accounts discovered are findings, not exceptions."
        ),
        (
            "Define 'privileged account' in the control or reference a "
            "maintained privileged account definition document to eliminate "
            "cross-discipline interpretation gaps."
        ),
    ],
    "risk_acceptance_criteria": {
        "risk_description": (
            "Unmanaged privileged accounts outside PAM scope — particularly "
            "Linux root accounts and service account credentials — create "
            "unmonitored access paths exploitable for lateral movement."
        ),
        "likelihood": (
            "High — unmanaged privileged accounts are a primary attacker "
            "target. Exploitation does not require sophisticated techniques."
        ),
        "impact": (
            "Critical — privileged access enables lateral movement, "
            "persistence, data exfiltration, and system compromise."
        ),
        "risk_owner_role": (
            "CISO or designated risk owner with documented authority "
            "over privileged access management scope decisions."
        ),
        "acceptance_rationale_guidance": (
            "Document: specific accounts excluded from PAM scope, "
            "technical barrier to onboarding, compensating controls active, "
            "and a committed remediation timeline. Blanket acceptance without "
            "these elements does not meet 800-30 standards."
        ),
        "review_period": (
            "90-day review required given High likelihood. "
            "Reassess immediately if a privileged account incident occurs."
        ),
        "compensating_controls_required": [
            "Enhanced logging and alerting on all accounts excluded from PAM.",
            "Quarterly manual review of excluded account inventory.",
            "Privileged session recording where PAM onboarding is blocked.",
        ],
        "anchoring_standard": "NIST 800-30",
        "standard_reference": (
            "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
            "nistspecialpublication800-30r1.pdf"
        ),
    },
    "cross_domain_inferences": [
        {
            "domain": "Secure Development",
            "description": (
                "Developer credentials and secrets hardcoded in configuration "
                "files fall outside PAM scope when application teams interpret "
                "'privileged accounts' as user accounts only. No one is checking "
                "configuration files for embedded credentials."
            ),
            "frameworks": [
                "NIST CSF 2.0 DE.CM-09",
                "MITRE ATT&CK T1078",
                "CIS 18 CIS 4.1",
            ],
            "confidence": 0.72,
            "rationale": (
                "Control text uses 'all privileged accounts' without defining "
                "scope — the identical language pattern present in the SolarWinds "
                "build environment, where service credentials were excluded from "
                "access controls and later exploited. Developer-managed credentials "
                "are a documented gap in PAM implementations."
            ),
            "label": "high_confidence_inference",
        }
    ],
    "supplemental_references": [
        {
            "framework": "NIST 800-53 Rev 5",
            "control_id": "AC-2",
            "control_name": "Account Management",
            "context_note": (
                "Here is another way to look at this: AC-2 provides explicit "
                "scoping language that enumerates account types — including "
                "service accounts, emergency accounts, and temporary accounts — "
                "that would eliminate the interpretation gap in this control."
            ),
            "reference_url": (
                "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                "version/SP_800_53_5_1_1/home?element=AC-2"
            ),
        }
    ],
    "citations": ["NIST_CSF_2.0:chunk_14", "CIS_18:chunk_22"],
    "analysis_mode": "standard",
}

metadata = {
    "example_id":        "cs-0001",
    "source_type":       "core",
    "category":          "access_management",
    "source_doc":        "SME_interview_20260515",
    "source_section":    "PAM scope exclusion — cross-discipline interpretation gap",
    "created_by":        "human",
    "reviewed":          True,
    "framework_version": "CSF 2.0 / CIS 18 v8",
    "created_date":      "2026-05-15",
    "user_content":      (
        "Analyze this security control statement and return "
        "a complete ControlAnalysis JSON response:\n\n"
        '"All privileged accounts shall be managed through '
        "the organization's PAM solution.\""
    ),
    "assistant_content": "See analysis dict above — populated by writer.",
}
if __name__ == "__main__":
    validate_and_write(analysis, metadata)
