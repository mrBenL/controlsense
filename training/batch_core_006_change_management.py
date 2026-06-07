"""
ControlSense — Core Training Batch 006
Category: Change Management
Examples: cs-0058 through cs-0069
Run: python3 training/batch_core_006_change_management.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from training.writer import validate_and_write

EXAMPLES = []

# ── cs-0058 ── Patching outside change windows (nuanced) ─────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "All changes to production systems, including security patches, "
            "shall be implemented during approved change windows."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.PS-01", "confidence": 0.88,
                "rationale": (
                    "PR.PS-01 requires configuration management practices "
                    "to be established and applied. Change windows are a "
                    "core configuration management control — enforcing that "
                    "changes occur in controlled, scheduled, and observable windows."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 4.1", "confidence": 0.84,
                "rationale": (
                    "CIS 4.1 requires establishing and maintaining a secure "
                    "configuration process. Change window enforcement is "
                    "a process element ensuring configuration changes occur "
                    "under controlled conditions."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Patches are routinely applied outside approved change windows. "
                "Under vulnerability SLA pressure, administrators apply "
                "critical patches directly to production without opening "
                "a change request or waiting for the next window. "
                "The patch is applied but not documented, not reviewed, "
                "and not observable to the change management process. "
                "The SLA is met; the change management control is bypassed."
            ),
            (
                "No detection mechanism for out-of-window changes. "
                "If unauthorized changes are not detected, they are not "
                "reported, investigated, or corrected — creating a "
                "systematic compliance gap that exists only in the data "
                "system, not in reality."
            ),
            (
                "Change window definitions conflict with operational reality. "
                "Windows defined without input from system owners may conflict "
                "with peak usage periods, maintenance obligations, or "
                "business cycles — pushing administrators toward out-of-window "
                "changes as the practical alternative."
            ),
            (
                "Emergency change process is used to retroactively authorize "
                "already-applied patches. The emergency change process exists "
                "for genuine emergencies; using it to document changes already "
                "applied undermines its purpose and inflates emergency change counts."
            ),
        ],
        "remediation_suggestions": [
            (
                "Implement change detection: file integrity monitoring or "
                "configuration drift detection identifies production changes "
                "outside change windows and alerts the change management team "
                "automatically."
            ),
            (
                "Define pre-authorized change types: routine, low-risk patches "
                "on defined system types may be pre-authorized for application "
                "within a broader maintenance window without individual CAB review. "
                "Pre-authorization reduces pressure to bypass the process entirely."
            ),
            (
                "Align windows with operational reality: change windows are "
                "defined with system owner input and reviewed annually. "
                "A window that no one can use is not a control."
            ),
            (
                "Distinguish emergency from retroactive authorization: "
                "emergency changes require pre-application CISO or delegate "
                "approval even if brief. Retroactive documentation is a finding, "
                "not an emergency change."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Uncontrolled out-of-window changes introduce configuration "
                "drift, undocumented changes, and reduced change reversibility — "
                "the same conditions that contribute to change-caused incidents."
            ),
            "likelihood": "High — patch SLA pressure consistently drives out-of-window changes.",
            "impact": "Moderate to High — undocumented changes complicate troubleshooting and incident response.",
            "risk_owner_role": "CISO and IT Operations as co-owners — both have accountability for this tension.",
            "acceptance_rationale_guidance": (
                "Document: out-of-window change rate, detection mechanism, "
                "and emergency change use rate as proxy for process adherence."
            ),
            "review_period": "Monthly review of change management metrics including out-of-window change rate.",
            "compensating_controls_required": [
                "Configuration drift detection for all production systems.",
                "Monthly change management exception report to CISO.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_43", "CIS_18:chunk_31"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0058", "source_type": "core",
        "category": "change_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "CM out-of-window — patch SLA pressure vs. change control",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"All changes to production systems, including security patches, '
            'shall be implemented during approved change windows."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0059 ── Incomplete change requests (nuanced) ───────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "All change requests for production systems shall be submitted "
            "with complete documentation, including change description, "
            "risk assessment, test plan, and rollback procedures."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.PS-01", "confidence": 0.87,
                "rationale": (
                    "PR.PS-01 requires configuration management practices "
                    "to be established and applied. Complete change documentation "
                    "is the mechanism ensuring changes are understood, reviewed, "
                    "and reversible."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 4.1", "confidence": 0.83,
                "rationale": (
                    "CIS 4.1 requires a secure configuration process. "
                    "Complete change documentation is a required process "
                    "element for effective configuration management."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Change requests submitted incomplete are approved anyway. "
                "A CAB that approves changes with missing risk assessments, "
                "vague test plans, or absent rollback procedures has normalized "
                "incomplete submissions. The documentation requirement exists; "
                "enforcement does not. 'We always do it this way' is the "
                "organizational defense for systematically incomplete change requests."
            ),
            (
                "Rollback procedures are particularly absent. The highest-value "
                "element of a change request is the rollback plan — "
                "and it is the most frequently missing. Under time pressure, "
                "rollback is deferred to 'we'll figure it out if something breaks.'"
            ),
            (
                "Risk assessments are template completions rather than "
                "actual analysis. A risk assessment section filled with "
                "'Low. Standard change.' on every request has no analytical "
                "value — it is documentation for its own sake."
            ),
            (
                "Test plans reference testing that occurred in development — "
                "not production. 'Tested in dev' is not a test plan for "
                "a production change in a different environment."
            ),
        ],
        "remediation_suggestions": [
            (
                "Enforce submission quality gates: change management tooling "
                "requires completion of all mandatory fields before submission. "
                "CAB coordinators are trained to return incomplete requests "
                "without escalation to the CAB — not to accept them with intent "
                "to follow up."
            ),
            (
                "Require rollback plan specificity: a rollback plan must describe "
                "the specific steps to reverse the change, not 'revert if needed.' "
                "Changes without a specific rollback plan require CISO approval "
                "for production deployment."
            ),
            (
                "Calibrate risk assessment to change type: a tiered risk "
                "assessment template with required fields by change tier. "
                "Standard changes get a pre-approved risk assessment. "
                "Non-standard changes require actual risk analysis."
            ),
            (
                "Require production-environment test evidence: test plans "
                "reference testing in an environment equivalent to production. "
                "Development-only testing is flagged as elevated risk."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Incomplete change requests approved by a CAB that normalizes "
                "incomplete documentation produce changes without rollback "
                "plans — when changes fail in production, recovery is improvised."
            ),
            "likelihood": "High — CAB normalization of incomplete submissions is extremely common.",
            "impact": "High — changes without rollback plans produce extended outages when they fail.",
            "risk_owner_role": "CISO and Change Management process owner.",
            "acceptance_rationale_guidance": (
                "Document: percentage of changes with complete documentation, "
                "rollback plan completion rate, and CAB return rate for "
                "incomplete submissions."
            ),
            "review_period": "Monthly change quality metrics reviewed by CISO.",
            "compensating_controls_required": [
                "Mandatory rollback plan review for changes on critical systems.",
                "Post-change review process to evaluate change quality retrospectively.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_43", "CIS_18:chunk_31"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0059", "source_type": "core",
        "category": "change_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "CM completeness — missing rollback plans and normalized incomplete submissions",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"All change requests for production systems shall be submitted '
            "with complete documentation, including change description, "
            'risk assessment, test plan, and rollback procedures."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0060 ── No rollback plan (nuanced) ─────────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "A rollback plan shall be documented and approved for every "
            "change to production systems prior to implementation."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.PS-01", "confidence": 0.87,
                "rationale": (
                    "PR.PS-01 requires configuration management practices. "
                    "Rollback plans are the reversibility mechanism ensuring "
                    "production changes can be undone — a required element "
                    "of mature configuration management."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.RP-03", "confidence": 0.79,
                "rationale": (
                    "RC.RP-03 requires the integrity of the organization's "
                    "infrastructure to be verified after recovery. "
                    "Rollback is a recovery mechanism when changes cause "
                    "production issues."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 4.1", "confidence": 0.82,
                "rationale": (
                    "CIS 4.1 requires a secure configuration process. "
                    "Documented rollback as a required change element "
                    "is a process completeness requirement."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Rollback plans are absent from the majority of change requests. "
                "Despite being required, rollback is the documentation element "
                "most consistently skipped. Under time pressure to submit "
                "and receive approval, the rollback section is completed with "
                "'revert if needed' or left blank — and CABs approve anyway."
            ),
            (
                "Rollback plans exist on paper but have never been tested. "
                "A rollback plan that describes a database restore procedure "
                "that has not been tested in the production environment "
                "is an untested hypothesis — it may work, it may not."
            ),
            (
                "Some changes are executed without a reversible path. "
                "Data migrations, schema changes, and certain infrastructure "
                "changes cannot be simply reversed — an approved change plan "
                "that doesn't acknowledge this creates false confidence in "
                "reversibility. The plan should document that rollback is "
                "not available and describe the forward-recovery procedure instead."
            ),
            (
                "Rollback procedure is not rehearsed by the team implementing "
                "the change. The person executing the rollback under pressure "
                "may never have performed it. Rollback familiarity degrades "
                "further for after-hours changes with reduced staffing."
            ),
        ],
        "remediation_suggestions": [
            (
                "Require rollback specificity: rollback plans must include "
                "step-by-step procedures, the person responsible for execution, "
                "the maximum time to complete rollback, and the success "
                "verification method. 'Revert if needed' is not an approved rollback plan."
            ),
            (
                "Acknowledge irreversible changes explicitly: for changes "
                "that cannot be reversed, the change plan must explicitly "
                "document that rollback is not available and describe the "
                "forward-recovery procedure. Irreversible changes require "
                "elevated CAB scrutiny."
            ),
            (
                "Require rollback dry runs for critical changes: changes "
                "to tier-1 systems require a rollback rehearsal in a "
                "non-production environment before production implementation."
            ),
            (
                "CAB rollback plan review: CAB review includes explicit "
                "evaluation of rollback plan quality. Vague rollback plans "
                "are a change approval blocker."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Production changes without tested rollback plans — when they "
                "fail — produce extended outages while recovery is improvised "
                "under pressure. The change window for recovery is consumed "
                "by figuring out how to undo what was done."
            ),
            "likelihood": "High — rollback plan absence on most change requests is near-universal.",
            "impact": "High — change failure without rollback = extended outage duration.",
            "risk_owner_role": "CISO and Change Management process owner.",
            "acceptance_rationale_guidance": (
                "Document: rollback plan completion rate, rollback plan testing "
                "frequency, and irreversible change approval process."
            ),
            "review_period": "Monthly change quality review. Post-incident review for any change-related outage.",
            "compensating_controls_required": [
                "Automated pre-change snapshot/backup for critical systems.",
                "Rollback execution rehearsal required for changes on critical systems.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_43", "CIS_18:chunk_31"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0060", "source_type": "core",
        "category": "change_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "Rollback plan — absent or untested, irreversible change gap",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"A rollback plan shall be documented and approved for every '
            'change to production systems prior to implementation."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0061 ── Emergency change process abuse (nuanced) ──────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Emergency changes to production systems shall be authorized "
            "by a designated approver and documented in the change "
            "management system within 24 hours of implementation."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.PS-01", "confidence": 0.85,
                "rationale": (
                    "PR.PS-01 requires configuration management practices. "
                    "Emergency change procedures are a required element — "
                    "providing a controlled path for urgent changes that "
                    "cannot wait for standard CAB review."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 4.1", "confidence": 0.82,
                "rationale": (
                    "CIS 4.1 requires a secure configuration process. "
                    "Emergency change governance is a required process element "
                    "to prevent the exception from becoming the norm."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Emergency change process is chronically overused — it becomes "
                "the path of least resistance for standard changes that "
                "administrators don't want to route through the standard process. "
                "A high emergency change rate (>10-15% of total changes) "
                "signals process bypass, not operational urgency. "
                "The emergency process exists to serve genuine emergencies; "
                "when it serves standard changes, both processes are compromised."
            ),
            (
                "'Designated approver' is too broadly defined — multiple "
                "approvers with no approval criteria allow inconsistent "
                "emergency authorizations. One approver may require "
                "genuine justification; another approves all requests. "
                "Emergency change approval becomes effectively self-service."
            ),
            (
                "Post-implementation documentation is frequently not completed "
                "within 24 hours. The 24-hour requirement is treated as "
                "aspirational — documentation is completed during the next "
                "CAB review, days later, or not at all."
            ),
            (
                "Emergency changes don't receive post-implementation review. "
                "Standard changes have PIR requirements; emergency changes — "
                "which by definition are higher risk and more compressed — "
                "frequently skip PIR entirely."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define emergency criteria explicitly: an emergency change "
                "requires documented evidence of a genuine operational emergency "
                "(active incident, service outage, imminent breach) — "
                "not 'we didn't plan far enough ahead.' The approver validates "
                "the criteria, not just the change."
            ),
            (
                "Monitor emergency change rate as a KPI: emergency changes "
                "above 10% of total changes trigger a process review. "
                "Report emergency change rate to CISO monthly."
            ),
            (
                "Require PIR for all emergency changes: emergency changes "
                "represent exactly the conditions where PIR is most valuable — "
                "high pressure, compressed timeline, reduced review. "
                "PIR for emergency changes is mandatory within 5 business days."
            ),
            (
                "Single approver with defined criteria: the emergency change "
                "approver role is assigned to a single person (or defined rotation) "
                "with explicit approval criteria — preventing inconsistent "
                "authorization standards."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Emergency change process overuse degrades both the standard "
                "and emergency processes — changes avoid scrutiny, "
                "documentation is incomplete, and the genuine emergency "
                "process becomes indistinguishable from the standard bypass."
            ),
            "likelihood": "High — emergency change overuse is a near-universal change management failure pattern.",
            "impact": "Moderate — control degradation and undocumented changes accumulate as systemic risk.",
            "risk_owner_role": "CISO and Change Management process owner.",
            "acceptance_rationale_guidance": (
                "Document: current emergency change rate, approval criteria, "
                "PIR completion rate for emergency changes."
            ),
            "review_period": "Monthly emergency change rate report to CISO.",
            "compensating_controls_required": [
                "Monthly emergency change review to validate genuine emergency classification.",
                "PIR required for all emergency changes.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_43", "CIS_18:chunk_31"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0061", "source_type": "core",
        "category": "change_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "Emergency change overuse — process bypass and weak approval criteria",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Emergency changes to production systems shall be authorized '
            "by a designated approver and documented in the change "
            'management system within 24 hours of implementation."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0062 ── Application code deployment change management gap (tricky) ─────
EXAMPLES.append((
    {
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
                    "CIS 4.1 requires a secure configuration process covering "
                    "enterprise assets. Application deployments are changes "
                    "to enterprise assets requiring the same process."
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
                    "are not tracked as changes. The same pattern Ben identified: "
                    "OS and container patching is visible; code-level patching is not."
                ),
                "frameworks": ["NIST CSF 2.0 PR.PS-06", "CIS 18 CIS 16.12"],
                "confidence": 0.71,
                "rationale": (
                    "Control text covers 'software deployments' — which includes "
                    "security-motivated code deployments (patching vulnerabilities "
                    "in application code). Absence of these from the change "
                    "management process means they are also absent from "
                    "vulnerability management tracking."
                ),
                "label": "moderate_confidence_inference",
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_43", "CIS_18:chunk_31"],
        "analysis_mode": "standard",
    },
    {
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
    },
))

# ── cs-0063 ── Application code security patching visibility (tricky) ─────────
EXAMPLES.append((
    {
        "control_text": (
            "Security vulnerabilities identified in application code shall "
            "be remediated through the organization's software development "
            "and deployment processes."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.PS-06", "confidence": 0.89,
                "rationale": (
                    "PR.PS-06 requires secure software development practices "
                    "to be integrated. Code security vulnerability remediation "
                    "is a secure development practice implemented through "
                    "the SDLC and deployment pipeline."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 16.2", "confidence": 0.86,
                "rationale": (
                    "CIS 16.2 requires establishing and maintaining a process "
                    "to accept and address software vulnerabilities — "
                    "directly addressing the code security remediation process "
                    "this control requires."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Code-level security patching is invisible to the security "
                "governance program. OS patches are tracked in the vulnerability "
                "management system; container patches are visible in registries. "
                "Application code security fixes — OWASP Top 10, injection "
                "flaws, authentication defects — are deployed as regular "
                "code releases with no security-specific tracking, no SLA, "
                "and no CISO visibility. The remediation happens; the security "
                "program doesn't know it did."
            ),
            (
                "No security-flagged deployment path for code fixes. "
                "A developer who discovers and fixes a SQL injection vulnerability "
                "deploys it through the same pipeline as a UI color change — "
                "without triggering any security review, change management "
                "escalation, or compliance tracking."
            ),
            (
                "SAST/DAST findings are not linked to deployed fixes. "
                "The security team discovers vulnerabilities through scanning; "
                "developers fix them in code. The link between 'finding closed' "
                "and 'code deployed with the fix' is not established — "
                "creating a gap in remediation verification."
            ),
            (
                "Developer security knowledge varies — code 'fixes' may not "
                "actually fix the vulnerability. A developer without security "
                "training who patches a vulnerability reported by SAST "
                "may apply an ineffective fix that the scanner doesn't catch "
                "on the next run."
            ),
        ],
        "remediation_suggestions": [
            (
                "Tag security fixes in version control and deployment pipeline: "
                "commits and deployments that address security vulnerabilities "
                "are tagged with the corresponding finding ID. This creates "
                "a traceable link from finding through remediation to deployment."
            ),
            (
                "Define code security remediation SLAs equivalent to infrastructure: "
                "critical code vulnerabilities in 30 days, high in 60 days, "
                "medium in 90 days. SLAs are tracked in the same system "
                "as infrastructure vulnerability SLAs."
            ),
            (
                "Require security team verification of critical code fixes: "
                "code changes addressing critical vulnerabilities require "
                "security team code review before deployment — developer "
                "self-assessment is not sufficient for critical security findings."
            ),
            (
                "Provide developer security training for common vulnerability classes: "
                "developers responsible for remediating SAST findings must have "
                "training in the vulnerability class they are fixing."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Application code vulnerabilities remediated through standard "
                "development pipelines — without security tagging, SLAs, "
                "or CISO visibility — create a compliance gap between "
                "what the security program reports and what risk actually exists."
            ),
            "likelihood": "High — code-level vulnerability governance gaps are near-universal outside mature DevSecOps.",
            "impact": "High — application-layer vulnerabilities are the dominant web-facing breach vector.",
            "risk_owner_role": "CISO with Development Leadership for pipeline integration.",
            "acceptance_rationale_guidance": (
                "Document: how code security fixes are tracked, whether "
                "SLAs apply, and security team visibility into remediation status."
            ),
            "review_period": "Quarterly review of code vulnerability SLA compliance.",
            "compensating_controls_required": [
                "WAF on all production web applications as compensating control for unpatched code vulnerabilities.",
                "Regular DAST scanning to detect unresolved vulnerabilities in deployed code.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_47", "CIS_18:chunk_119"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0063", "source_type": "core",
        "category": "change_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "Code security patching — invisible to governance, no SLA, no tracking",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Security vulnerabilities identified in application code shall '
            "be remediated through the organization's software development "
            'and deployment processes."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0064 ── Post-implementation review gap (straightforward) ───────────────
EXAMPLES.append((
    {
        "control_text": (
            "A post-implementation review shall be conducted for all "
            "significant changes to production systems to verify the "
            "change achieved its objectives without adverse effects."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.IM-01", "confidence": 0.83,
                "rationale": (
                    "ID.IM-01 requires improvements to be identified from "
                    "evaluations. Post-implementation reviews are the "
                    "change-level evaluation generating improvement inputs "
                    "for the change management process."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 4.1", "confidence": 0.81,
                "rationale": (
                    "CIS 4.1 requires a secure configuration process. "
                    "PIR is the feedback loop that validates configuration "
                    "changes achieved their intended security posture."
                ),
            },
        ],
        "gaps_identified": [
            (
                "'Significant' is undefined — each team determines significance "
                "independently, and the threshold is consistently set below "
                "what's actually significant. PIR requirements effectively "
                "apply to very few changes."
            ),
            (
                "PIR is completed by the implementing team, not an independent "
                "reviewer. Self-assessment PIR has the same limitation as "
                "self-assessment vulnerability closure — the team assesses "
                "its own work as successful."
            ),
            (
                "PIR findings are not tracked. PIR reports are written; "
                "lessons learned are not extracted, assigned, or tracked. "
                "The PIR exists as a document, not as a process improvement mechanism."
            ),
            (
                "No feedback loop from PIR to change request template. "
                "Recurring patterns in PIR findings (consistently missing "
                "rollback plans, consistently underestimated impact, "
                "consistently inadequate test plans) never feed back into "
                "change process improvement."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define significance criteria: PIR is required for all changes "
                "to tier-1 systems, all emergency changes, and all changes "
                "that caused unplanned service impact. Significance is "
                "criteria-based, not subjective."
            ),
            (
                "Require independent PIR for critical system changes: "
                "PIR for tier-1 system changes is conducted by a party "
                "other than the implementing team — change management team "
                "or security team involvement required."
            ),
            (
                "Extract and track PIR findings: each PIR that identifies "
                "a gap generates an action item with owner and deadline. "
                "Open PIR actions are reviewed at monthly change management meetings."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "PIR without independent review, tracked findings, or "
                "process feedback is documentation without governance — "
                "the same change quality problems recur without detection."
            ),
            "likelihood": "High — PIR as documentation-only exercise is extremely common.",
            "impact": "Low to Moderate — compounding process quality degradation over time.",
            "risk_owner_role": "Change Management process owner.",
            "acceptance_rationale_guidance": (
                "Document: PIR completion rate, review independence, "
                "and finding closure rate."
            ),
            "review_period": "Monthly change quality metrics including PIR completion and finding status.",
            "compensating_controls_required": [
                "Change-caused incident tracking as a proxy metric for PIR quality.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_22", "CIS_18:chunk_31"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0064", "source_type": "core",
        "category": "change_management",
        "source_doc": "best_practice_20260515",
        "source_section": "PIR — undefined significance, self-assessment, and untracked findings",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"A post-implementation review shall be conducted for all '
            "significant changes to production systems to verify the "
            'change achieved its objectives without adverse effects."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0065 ── Vendor/third-party change notification (nuanced) ───────────────
EXAMPLES.append((
    {
        "control_text": (
            "Third-party vendors providing critical services shall notify "
            "the organization of planned changes to their systems or "
            "services with sufficient advance notice."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-05", "confidence": 0.84,
                "rationale": (
                    "GV.SC-05 requires cybersecurity requirements in supplier "
                    "agreements. Change notification is a required provision "
                    "for services where vendor changes affect organizational "
                    "security posture."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.PS-01", "confidence": 0.78,
                "rationale": (
                    "PR.PS-01 requires configuration management practices. "
                    "Vendor changes to integrated systems affect the "
                    "organization's configuration — notification enables "
                    "the organization to assess and prepare."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 15.4", "confidence": 0.82,
                "rationale": (
                    "CIS 15.4 requires contracts to include security requirements. "
                    "Change notification is a security provision preventing "
                    "unilateral vendor changes from disrupting organizational systems."
                ),
            },
        ],
        "gaps_identified": [
            (
                "'Sufficient advance notice' is undefined. Without a defined "
                "notice period in contracts, 'sufficient' is interpreted by "
                "the vendor. Emergency maintenance with same-day notice, "
                "API changes with 7-day notice, and major version upgrades "
                "with 30-day notice may all be 'sufficient' by different "
                "vendor interpretations."
            ),
            (
                "Vendor changes affecting organizational integrations are "
                "not required to be assessed before implementation. "
                "A vendor API change that breaks an organizational integration "
                "is discovered in production, not through a coordinated "
                "change review process."
            ),
            (
                "Change notification is not in vendor contracts. Most vendor "
                "service agreements do not include explicit change notification "
                "requirements — vendors change their services according to "
                "their own change management processes."
            ),
            (
                "No organizational process for reviewing vendor change notifications. "
                "Even when notifications are received, there is no process "
                "for triaging them, assessing organizational impact, "
                "or coordinating organizational response."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define notice periods by change type in contracts: "
                "planned maintenance (48 hours minimum), service feature changes "
                "(30 days), major version changes or deprecations (90 days), "
                "security-significant changes (immediate notification)."
            ),
            (
                "Establish a vendor change review process: vendor notifications "
                "are routed to a named reviewer who assesses organizational "
                "impact and coordinates response where needed."
            ),
            (
                "Require change notification for API and integration changes: "
                "any change that could affect organizational integrations "
                "requires 30-day advance notice with a testing window before production."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Vendor changes without defined notification requirements "
                "reach organizational systems without coordination — "
                "breaking integrations, changing security configurations, "
                "and altering service behavior without organizational knowledge."
            ),
            "likelihood": "Moderate — vendor change notifications are ad hoc without contractual requirements.",
            "impact": "Moderate to High — depending on the criticality of the affected integration.",
            "risk_owner_role": "CISO with Procurement for contract requirements.",
            "acceptance_rationale_guidance": (
                "Document: which critical vendor contracts include change "
                "notification requirements and the organizational review process."
            ),
            "review_period": "Annual contract review for notification provisions.",
            "compensating_controls_required": [
                "Integration health monitoring to detect vendor change impacts.",
                "Vendor communication subscriptions (release notes, security advisories).",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_15", "CIS_18:chunk_114"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0065", "source_type": "core",
        "category": "change_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Vendor change notification — undefined notice periods and absent contracts",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Third-party vendors providing critical services shall notify '
            "the organization of planned changes to their systems or "
            'services with sufficient advance notice."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0066 ── Configuration drift detection (straightforward) ────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Production system configurations shall be monitored for "
            "unauthorized changes, and deviations from approved baselines "
            "shall be detected and remediated."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "DETECT",
                "category": "DE.CM-09", "confidence": 0.87,
                "rationale": (
                    "DE.CM-09 requires computing hardware and software to be "
                    "monitored for unauthorized component activity. Configuration "
                    "drift monitoring detects unauthorized changes to established baselines."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.PS-01", "confidence": 0.84,
                "rationale": (
                    "PR.PS-01 requires configuration management practices. "
                    "Drift detection is the enforcement mechanism for "
                    "configuration baselines — detecting when the actual "
                    "state diverges from the approved state."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 4.1", "confidence": 0.83,
                "rationale": (
                    "CIS 4.1 requires a secure configuration process. "
                    "Drift detection is the continuous monitoring element "
                    "of that process — ensuring the process is effective "
                    "over time, not just at initial deployment."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No baseline exists to detect drift from. Configuration "
                "monitoring requires a known-good baseline — without it, "
                "'deviation' cannot be defined. Many organizations lack "
                "documented production configuration baselines for critical systems."
            ),
            (
                "Configuration monitoring is manual or periodic. Automated "
                "drift detection that alerts in real time is absent — "
                "drift is discovered during audits or incident investigations, "
                "not as it occurs."
            ),
            (
                "Drift remediation process is undefined. When drift is detected, "
                "the process for determining whether it is authorized, "
                "investigating its origin, and remediating it is absent."
            ),
        ],
        "remediation_suggestions": [
            (
                "Establish configuration baselines: document the known-good "
                "configuration for each critical system class. Baselines are "
                "reviewed after each authorized change and used as the "
                "reference for drift detection."
            ),
            (
                "Implement automated drift detection: file integrity monitoring "
                "and configuration management tooling detect configuration "
                "changes in real time and alert the security team. "
                "Integration with the change management system distinguishes "
                "authorized from unauthorized changes."
            ),
            (
                "Define drift response process: unauthorized drift triggers "
                "an investigation to determine origin. Confirmed unauthorized "
                "change is an incident. Configuration is remediated or the "
                "change is retroactively authorized through the change management process."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undetected configuration drift allows attacker-introduced "
                "persistence mechanisms, backdoors, and privilege escalation "
                "paths to exist in production systems without detection."
            ),
            "likelihood": "Moderate — configuration drift without detection is common in environments without FIM or CSPM.",
            "impact": "High — undetected unauthorized configuration changes may represent active compromise.",
            "risk_owner_role": "CISO or Security Operations Center.",
            "acceptance_rationale_guidance": (
                "Document: baseline existence, drift detection mechanism, "
                "and response process."
            ),
            "review_period": "Continuous automated detection. Quarterly manual baseline review.",
            "compensating_controls_required": [
                "File integrity monitoring on critical system files and configurations.",
                "SIEM alerting on configuration change events.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_79", "CIS_18:chunk_31"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0066", "source_type": "core",
        "category": "change_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Configuration drift — absent baseline and manual detection",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Production system configurations shall be monitored for '
            "unauthorized changes, and deviations from approved baselines "
            'shall be detected and remediated."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0067 ── Change impact assessment (nuanced) ─────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "A risk and impact assessment shall be completed for all "
            "proposed changes to production systems prior to CAB review."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.PS-01", "confidence": 0.86,
                "rationale": (
                    "PR.PS-01 requires configuration management practices. "
                    "Pre-change risk assessment is a required element ensuring "
                    "changes are reviewed for security impact before implementation."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 4.1", "confidence": 0.83,
                "rationale": (
                    "CIS 4.1 requires a secure configuration process. "
                    "Risk assessment as a pre-change step is a required "
                    "process element for identifying and mitigating "
                    "configuration change risk."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Impact assessments are template completions, not actual analysis. "
                "A risk field completed with 'Low — standard change' "
                "on every change request reflects a culture of compliance "
                "with the form, not compliance with the intent. "
                "Actual risk analysis requires considering what could go wrong, "
                "what systems are affected, and what the impact of failure would be."
            ),
            (
                "Security impact is not a distinct assessment element. "
                "General risk assessment covers operational risk, "
                "availability risk, and change risk — security-specific "
                "impact (does this change create new attack surface, "
                "modify access controls, affect encryption, change logging?) "
                "is not separately assessed."
            ),
            (
                "Downstream dependency impact is not assessed. A change to "
                "a shared service may affect dozens of dependent systems — "
                "change risk assessment focuses on the target system "
                "without mapping to dependent services."
            ),
        ],
        "remediation_suggestions": [
            (
                "Require security impact as a distinct assessment section: "
                "does this change create new attack surface? affect access "
                "controls? modify authentication? disable logging? "
                "Each question is specifically answered, not summarized as 'low.'"
            ),
            (
                "Require dependency mapping for changes to shared services: "
                "changes to systems with multiple dependents require "
                "a dependency impact assessment identifying all potentially "
                "affected downstream services."
            ),
            (
                "CAB quality review: CAB evaluates whether risk assessments "
                "contain substantive analysis. Template completions without "
                "evidence of analysis are returned for revision."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Checkbox risk assessments provide no risk intelligence — "
                "they satisfy the form requirement while contributing nothing "
                "to the change management process."
            ),
            "likelihood": "High — template risk assessment completion is the dominant behavior.",
            "impact": "Moderate — unidentified change risk results in change-caused incidents.",
            "risk_owner_role": "Change Management process owner with CISO oversight for security impact.",
            "acceptance_rationale_guidance": (
                "Document: what quality controls exist for risk assessment "
                "completeness and how security impact is assessed."
            ),
            "review_period": "Monthly sampling of change risk assessments for quality.",
            "compensating_controls_required": [
                "Security team review for changes to security-relevant systems.",
                "Post-change incident rate tracking as proxy for risk assessment quality.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_43", "CIS_18:chunk_31"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0067", "source_type": "core",
        "category": "change_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Change impact assessment — template compliance without substantive analysis",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"A risk and impact assessment shall be completed for all '
            'proposed changes to production systems prior to CAB review."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0068 ── CAB bypass for urgent changes (nuanced) ────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "All non-emergency changes to production systems shall be "
            "reviewed and approved by the Change Advisory Board prior "
            "to implementation."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.PS-01", "confidence": 0.88,
                "rationale": (
                    "PR.PS-01 requires configuration management practices. "
                    "CAB review is the primary governance mechanism ensuring "
                    "changes are assessed for risk before production implementation."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 4.1", "confidence": 0.84,
                "rationale": (
                    "CIS 4.1 requires a secure configuration process. "
                    "CAB approval is the process control ensuring changes "
                    "meet security and operational standards before implementation."
                ),
            },
        ],
        "gaps_identified": [
            (
                "CAB bypass occurs when changes are urgent but not emergency. "
                "'We need this today but it's not technically an emergency' "
                "leads to changes submitted after implementation, verbal "
                "approval from a single stakeholder, or misclassification "
                "as an emergency change. The CAB structure exists; "
                "the culture of working around it is equally real."
            ),
            (
                "CAB meeting cadence creates bypass pressure. A weekly CAB "
                "means a change submitted Monday must wait until Friday — "
                "business pressure for a Tuesday change drives bypass. "
                "The process frequency doesn't match operational reality."
            ),
            (
                "CAB approval authority is unclear for off-cycle changes. "
                "What happens when a change is needed between CAB meetings "
                "and doesn't qualify as an emergency? The gap between "
                "standard and emergency creates a process gray zone "
                "that is consistently resolved by bypass."
            ),
            (
                "Bypassed CAB changes are not detected or reported. "
                "Changes that skip CAB review are not distinguishable "
                "from pre-authorized changes without specific detection controls."
            ),
        ],
        "remediation_suggestions": [
            (
                "Add an expedited review path: a lightweight, same-day "
                "CAB review process for urgent non-emergency changes — "
                "CISO or delegate review within 4 hours. This closes "
                "the gap between standard (weekly) and emergency (immediate) "
                "without eliminating the review step."
            ),
            (
                "Increase CAB cadence or enable async approvals: high-volume "
                "change environments may require twice-weekly CAB or an "
                "async approval workflow for lower-risk changes."
            ),
            (
                "Define pre-authorized standard changes: a catalog of "
                "routine, low-risk changes approved by the CAB as a class — "
                "individual instances don't require CAB review. "
                "Pre-authorization removes bypass pressure for the lowest-risk changes."
            ),
            (
                "Detect CAB bypass: change detection compared to change "
                "management records identifies production changes without "
                "corresponding approved change requests."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "CAB bypass driven by process gaps and business pressure "
                "produces unreviewed production changes — systematically "
                "evading the control designed to catch high-risk changes "
                "before they cause incidents."
            ),
            "likelihood": "High — CAB bypass under urgent conditions is a universal change management challenge.",
            "impact": "High — unreviewed high-risk changes are a primary source of change-caused incidents.",
            "risk_owner_role": "CISO and Change Management process owner.",
            "acceptance_rationale_guidance": (
                "Document: expedited review path availability, pre-authorized "
                "change catalog, and CAB bypass detection mechanism."
            ),
            "review_period": "Monthly review of bypass rate and expedited review utilization.",
            "compensating_controls_required": [
                "Configuration drift detection to identify unauthorized production changes.",
                "Monthly change management exception report.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_43", "CIS_18:chunk_31"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0068", "source_type": "core",
        "category": "change_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "CAB bypass — process cadence gaps and urgent-but-not-emergency gray zone",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"All non-emergency changes to production systems shall be '
            "reviewed and approved by the Change Advisory Board prior "
            'to implementation."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0069 ── Change management scope — container deployments (nuanced) ──────
EXAMPLES.append((
    {
        "control_text": (
            "Container image updates and deployments to production "
            "environments shall be managed through the organization's "
            "change management process."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.PS-02", "confidence": 0.87,
                "rationale": (
                    "PR.PS-02 requires software to be maintained commensurate "
                    "with risk. Container image updates are software maintenance "
                    "events requiring the same change management discipline "
                    "as other software updates."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.PS-01", "confidence": 0.83,
                "rationale": (
                    "PR.PS-01 requires configuration management practices. "
                    "Container deployments change the production configuration — "
                    "they are configuration changes requiring the same discipline."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 4.1", "confidence": 0.82,
                "rationale": (
                    "CIS 4.1 requires a secure configuration process for "
                    "enterprise assets. Containerized workloads are enterprise "
                    "assets requiring equivalent configuration management."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Container deployments are managed by DevOps tooling outside "
                "the change management process. Kubernetes deployments, "
                "image tag updates, and Helm chart changes are automated "
                "through CI/CD pipelines — producing dozens of production "
                "changes daily with no change tickets, no CAB visibility, "
                "and no rollback documentation in the change management system."
            ),
            (
                "Container rollback is defined in deployment tooling but not "
                "integrated with change management. A Kubernetes rollback "
                "is operationally possible; whether it triggers a change "
                "record, notifies the change management team, or is reviewed "
                "in a PIR depends entirely on DevOps team practice."
            ),
            (
                "Container image updates include security patches and feature "
                "changes without distinction. A container image rebuild that "
                "only updates a vulnerable base image should be fast-tracked; "
                "one that includes application code changes requires more scrutiny. "
                "No tiering by change content exists."
            ),
        ],
        "remediation_suggestions": [
            (
                "Integrate container deployments into change management: "
                "CI/CD pipeline triggers change tickets automatically for "
                "production container deployments. Change records include "
                "image name, tag, digest, and change classification."
            ),
            (
                "Define container change tiers: security patch-only image "
                "rebuilds are pre-authorized. Application code changes "
                "in container deployments require standard change review. "
                "Significant architectural changes require CAB review."
            ),
            (
                "Report container rollbacks to change management: automated "
                "rollback events generate change notifications to the "
                "change management team for investigation and PIR."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Container deployments outside change management are "
                "production changes invisible to the governance process — "
                "the same risk as code deployment exclusion, applied to "
                "the container layer specifically."
            ),
            "likelihood": "High — container deployment change management integration is absent in most organizations.",
            "impact": "High — untracked container changes complicate incident response and security governance.",
            "risk_owner_role": "CISO with DevOps/Platform Engineering.",
            "acceptance_rationale_guidance": (
                "Document: container deployment governance approach, tier "
                "definitions, and rollback reporting process."
            ),
            "review_period": "Quarterly review of container change management integration.",
            "compensating_controls_required": [
                "Automated container deployment logging with image digest tracking.",
                "Container registry scanning to ensure only approved images are deployable.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_44", "CIS_18:chunk_31"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0069", "source_type": "core",
        "category": "change_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "Container change management — CI/CD pipeline deployments outside governance",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Container image updates and deployments to production '
            "environments shall be managed through the organization's "
            'change management process."'
        ),
        "assistant_content": "populated by writer",
    },
))


# ── BATCH RUNNER ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\nControlSense — Writing batch_core_006_change_management")
    print(f"{'─' * 56}")
    success = 0
    for analysis_dict, metadata_dict in EXAMPLES:
        if validate_and_write(analysis_dict, metadata_dict):
            success += 1
    print(f"{'─' * 56}")
    print(f"Written: {success} / {len(EXAMPLES)}")
    print(f"\nRun python3 training/writer.py to verify total count.")
