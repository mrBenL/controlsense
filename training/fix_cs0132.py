"""
ControlSense — Fix: cs-0132
Fills the ID gap in batch_core_010_security_awareness.
Topic: Remote work security awareness
Run: python3 training/fix_cs0132.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from training.writer import validate_and_write

analysis = {
    "control_text": (
        "Employees who work remotely shall receive security awareness "
        "training specific to the risks of remote work, including home "
        "network security, physical security, and use of personal devices."
    ),
    "framework_mappings": [
        {
            "framework": "NIST CSF 2.0", "function": "PROTECT",
            "category": "PR.AT-01", "confidence": 0.86,
            "rationale": (
                "PR.AT-01 requires personnel to be informed and trained "
                "to perform tasks with cybersecurity risks in mind. "
                "Remote workers face a distinct risk environment from "
                "office workers — training must address their specific "
                "exposure to be effective."
            ),
        },
        {
            "framework": "CIS 18", "function": "IG1",
            "category": "CIS 14.8", "confidence": 0.89,
            "rationale": (
                "CIS 14.8 directly requires training workforce members "
                "on the dangers of connecting to and transmitting enterprise "
                "data over insecure networks — exact alignment with the "
                "home and public network risk this control addresses."
            ),
        },
    ],
    "gaps_identified": [
        (
            "General awareness training doesn't address remote-specific risks. "
            "Training written for office environments covers corporate network "
            "threats — it doesn't address home router configuration, "
            "family member access to work devices, physical eavesdropping "
            "in shared home spaces, or the use of personal devices and "
            "accounts for work tasks. Remote workers in a hybrid organization "
            "face a fundamentally different threat surface than the training addresses."
        ),
        (
            "Home network security is not covered. Most remote workers "
            "have never been asked to verify their home router uses WPA2/3, "
            "has a unique admin password, or has firmware updates applied. "
            "Default-configured home routers are a primary remote work "
            "attack vector — and employees don't know they're a risk."
        ),
        (
            "Physical security in home environments is unaddressed. "
            "Screen visibility, shoulder surfing, device left unlocked, "
            "and sensitive conversations overheard in shared spaces "
            "are physical security risks that office training never "
            "prepared employees to manage in their homes."
        ),
        (
            "Personal device use for work tasks creates data handling gaps. "
            "Remote employees commonly use personal devices for convenience — "
            "checking work email on a personal phone, copying files to "
            "personal cloud storage for access. Training doesn't address "
            "why this creates risk or what the acceptable alternatives are."
        ),
    ],
    "remediation_suggestions": [
        (
            "Develop remote work-specific training module: a dedicated "
            "module covering home network security basics, physical security "
            "in home environments, personal device use policy, and "
            "public Wi-Fi risks. Required for all remote and hybrid employees "
            "within 30 days of remote work approval."
        ),
        (
            "Provide a home network security checklist: a simple, actionable "
            "checklist employees can follow to assess and improve their "
            "home network security — router password, WPA3, firmware "
            "updates, guest network for IoT devices. The checklist is "
            "included in remote work onboarding."
        ),
        (
            "Include remote work topics in annual training refresh: "
            "remote work security guidance is updated annually as the "
            "threat landscape for home environments evolves."
        ),
    ],
    "risk_acceptance_criteria": {
        "risk_description": (
            "Remote workers without remote-specific training connect "
            "corporate systems to home networks with unknown security "
            "posture, in physical environments not designed for security, "
            "using configurations they've never been asked to secure."
        ),
        "likelihood": "High — remote work security training is absent or generic in most programs.",
        "impact": "High — home network compromise and physical security failures are confirmed remote work attack vectors.",
        "risk_owner_role": "CISO with HR.",
        "acceptance_rationale_guidance": (
            "Document: remote work training availability, home network "
            "guidance, and physical security coverage."
        ),
        "review_period": "Annual remote work training review.",
        "compensating_controls_required": [
            "Always-on VPN for remote workers connecting to corporate systems.",
            "Endpoint detection and response on all remote work devices.",
        ],
        "anchoring_standard": "NIST 800-30",
        "standard_reference": (
            "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
            "nistspecialpublication800-30r1.pdf"
        ),
    },
    "citations": ["NIST_CSF_2.0:chunk_36", "CIS_18:chunk_110"],
    "analysis_mode": "standard",
}

metadata = {
    "example_id": "cs-0132", "source_type": "core",
    "category": "security_awareness",
    "source_doc": "best_practice_20260515",
    "source_section": "Remote work security — home network, physical, and personal device gaps",
    "created_by": "human", "reviewed": True,
    "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
    "user_content": (
        "Analyze this security control statement and return a complete "
        "ControlAnalysis JSON response:\n\n"
        '"Employees who work remotely shall receive security awareness '
        "training specific to the risks of remote work, including home "
        'network security, physical security, and use of personal devices."'
    ),
    "assistant_content": "populated by writer",
}

if __name__ == "__main__":
    print("\nControlSense — Fix cs-0132 (remote work security awareness)")
    print("─" * 56)
    result = validate_and_write(analysis, metadata)
    if result:
        print("cs-0132 written successfully.")
    else:
        print("Fix failed — check schema output above.")
