"""
ControlSense — Core Training Batch 005
Category: Third-Party Risk
Examples: cs-0048 through cs-0057
Run: python3 training/batch_core_005_third_party_risk.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from training.writer import validate_and_write

EXAMPLES = []

# ── cs-0048 ── Global vendor handoff failure (nuanced) ────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Third-party vendors with access to organizational systems or "
            "data shall be subject to security risk assessments prior to "
            "onboarding and on an annual basis thereafter."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-06", "confidence": 0.89,
                "rationale": (
                    "GV.SC-06 requires planning and due diligence to reduce "
                    "risks before entering supplier relationships. Pre-onboarding "
                    "assessment directly implements this requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-07", "confidence": 0.84,
                "rationale": (
                    "GV.SC-07 requires supplier risks to be understood and "
                    "recorded. Annual reassessment maintains the currency "
                    "of that risk record."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 15.5", "confidence": 0.87,
                "rationale": (
                    "CIS 15.5 directly requires assessing service providers — "
                    "the assessment requirement this control establishes."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Global organizations cannot always execute clean vendor "
                "assessment handoffs across regions. A vendor assessed in "
                "North America may be onboarded by a regional team in APAC "
                "without access to the original assessment — resulting in "
                "duplicate assessments, inconsistent results, or the regional "
                "team skipping assessment entirely because they assume "
                "it was done centrally. The handoff mechanism is undefined "
                "or operationally impossible across time zones and organizational silos."
            ),
            (
                "Annual reassessment is not systematically tracked. Vendors "
                "onboarded with an initial assessment accumulate beyond their "
                "annual review dates without triggering a reassessment. "
                "Discovery of overdue assessments occurs during audits, "
                "not through proactive program management."
            ),
            (
                "Assessment results are not shared across regional teams. "
                "A vendor risk finding identified by one regional team "
                "is not visible to other regions managing the same vendor — "
                "creating inconsistent risk management for the same third party."
            ),
            (
                "'Prior to onboarding' is not operationally enforced. Procurement "
                "timelines and business pressure result in vendor access "
                "being granted while the assessment is in progress — "
                "the assessment becomes a retroactive compliance exercise."
            ),
        ],
        "remediation_suggestions": [
            (
                "Centralize vendor risk records: a global vendor risk register "
                "with assessment results is accessible to all regional teams. "
                "No region onboards a vendor without checking the central register "
                "first — and contributing results back to it."
            ),
            (
                "Automate reassessment due-date tracking: assessment expiry "
                "dates are tracked in the vendor register. 90-day advance "
                "notice to the assessment team and vendor owner. "
                "Overdue assessments are reported to CISO monthly."
            ),
            (
                "Enforce pre-access gate: vendor system or data access is "
                "blocked by a technical or process gate until assessment "
                "completion is recorded. 'In progress' does not open the gate."
            ),
            (
                "Define regional assessment authority and escalation: "
                "which regions can assess independently, which require "
                "central review, and how findings are escalated across "
                "the global organization."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Fragmented vendor assessment across global regions produces "
                "inconsistent onboarding gates — high-risk vendors onboarded "
                "in one region are known risks in another. Annual reassessment "
                "gaps leave vendor risk records stale during the period "
                "of highest change."
            ),
            "likelihood": "High — global vendor program fragmentation is near-universal without centralized tooling.",
            "impact": "High — vendor access gaps are a primary supply chain attack vector.",
            "risk_owner_role": "CISO with regional security leads as co-owners.",
            "acceptance_rationale_guidance": (
                "Document: regional assessment process, central register "
                "existence, reassessment tracking mechanism, and pre-access "
                "gate status."
            ),
            "review_period": "Quarterly review of overdue vendor assessments.",
            "compensating_controls_required": [
                "Vendor risk register accessible to all regional teams.",
                "Automated overdue assessment reporting to CISO.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_16", "CIS_18:chunk_113"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0048", "source_type": "core",
        "category": "third_party_risk",
        "source_doc": "SME_interview_20260515",
        "source_section": "TPR global handoff — regional fragmentation and assessment currency",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Third-party vendors with access to organizational systems or '
            "data shall be subject to security risk assessments prior to "
            'onboarding and on an annual basis thereafter."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0049 ── Expired vendor agreements (nuanced) ────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Third-party vendor agreements shall include security requirements "
            "and shall be reviewed annually to confirm provisions remain "
            "current and enforceable."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-05", "confidence": 0.91,
                "rationale": (
                    "GV.SC-05 requires cybersecurity requirements to be "
                    "prioritized and integrated into supplier agreements. "
                    "Annual review to confirm currency is maintenance "
                    "of that requirement."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 15.4", "confidence": 0.88,
                "rationale": (
                    "CIS 15.4 requires service provider contracts to include "
                    "security requirements — and implies those requirements "
                    "remain active and enforceable throughout the relationship."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Expired agreements discovered still in operational use. "
                "Vendors operate under expired contracts for months or years "
                "before discovery — typically during audits rather than through "
                "proactive lifecycle management. During the expired period, "
                "security provisions are legally unenforceable. Incident response, "
                "audit rights, and data handling obligations cannot be compelled."
            ),
            (
                "Renewed contracts are not validated against original security "
                "provisions. Contract renewals are processed by procurement "
                "with legal boilerplate — security-specific provisions from "
                "the original contract may be absent from the renewal. "
                "The organization believes security provisions carry forward; "
                "they may have been dropped."
            ),
            (
                "No centralized tracking of agreement expiry dates. "
                "Contract expiry is tracked by procurement; security provisions "
                "are owned by the security team — they operate without "
                "visibility into each other's status. Expired agreements "
                "are a coordination gap between two teams."
            ),
            (
                "Security requirements in contracts are not validated against "
                "current organizational standards. An agreement from three "
                "years ago may reference outdated encryption standards, "
                "retired frameworks, or superseded policies — "
                "creating a compliance gap between contractual obligations "
                "and current requirements."
            ),
        ],
        "remediation_suggestions": [
            (
                "Implement security-aware contract lifecycle management: "
                "security team receives 180-day advance notice of contract "
                "renewals for vendors with security provisions. Security "
                "review of renewal terms is required before contract execution."
            ),
            (
                "Validate security provisions at every renewal: a security "
                "provisions checklist is completed for each renewal confirming "
                "all required provisions are present. Renewals without security "
                "review are not executed."
            ),
            (
                "Establish a joint security/procurement contract registry: "
                "expiry dates, security provision status, and last security "
                "review date in a single system accessible to both teams."
            ),
            (
                "Update contract templates for current standards: security "
                "provisions in contract templates are reviewed annually "
                "against current organizational standards and regulatory requirements."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Expired or unchecked vendor agreements leave security "
                "provisions legally unenforceable — incident response "
                "obligations, audit rights, and data handling requirements "
                "cannot be compelled without a valid contract."
            ),
            "likelihood": "High — expired agreement discovery during audits is extremely common.",
            "impact": "High — legal unenforceability of security provisions during incidents removes key response mechanisms.",
            "risk_owner_role": "CISO with Procurement/Legal as co-owners for contract lifecycle.",
            "acceptance_rationale_guidance": (
                "Document: current inventory of agreements with expiry dates, "
                "renewal review process, and security provision validation "
                "procedure."
            ),
            "review_period": "Quarterly review of contract expiry dates. Security team access to contract registry.",
            "compensating_controls_required": [
                "Technical access controls not dependent on contractual provisions for enforcement.",
                "Vendor access logging independent of contractual audit rights.",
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
        "example_id": "cs-0049", "source_type": "core",
        "category": "third_party_risk",
        "source_doc": "SME_interview_20260515",
        "source_section": "Expired vendor agreements — unvalidated renewals and unenforceable security provisions",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Third-party vendor agreements shall include security requirements '
            "and shall be reviewed annually to confirm provisions remain "
            'current and enforceable."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0050 ── BAA lifecycle management (nuanced) ─────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Business Associate Agreements shall be executed with all "
            "vendors and subcontractors that create, receive, maintain, "
            "or transmit protected health information on behalf of the "
            "covered entity."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OC-03", "confidence": 0.87,
                "rationale": (
                    "GV.OC-03 requires legal and regulatory requirements to "
                    "be understood and inform risk management. HIPAA BAA "
                    "requirements are a legal obligation that must drive "
                    "vendor relationship management."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-05", "confidence": 0.84,
                "rationale": (
                    "GV.SC-05 requires cybersecurity requirements in supplier "
                    "agreements. BAAs are the HIPAA-required form of that "
                    "requirement for PHI-handling business associates."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 15.4", "confidence": 0.82,
                "rationale": (
                    "CIS 15.4 requires contracts to include security requirements. "
                    "BAAs are the HIPAA-mandated security and privacy requirement "
                    "contracts for PHI-handling third parties."
                ),
            },
        ],
        "gaps_identified": [
            (
                "BAA inventory is not maintained — new vendors onboarded "
                "without identifying PHI-handling scope. Vendors onboarded "
                "for one purpose may incidentally receive PHI (e.g., "
                "a cloud backup vendor, a help desk platform, a billing system) "
                "without triggering BAA execution. PHI flows to business "
                "associates without a valid BAA, creating HIPAA breach exposure."
            ),
            (
                "BAAs are not updated when vendor services or PHI handling "
                "scope changes. A BAA executed for a specific service becomes "
                "insufficient when the vendor expands services to include "
                "additional PHI categories — the original BAA does not cover "
                "the expanded scope."
            ),
            (
                "BAA lifecycle mirrors general agreement lifecycle gap: "
                "expired BAAs discovered in operational use. Same root cause "
                "as general expired agreements — procurement/legal tracks "
                "expiry; security/privacy teams are not notified."
            ),
            (
                "Subcontractor BAAs are not verified. The primary BAA requires "
                "business associates to ensure subcontractors also execute BAAs — "
                "but this downstream BAA execution is typically self-attested "
                "and not independently verified. Fourth-party PHI exposure "
                "goes undetected."
            ),
        ],
        "remediation_suggestions": [
            (
                "Maintain a BAA inventory: all PHI-handling vendors are identified "
                "and their BAA status (current, expired, pending) is tracked. "
                "New vendor onboarding includes a PHI-handling assessment "
                "to trigger BAA execution where required."
            ),
            (
                "Tie BAA review to service scope changes: any change to vendor "
                "services that expands PHI handling triggers BAA review "
                "and amendment. Scope change review is a required procurement step."
            ),
            (
                "Verify subcontractor BAA execution: primary BAA includes "
                "a requirement for business associates to provide subcontractor "
                "BAA evidence on request. Annual audit confirms downstream coverage."
            ),
            (
                "Integrate BAA expiry into contract lifecycle management: "
                "BAA expiry triggers the same advance notification as general "
                "contract renewals — with privacy officer involvement required."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "PHI flowing to business associates without a valid BAA is "
                "a direct HIPAA violation — independent of whether a breach "
                "occurs. Discovery creates immediate regulatory exposure."
            ),
            "likelihood": "Moderate — BAA inventory gaps are common, particularly for indirect PHI flows.",
            "impact": "Critical — HIPAA violations from missing BAAs trigger mandatory self-reporting and potential OCR enforcement.",
            "risk_owner_role": "Privacy Officer and CISO as co-owners with Legal oversight.",
            "acceptance_rationale_guidance": (
                "Document: PHI-handling vendor inventory, BAA status for "
                "each, expiry tracking mechanism, and subcontractor coverage "
                "verification process. HIPAA risk acceptance requires privacy "
                "officer and legal counsel review."
            ),
            "review_period": "Annual BAA inventory audit. Triggered by any vendor service scope change.",
            "compensating_controls_required": [
                "Data flow mapping to identify all PHI flows to third parties.",
                "Privacy officer review required for any new PHI-handling vendor onboarding.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_14", "CIS_18:chunk_114"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0050", "source_type": "core",
        "category": "third_party_risk",
        "source_doc": "SME_interview_20260515",
        "source_section": "BAA lifecycle — inventory gaps and scope change triggers",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Business Associate Agreements shall be executed with all '
            "vendors and subcontractors that create, receive, maintain, "
            "or transmit protected health information on behalf of the "
            'covered entity."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0051 ── Fourth-party risk (nuanced) ────────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Third-party vendors shall be required to manage security risks "
            "within their own supply chains, including subcontractors and "
            "service providers with access to organizational data."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-09", "confidence": 0.83,
                "rationale": (
                    "GV.SC-09 requires supply chain security practices to "
                    "be integrated into cybersecurity programs. Requiring "
                    "vendors to manage their own supply chains extends "
                    "the organization's supply chain risk posture downstream."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-07", "confidence": 0.77,
                "rationale": (
                    "GV.SC-07 requires risks from suppliers and third parties "
                    "to be understood and recorded. Fourth-party risk is "
                    "an extension of supplier risk that must be understood "
                    "even when direct visibility is limited."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 15.4", "confidence": 0.79,
                "rationale": (
                    "CIS 15.4 requires contracts to include security requirements. "
                    "Fourth-party management obligations must be contractual "
                    "requirements, not aspirational expectations."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Fourth-party (vendor's vendor) risk is not assessed or even "
                "identified. Organizations assess their direct vendors but have "
                "no visibility into who those vendors rely on. Supply chain "
                "attacks (SolarWinds, MOVEit, XZ Utils) exploit exactly "
                "this fourth-party blind spot — a trusted vendor "
                "compromised through their own vendor."
            ),
            (
                "Vendor contracts do not require notification of subcontractor "
                "changes. When a primary vendor adds a new subcontractor "
                "with access to organizational data, no notification is required — "
                "the organizational data footprint expands without knowledge."
            ),
            (
                "Sensitive data may flow to fourth parties without organizational "
                "knowledge. A vendor using a cloud sub-processor, a development "
                "contractor, or a managed service provider may route "
                "organizational data through those parties — "
                "without the organization knowing."
            ),
            (
                "No mechanism to verify fourth-party security practices. "
                "Even when contractual requirements exist, there is no "
                "practical way to audit a vendor's vendor — creating an "
                "unverifiable contractual obligation."
            ),
        ],
        "remediation_suggestions": [
            (
                "Require fourth-party disclosure in vendor contracts: primary "
                "vendors must disclose subcontractors with access to organizational "
                "data at contract execution and notify of any changes with "
                "30 days advance notice."
            ),
            (
                "Require contractual flow-down: primary vendor contracts must "
                "include a requirement that security obligations flow down "
                "to subcontractors. Evidence of flow-down is provided on request."
            ),
            (
                "Focus fourth-party scrutiny on critical vendors: for "
                "tier-1 critical vendors, require an annual attestation "
                "of subcontractor security practices — SOC 2 or equivalent "
                "for subcontractors with direct data access."
            ),
            (
                "Monitor supply chain threat intelligence: ISAC membership "
                "and threat intelligence feeds provide early warning of "
                "fourth-party compromises in the industry supply chain."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Fourth-party blind spots mean the organization's security "
                "posture depends on vendors it has never assessed — "
                "the trust chain is only as strong as its weakest unmapped link."
            ),
            "likelihood": "Moderate — fourth-party attacks are less frequent but high-impact when they occur.",
            "impact": "Critical — supply chain attacks at the fourth-party level are difficult to detect and broadly impactful.",
            "risk_owner_role": "CISO with Procurement as co-owner for contract flow-down requirements.",
            "acceptance_rationale_guidance": (
                "Document: which critical vendors have fourth-party disclosure "
                "requirements, subcontractor inventory availability, and "
                "attestation process."
            ),
            "review_period": "Annual review of critical vendor fourth-party disclosure and attestation.",
            "compensating_controls_required": [
                "Threat intelligence monitoring for supply chain compromise indicators.",
                "Data minimization to limit organizational data footprint at each vendor tier.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_16", "CIS_18:chunk_115"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0051", "source_type": "core",
        "category": "third_party_risk",
        "source_doc": "best_practice_20260515",
        "source_section": "Fourth-party risk — vendor supply chain blind spots",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Third-party vendors shall be required to manage security risks '
            "within their own supply chains, including subcontractors and "
            'service providers with access to organizational data."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0052 ── Point-in-time vs. continuous monitoring (nuanced) ──────────────
EXAMPLES.append((
    {
        "control_text": (
            "Third-party vendors with access to sensitive data shall be "
            "assessed for security risk on an annual basis."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-07", "confidence": 0.86,
                "rationale": (
                    "GV.SC-07 requires supplier risks to be understood and "
                    "recorded. Annual assessment is a point-in-time mechanism "
                    "for maintaining that record."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 15.6", "confidence": 0.88,
                "rationale": (
                    "CIS 15.6 requires monitoring service providers — "
                    "a continuous obligation that annual point-in-time "
                    "assessment only partially satisfies."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Annual point-in-time assessment misses changes in vendor "
                "security posture during the year. A vendor assessed clean "
                "in January may suffer a significant breach in March — "
                "the organization learns of it in the following January's "
                "assessment, or not at all. A vendor's security posture "
                "can change dramatically within the 12-month window."
            ),
            (
                "The assessment captures the vendor's current state — "
                "not their security trajectory. A vendor improving steadily "
                "looks identical to a vendor that cleaned up for the assessment "
                "and will deteriorate afterward. Point-in-time assessment "
                "cannot distinguish these cases."
            ),
            (
                "No continuous monitoring signals supplement the annual assessment. "
                "Security ratings, threat intelligence feeds, breach notifications, "
                "and public disclosure monitoring are absent. The organization "
                "has no mechanism to learn of a vendor breach between assessments."
            ),
            (
                "Assessment frequency doesn't differentiate by vendor criticality. "
                "A tier-1 critical vendor with broad data access receives the "
                "same annual assessment as a low-criticality vendor — "
                "misallocating scrutiny."
            ),
        ],
        "remediation_suggestions": [
            (
                "Differentiate assessment frequency by vendor criticality tier: "
                "tier-1 (critical systems, sensitive data) quarterly or "
                "continuous monitoring; tier-2 (significant access) semi-annual; "
                "tier-3 (limited access) annual."
            ),
            (
                "Add continuous monitoring: security ratings services (BitSight, "
                "SecurityScorecard, or equivalent) provide ongoing risk signals "
                "between assessments for critical vendors. Alerts on significant "
                "rating changes trigger immediate review."
            ),
            (
                "Subscribe to breach notification services: vendor breach "
                "notification subscriptions for critical vendors provide "
                "faster notification than public disclosure."
            ),
            (
                "Require vendor security incident notification: contracts "
                "require vendors to notify the organization of security "
                "incidents within 72 hours — the first real-time signal "
                "that point-in-time assessment cannot provide."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Annual assessment provides a single annual data point "
                "for a dynamic risk — vendor security posture can "
                "deteriorate significantly between assessments with no detection."
            ),
            "likelihood": "High — vendor security posture changes continuously; annual assessment misses most changes.",
            "impact": "High — vendor breaches during the assessment gap window expose organizational data without detection.",
            "risk_owner_role": "CISO or Third-Party Risk program owner.",
            "acceptance_rationale_guidance": (
                "Document: vendor criticality tiering, monitoring approach "
                "between assessments for critical vendors, and breach "
                "notification requirement status."
            ),
            "review_period": "Quarterly for tier-1 vendors. Annual for tier-2/3.",
            "compensating_controls_required": [
                "Contractual breach notification requirements for all tier-1 vendors.",
                "Security ratings monitoring for critical vendors.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_16", "CIS_18:chunk_116"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0052", "source_type": "core",
        "category": "third_party_risk",
        "source_doc": "best_practice_20260515",
        "source_section": "Point-in-time vs. continuous monitoring — annual assessment gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Third-party vendors with access to sensitive data shall be '
            'assessed for security risk on an annual basis."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0053 ── Vendor access management (nuanced) ─────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Access granted to third-party vendors shall be limited to "
            "the minimum necessary to perform contracted services and "
            "shall be terminated upon contract expiration or relationship end."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.AA-05", "confidence": 0.89,
                "rationale": (
                    "PR.AA-05 requires access permissions, entitlements, "
                    "and authorizations to be defined, managed, and reviewed — "
                    "directly applicable to vendor access scoping and lifecycle."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-10", "confidence": 0.83,
                "rationale": (
                    "GV.SC-10 requires supply chain risk management plans "
                    "to include provisions for activities after the partnership "
                    "ends — including access termination."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 5.3", "confidence": 0.84,
                "rationale": (
                    "CIS 5.3 requires disabling dormant accounts — "
                    "vendor accounts following contract end are dormant "
                    "accounts that must be disabled per CIS 5.3."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Vendor access is not reviewed when contracted services scope changes. "
                "A vendor originally onboarded for a limited function may "
                "accumulate access through project expansions — each expansion "
                "adding access without removing no-longer-needed permissions. "
                "Minimum necessary access is evaluated once at onboarding "
                "and never revisited."
            ),
            (
                "Vendor accounts are not terminated when engagements end. "
                "Shared service provider credentials and individual vendor "
                "accounts persist after contract expiration because termination "
                "requires a manual process that is not automatically triggered. "
                "Inactive vendor accounts are dormant attack vectors."
            ),
            (
                "Vendor remote access monitoring is absent. What vendors "
                "do during active access sessions is unlogged or unreviewed. "
                "Monitoring vendor activity is a control — not just logging "
                "that the session occurred."
            ),
            (
                "'Terminated upon contract expiration' depends on someone "
                "knowing the contract has expired — which requires the "
                "same contract lifecycle tracking that is commonly absent."
            ),
        ],
        "remediation_suggestions": [
            (
                "Annual vendor access review: all vendor accounts are reviewed "
                "against current contracted services. Access not required "
                "by current contracts is removed immediately."
            ),
            (
                "Automate offboarding trigger: contract expiry in the contract "
                "management system automatically generates a vendor access "
                "termination ticket. Termination is confirmed by the access "
                "management team within 24 hours of expiry."
            ),
            (
                "Log and review vendor sessions: vendor remote access uses "
                "a privileged access management (PAM) solution that records "
                "sessions. Suspicious activity triggers review."
            ),
            (
                "Just-in-time vendor access: high-sensitivity vendor access "
                "is provisioned on-demand for specific sessions rather than "
                "permanently assigned. Credentials are temporary and expire "
                "after the session."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Persistent vendor access beyond contracted scope and after "
                "contract expiration provides standing access to organizational "
                "systems for parties with no current business need."
            ),
            "likelihood": "High — vendor account termination failures are extremely common.",
            "impact": "High — expired vendor accounts are a primary vector for supply chain intrusions.",
            "risk_owner_role": "CISO with Identity/Access Management team and Procurement.",
            "acceptance_rationale_guidance": (
                "Document: vendor account inventory, offboarding trigger "
                "mechanism, access review frequency, and monitoring approach."
            ),
            "review_period": "Quarterly vendor access review. Immediate review at contract change.",
            "compensating_controls_required": [
                "MFA required for all vendor remote access.",
                "Time-limited vendor access credentials requiring periodic renewal.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_35", "CIS_18:chunk_40"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0053", "source_type": "core",
        "category": "third_party_risk",
        "source_doc": "best_practice_20260515",
        "source_section": "Vendor access management — scope creep and termination failures",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Access granted to third-party vendors shall be limited to '
            "the minimum necessary to perform contracted services and "
            'shall be terminated upon contract expiration or relationship end."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0054 ── Vendor incident notification (nuanced) ─────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Third-party vendors shall notify the organization of security "
            "incidents affecting organizational systems or data within "
            "24 hours of discovery."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-05", "confidence": 0.87,
                "rationale": (
                    "GV.SC-05 requires cybersecurity requirements in supplier "
                    "agreements. Incident notification timelines are a required "
                    "provision in supplier agreements."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.CO-03", "confidence": 0.82,
                "rationale": (
                    "RS.CO-03 requires information to be shared consistent "
                    "with response plans. Vendor notification is a required "
                    "information sharing mechanism for third-party incidents."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 15.4", "confidence": 0.84,
                "rationale": (
                    "CIS 15.4 requires contracts to include security requirements. "
                    "Incident notification is a core security provision."
                ),
            },
        ],
        "gaps_identified": [
            (
                "24-hour notification requirement is not in vendor contracts. "
                "'Shall notify' without contractual obligation is an aspiration. "
                "Vendors self-determine when to notify — typically after "
                "internal investigation is complete, legal counsel is consulted, "
                "and public disclosure is inevitable. The organization "
                "learns of vendor incidents from news, not from the vendor."
            ),
            (
                "'Discovery' is undefined — the clock start is ambiguous. "
                "Vendors may argue that 'discovery' occurs when internal "
                "investigation confirms the incident rather than when "
                "suspicious activity is first observed. This interpretation "
                "can delay notification by days or weeks."
            ),
            (
                "Required notification content is not specified. A 24-hour "
                "notification that says 'we had an incident' meets the "
                "literal requirement without providing actionable information — "
                "affected systems, data categories, potential organizational "
                "impact, and remediation status must be required content."
            ),
            (
                "No testing of vendor incident notification. The first time "
                "notification is attempted under real incident conditions "
                "reveals whether contacts are current, escalation paths work, "
                "and required content is actually provided."
            ),
        ],
        "remediation_suggestions": [
            (
                "Make notification requirements contractual: 24-hour notification "
                "with defined required content (incident description, affected "
                "systems, data categories at risk, organizational impact, "
                "remediation steps) must be explicit contract terms with "
                "breach consequences."
            ),
            (
                "Define 'discovery': contracts specify that the notification "
                "clock starts when suspicious activity is first observed or "
                "a security tool generates an alert — not when internal "
                "investigation concludes."
            ),
            (
                "Annual test of notification procedures: include critical vendors "
                "in annual tabletop exercises or conduct a lightweight notification "
                "test to validate contacts and procedures."
            ),
            (
                "Establish vendor security contact registry: a current, validated "
                "security contact for each critical vendor — separate from "
                "account management contacts who may not know the security "
                "escalation process."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Vendor incidents without contractual notification requirements "
                "are discovered through public disclosure — days to weeks "
                "after the organization's data was exposed. Response is reactive "
                "to public events, not proactive from vendor notification."
            ),
            "likelihood": "High — vendor incident notification without contractual obligation is unreliable.",
            "impact": "High — delayed notification extends organizational response time and data exposure window.",
            "risk_owner_role": "CISO with Procurement/Legal for contract remediation.",
            "acceptance_rationale_guidance": (
                "Document: which vendor contracts include notification requirements, "
                "contractual notification timeline, and required content specification."
            ),
            "review_period": "Annual contract review for notification provisions.",
            "compensating_controls_required": [
                "Vendor breach monitoring service for critical vendors.",
                "Rapid response procedures for vendor-sourced incidents.",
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
        "example_id": "cs-0054", "source_type": "core",
        "category": "third_party_risk",
        "source_doc": "best_practice_20260515",
        "source_section": "Vendor incident notification — contractual gap and undefined clock start",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Third-party vendors shall notify the organization of security '
            "incidents affecting organizational systems or data within "
            '24 hours of discovery."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0055 ── Cloud vendor shared responsibility (nuanced) ───────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Cloud service providers shall be assessed for security and "
            "compliance prior to organizational data being processed or "
            "stored in their environments."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-06", "confidence": 0.86,
                "rationale": (
                    "GV.SC-06 requires due diligence before entering supplier "
                    "relationships. CSP assessment before data migration "
                    "directly implements this requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-07", "confidence": 0.82,
                "rationale": (
                    "GV.SC-07 requires supplier risks to be understood. "
                    "Cloud providers present unique risk patterns — "
                    "shared infrastructure, multi-tenancy, and provider "
                    "control of foundational layers — requiring specific assessment."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 15.5", "confidence": 0.83,
                "rationale": (
                    "CIS 15.5 requires assessing service providers. "
                    "Cloud service providers are a critical service provider "
                    "category requiring structured assessment."
                ),
            },
        ],
        "gaps_identified": [
            (
                "CSP compliance attestations (SOC 2 Type II, ISO 27001, FedRAMP) "
                "are treated as complete assessments rather than starting points. "
                "CSP attestations cover the provider's security of their "
                "infrastructure — they do not cover the customer's configuration, "
                "data handling, or security of workloads running on that infrastructure. "
                "Organizations conflate provider certification with organizational compliance."
            ),
            (
                "Shared responsibility model is not understood or documented. "
                "The customer's security responsibilities in each cloud "
                "service model (IaaS, PaaS, SaaS) are not defined — "
                "leading to systematic assumption that the CSP covers "
                "more than it actually does."
            ),
            (
                "Data residency and sovereignty requirements are not assessed. "
                "International cloud deployments may route data through "
                "jurisdictions with government access obligations. "
                "For regulated data (PHI, PCI, export-controlled), "
                "data residency is a compliance requirement — not a preference."
            ),
            (
                "CSP assessment is treated as one-time. Cloud providers "
                "change services, policies, and sub-processors continuously. "
                "A one-time pre-migration assessment becomes stale as the "
                "provider evolves."
            ),
        ],
        "remediation_suggestions": [
            (
                "Document the shared responsibility boundary for each CSP "
                "and service model: a shared responsibility matrix for each "
                "major provider defines exactly what the CSP covers and what "
                "the organization must implement independently."
            ),
            (
                "Supplement CSP attestations with organizational configuration "
                "assessment: use CSPM tools to assess the organization's "
                "cloud configuration against security benchmarks — "
                "addressing the gap that CSP attestations don't cover."
            ),
            (
                "Document data residency requirements per data classification: "
                "PHI, PCI data, PII, and confidential information each have "
                "defined permitted residency regions. Cloud deployments are "
                "validated against these requirements."
            ),
            (
                "Annual CSP review: CSP policy changes, new sub-processors, "
                "and service updates are reviewed annually for security impact. "
                "Subscribe to CSP security advisory feeds."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Misunderstanding the shared responsibility model leads to "
                "unaddressed customer-side security obligations — "
                "the CSP's compliance posture does not transfer to "
                "the customer's workloads and configurations."
            ),
            "likelihood": "High — shared responsibility model misunderstanding is the most common cloud security gap.",
            "impact": "High — customer-side security gaps in cloud environments are the primary cloud breach cause.",
            "risk_owner_role": "CISO with cloud platform engineering and Legal for data residency.",
            "acceptance_rationale_guidance": (
                "Document: shared responsibility matrix for each CSP, "
                "CSPM tool coverage, and data residency requirements by "
                "data classification."
            ),
            "review_period": "Annual CSP assessment review. Triggered by major CSP policy or service changes.",
            "compensating_controls_required": [
                "CSPM tool continuously assessing cloud configuration.",
                "Cloud access security broker (CASB) for SaaS data governance.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_16", "CIS_18:chunk_115"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0055", "source_type": "core",
        "category": "third_party_risk",
        "source_doc": "best_practice_20260515",
        "source_section": "Cloud vendor assessment — shared responsibility gap and attestation conflation",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Cloud service providers shall be assessed for security and '
            "compliance prior to organizational data being processed or "
            'stored in their environments."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0056 ── Vendor data handling requirements (straightforward) ────────────
EXAMPLES.append((
    {
        "control_text": (
            "Third-party vendors shall handle organizational data in "
            "accordance with the organization's data classification and "
            "handling requirements as specified in vendor agreements."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-05", "confidence": 0.86,
                "rationale": (
                    "GV.SC-05 requires cybersecurity requirements in supplier "
                    "agreements. Data handling requirements are a core "
                    "cybersecurity provision in any agreement involving "
                    "organizational data."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.DS-01", "confidence": 0.79,
                "rationale": (
                    "PR.DS-01 requires data at rest to be protected. "
                    "Vendor data handling requirements extend protection "
                    "obligations to third-party environments."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 15.4", "confidence": 0.82,
                "rationale": (
                    "CIS 15.4 requires contracts to include security requirements. "
                    "Data classification and handling requirements are "
                    "a required contract provision."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Vendor data handling requirements are specified in contracts "
                "but not verified. Self-attestation is the only compliance "
                "mechanism — vendors assert compliance without audit rights "
                "being exercised."
            ),
            (
                "Data retention and disposal requirements are not specified "
                "in contracts. Organizational data retained by vendors "
                "beyond the relationship period, or disposed of insecurely, "
                "creates ongoing exposure — without specific contract provisions, "
                "disposal is at vendor discretion."
            ),
            (
                "Subcontractors receiving data from primary vendors are not "
                "bound by the same handling requirements. The handoff gap "
                "applies to data handling obligations as much as security assessments."
            ),
            (
                "Data handling requirements are not updated when the organization's "
                "classification standards change. Contracts referencing superseded "
                "classification standards create compliance ambiguity."
            ),
        ],
        "remediation_suggestions": [
            (
                "Require annual data handling attestation: vendors must attest "
                "annually to compliance with organizational data handling "
                "requirements. Critical vendors provide third-party audit "
                "evidence (SOC 2, ISO 27001 or equivalent)."
            ),
            (
                "Specify data retention and disposal: contracts define "
                "maximum retention period, disposal method (NIST 800-88 "
                "or equivalent), and evidence of disposal on relationship end."
            ),
            (
                "Flow-down data handling requirements: contracts require vendors "
                "to apply equivalent handling requirements to subcontractors "
                "receiving organizational data."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unverified vendor data handling allows organizational data "
                "to be retained, processed, or disposed of inconsistently "
                "with organizational requirements — creating privacy, "
                "regulatory, and breach exposure."
            ),
            "likelihood": "Moderate — self-attestation without verification is common.",
            "impact": "High — data handling failures at vendors can create organizational regulatory liability.",
            "risk_owner_role": "CISO with Privacy Officer and Procurement.",
            "acceptance_rationale_guidance": (
                "Document: verification mechanism for vendor data handling, "
                "disposal requirements, and subcontractor flow-down status."
            ),
            "review_period": "Annual attestation collection and periodic audit of critical vendors.",
            "compensating_controls_required": [
                "Data loss prevention monitoring on outbound data flows to vendors.",
                "Data minimization to reduce organizational data footprint at vendors.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_38", "CIS_18:chunk_114"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0056", "source_type": "core",
        "category": "third_party_risk",
        "source_doc": "best_practice_20260515",
        "source_section": "Vendor data handling — unverified compliance and disposal gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Third-party vendors shall handle organizational data in '
            "accordance with the organization's data classification and "
            'handling requirements as specified in vendor agreements."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0057 ── Vendor decommissioning (straightforward) ───────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall follow a formal offboarding process "
            "for third-party vendors upon relationship termination, "
            "including access revocation, data return or destruction, "
            "and agreement closure."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-10", "confidence": 0.89,
                "rationale": (
                    "GV.SC-10 directly requires supply chain risk management "
                    "plans to include provisions for activities after the "
                    "conclusion of a partnership — exactly this control's purpose."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 15.7", "confidence": 0.88,
                "rationale": (
                    "CIS 15.7 directly requires securely decommissioning "
                    "service providers — exact alignment with this control."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No formal offboarding process exists — termination is informal. "
                "When a vendor relationship ends, access revocation depends "
                "on someone remembering to initiate it. The same contract "
                "expiry tracking gap that leaves agreements expired leaves "
                "vendor access active after termination."
            ),
            (
                "Data return or destruction requirements are absent from most "
                "vendor agreements. Upon termination, organizational data "
                "held by the vendor has no defined disposition — "
                "it may be retained indefinitely in vendor backup systems."
            ),
            (
                "No checklist for offboarding completeness. Without a checklist, "
                "access revocation may be partial — cloud consoles terminated "
                "while API credentials or VPN access persists."
            ),
            (
                "Offboarding is not triggered automatically. In large organizations, "
                "vendor offboarding requires someone to initiate a ticket — "
                "there is no automatic trigger from contract end, procurement "
                "closure, or access expiry."
            ),
        ],
        "remediation_suggestions": [
            (
                "Create a vendor offboarding checklist: access revocation "
                "by access type (VPN, API, cloud console, SSO), data return "
                "or destruction confirmation, credential invalidation, "
                "and agreement closure — each with a named owner."
            ),
            (
                "Automate offboarding trigger: contract expiry in the contract "
                "management system generates an offboarding ticket automatically. "
                "Offboarding is tracked to completion."
            ),
            (
                "Require data disposition documentation: vendors confirm "
                "in writing that organizational data has been destroyed "
                "per agreed method (NIST 800-88 or equivalent) within 30 "
                "days of relationship end. Written confirmation is retained."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Informal vendor offboarding leaves access active and "
                "organizational data retained at former vendors — "
                "creating standing access by parties with no current "
                "business relationship."
            ),
            "likelihood": "High — manual offboarding without automation consistently produces missed steps.",
            "impact": "High — retained vendor access is a primary vector for post-relationship intrusion.",
            "risk_owner_role": "CISO with Procurement and Identity/Access Management.",
            "acceptance_rationale_guidance": (
                "Document: offboarding checklist existence, trigger mechanism, "
                "and data disposition process."
            ),
            "review_period": "Quarterly audit of vendor account activity to detect persistent post-termination access.",
            "compensating_controls_required": [
                "Quarterly access review to detect vendor accounts active after contract end.",
                "Automated credential expiry for vendor accounts with no contract renewal.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_17", "CIS_18:chunk_117"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0057", "source_type": "core",
        "category": "third_party_risk",
        "source_doc": "best_practice_20260515",
        "source_section": "Vendor offboarding — informal termination and data disposition gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall follow a formal offboarding process '
            "for third-party vendors upon relationship termination, "
            "including access revocation, data return or destruction, "
            'and agreement closure."'
        ),
        "assistant_content": "populated by writer",
    },
))


# ── BATCH RUNNER ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\nControlSense — Writing batch_core_005_third_party_risk")
    print(f"{'─' * 56}")
    success = 0
    for analysis_dict, metadata_dict in EXAMPLES:
        if validate_and_write(analysis_dict, metadata_dict):
            success += 1
    print(f"{'─' * 56}")
    print(f"Written: {success} / {len(EXAMPLES)}")
    print(f"\nRun python3 training/writer.py to verify total count.")
