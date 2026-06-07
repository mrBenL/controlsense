"""
ControlSense — Fix: cs-0062
Issue: cross_domain_inference confidence 0.71 labeled 'moderate_confidence_inference'
       0.71 is in band 0.70-0.79 → requires 'high_confidence_inference'
Run: python3 training/fix_cs0062.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from training.writer import validate_and_write

analysis = {
    "control_text": (
        "The change management process shall apply to all changes "
        "to production systems, including infrastructure, configuration, "
        "and software deployments."
    ),
    "framework_mappings": [
        {
            "framework": "NIST CSF 2.0", "function": "PROTECT",
            "category": "PR.PS-01", "confidence": 0.88,
            "rationale": (
                "PR.PS-01 requires configuration management practices "
                "to be established and applied. Software deployments — "
                "including application code — are configuration changes "
                "requiring the same discipline as infrastructure changes."
            ),
        },
        {
            "framework": "NIST CSF 2.0", "function": "PROTECT",
            "category": "PR.PS-06", "confidence": 0.83,
            "rationale": (
                "PR.PS-06 requires secure software development practices "
                "to be integrated. Change management integration into "
                "the deployment pipeline is a secure development practice."
            ),
        },
        {
            "framework": "CIS 18", "function": "IG2",
            "category": "CIS 4.1", "confidence": 0.85,
            "rationale": (
                "CIS 4.1 requires establishing and maintaining a secure "
                "configuration process covering enterprise assets. "
                "Application deployments are changes to enterprise assets "
                "requiring the same process."
            ),
        },
    ],
    "gaps_identified": [
        (
            "Change management applies to infrastructure and OS changes — "
            "not to application code deployments. Development teams deploy "
            "code directly to production through CI/CD pipelines without "
            "CAB review, change tickets, or rollback documentation. "
            "The same organization that requires a CAB-approved change "
            "request for a firewall rule change has no change management "
            "requirement for a code deployment that modifies application behavior."
        ),
        (
            "Code deployments are not visible to the change management "
            "process. When a production issue is traced to a recent code "
            "deployment, that deployment may have no change ticket — "
            "making root cause analysis dependent on version control "
            "history rather than change management records."
        ),
        (
            "Rollback for code deployments is handled by development tooling "
            "without change management coordination. A code rollback triggered "
            "by an incident may not be recorded in the change management "
            "system — creating a gap in the production change history."
        ),
        (
            "Code deployment approval is defined by development team policy, "
            "not organizational change management policy. Different teams "
            "apply different approval gates — some teams deploy with "
            "no approval; others require peer review but no security review."
        ),
    ],
    "remediation_suggestions": [
        (
            "Integrate code deployments into change management: production "
            "code deployments generate change tickets — either automatically "
            "from the CI/CD pipeline or through a lightweight pre-deployment "
            "approval process. Change records include deployment version, "
            "scope, and rollback method."
        ),
        (
            "Define deployment approval tiers by risk: significant feature "
            "releases and changes to security-sensitive code require "
            "security team approval. Routine releases may use a "
            "pre-authorized deployment model with change notification."
        ),
        (
            "Require deployment rollback documentation: CI/CD pipelines "
            "must include documented rollback procedures for every "
            "production deployment. Deployments without automated rollback "
            "capability require manual rollback procedures in the change record."
        ),
        (
            "Include code deployments in CAB reporting: weekly CAB metrics "
            "include application deployments alongside infrastructure changes — "
            "providing unified visibility into production change rate and risk."
        ),
    ],
    "risk_acceptance_criteria": {
        "risk_description": (
            "Production code deployments outside change management are "
            "untracked changes to production environments — the same "
            "risk that change management controls are designed to address, "
            "now systematically excluded from the process."
        ),
        "likelihood": "High — code deployment exclusion from change management is the default in most organizations.",
        "impact": "High — untracked code deployments complicate incident response and produce undocumented production risk.",
        "risk_owner_role": "CISO with Development Leadership as co-owner for DevSecOps integration.",
        "acceptance_rationale_guidance": (
            "Document: which deployment types are subject to change "
            "management, which are excluded, and the approval process "
            "for excluded deployments."
        ),
        "review_period": "Quarterly review of code deployment change management integration.",
        "compensating_controls_required": [
            "Automated deployment logging with version control integration.",
            "Production deployment freeze periods with mandatory CAB approval to override.",
        ],
        "anchoring_standard": "NIST 800-30",
        "standard_reference": (
            "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
            "nistspecialpublication800-30r1.pdf"
        ),
    },
    "cross_domain_inferences": [
        {
            "domain": "Vulnerability Management",
            "description": (
                "Application code deployments outside change management "
                "are also outside vulnerability management scope. Code-level "
                "vulnerability patching — fixing security flaws in application "
                "code — is invisible to the VM program because code deployments "
                "are not tracked as changes. OS and container patching is "
                "visible; code-level patching is not."
            ),
            "frameworks": ["NIST CSF 2.0 PR.PS-06", "CIS 18 CIS 16.12"],
            "confidence": 0.71,
            "rationale": (
                "Control text covers 'software deployments' — which includes "
                "security-motivated code deployments (patching vulnerabilities "
                "in application code). Absence from the change management process "
                "means absence from vulnerability management tracking as well."
            ),
            "label": "high_confidence_inference",  # FIX: 0.71 is in 0.70-0.79 band
        }
    ],
    "citations": ["NIST_CSF_2.0:chunk_43", "CIS_18:chunk_31"],
    "analysis_mode": "standard",
}

metadata = {
    "example_id": "cs-0062", "source_type": "core",
    "category": "change_management",
    "source_doc": "SME_interview_20260515",
    "source_section": "Code deployment CM gap — untracked deployments outside change management",
    "created_by": "human", "reviewed": True,
    "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
    "user_content": (
        "Analyze this security control statement and return a complete "
        "ControlAnalysis JSON response:\n\n"
        '"The change management process shall apply to all changes '
        "to production systems, including infrastructure, configuration, "
        'and software deployments."'
    ),
    "assistant_content": "populated by writer",
}

if __name__ == "__main__":
    print("\nControlSense — Fix cs-0062 (cross_domain label correction)")
    print("─" * 52)
    result = validate_and_write(analysis, metadata)
    if result:
        print("cs-0062 written successfully.")
    else:
        print("Fix failed — check schema output above.")
