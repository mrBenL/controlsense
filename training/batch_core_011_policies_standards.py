"""
ControlSense — Core Training Batch 011
Category: Policies and Standards
Examples: cs-0134 through cs-0153
Domain note: This batch reflects practitioner-level security governance
  expertise in policy lifecycle management, framework coverage, and
  compliance program delivery.
Run: python3 training/batch_core_011_policies_standards.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from training.writer import validate_and_write

EXAMPLES = []

# ── cs-0134 ── Policy lifecycle management — no review schedule (nuanced) ─────
EXAMPLES.append((
    {
        "control_text": (
            "Information security policies shall be reviewed and updated "
            "on a defined periodic basis to ensure they remain accurate, "
            "current, and aligned with organizational risk."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-01", "confidence": 0.89,
                "rationale": (
                    "GV.PO-01 requires organizational cybersecurity policy "
                    "to be established based on organizational mission and "
                    "risk management strategy. 'Established' implies ongoing "
                    "maintenance — policy currency is a continuous governance "
                    "obligation, not a one-time publication event."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-02", "confidence": 0.85,
                "rationale": (
                    "GV.PO-02 requires policies to be communicated and enforced. "
                    "A policy that hasn't been reviewed in three years may "
                    "reference decommissioned systems, superseded frameworks, "
                    "or outdated requirements — enforcing it becomes either "
                    "impossible or counterproductive."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 14.1", "confidence": 0.79,
                "rationale": (
                    "CIS 14.1 requires maintaining a security awareness program, "
                    "which depends on current policy. Stale policies undermine "
                    "training accuracy — employees trained against outdated "
                    "policies are trained incorrectly."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No formal review schedule exists — policies are reviewed "
                "when someone notices they're stale. Policies without "
                "a defined review cycle accumulate age silently. "
                "Discovery of a five-year-old password policy still "
                "requiring 8-character minimums, or an incident response "
                "policy referencing a SIEM that was decommissioned two years "
                "ago, typically happens during an audit — not through "
                "proactive governance."
            ),
            (
                "Review schedule exists but isn't enforced. A policy "
                "calendar with annual review dates that no one is accountable "
                "for executing produces the same result as no schedule. "
                "Policies slip their review dates without detection or "
                "consequence; the calendar is a documentation artifact, "
                "not an operational control."
            ),
            (
                "Environmental triggers don't prompt policy review. "
                "New systems, regulatory changes, framework version updates, "
                "and security incidents all create conditions where policies "
                "may be out of date — but without event-driven triggers, "
                "outdated policies persist until the next scheduled cycle."
            ),
            (
                "Policy age is not visible to leadership. Without lifecycle "
                "metrics (average policy age, overdue reviews, policies "
                "referencing decommissioned systems), the CISO cannot report "
                "on policy program health or prioritize review resources."
            ),
        ],
        "remediation_suggestions": [
            (
                "Establish a formal policy review calendar with named owners: "
                "each policy has a review date, a named policy owner "
                "accountable for review, and an escalation path when "
                "reviews are missed. The calendar is maintained in a "
                "governance tool, not a spreadsheet."
            ),
            (
                "Define event-driven review triggers: new or significantly "
                "changed systems, regulatory updates, framework version releases, "
                "and security incidents trigger a targeted policy review "
                "within 60 days. Triggers are documented in the policy "
                "lifecycle management procedure."
            ),
            (
                "Report policy age and lifecycle metrics to CISO: monthly "
                "metrics include policy age distribution, overdue review count, "
                "and policies flagged by event-driven triggers. "
                "Overdue reviews escalate to CISO at 30 days past due."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unreviewed policies create compliance exposure when they "
                "reference decommissioned systems, superseded requirements, "
                "or outdated controls — employees follow policies that "
                "no longer reflect organizational intent or regulatory obligation."
            ),
            "likelihood": "High — policy review schedule gaps are a primary finding in security governance assessments.",
            "impact": "High — stale policies create compliance gaps, audit findings, and employee confusion about current requirements.",
            "risk_owner_role": "CISO with policy owners as co-accountable parties.",
            "acceptance_rationale_guidance": (
                "Document: policy inventory with last review dates, review "
                "schedule, escalation mechanism, and event-trigger process."
            ),
            "review_period": "Monthly policy lifecycle health review by CISO.",
            "compensating_controls_required": [
                "Policy review date visible in policy headers — employees know when a policy was last reviewed.",
                "Immediate flagging of policies referencing decommissioned systems during asset inventory updates.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_11", "NIST_CSF_2.0:chunk_12"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0134", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "SME_interview_20260515",
        "source_section": "Policy lifecycle — absent review schedule, no event triggers, no metrics",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Information security policies shall be reviewed and updated '
            "on a defined periodic basis to ensure they remain accurate, "
            'current, and aligned with organizational risk."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0135 ── Policy owner accountability (nuanced) ─────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Each information security policy shall have a designated "
            "policy owner responsible for its accuracy, review, and "
            "enforcement."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RR-01", "confidence": 0.86,
                "rationale": (
                    "GV.RR-01 requires organizational leadership to be "
                    "accountable for cybersecurity risk. Policy ownership "
                    "is the accountability mechanism for individual policy "
                    "currency and enforcement — without named owners, "
                    "policies are nobody's responsibility."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-02", "confidence": 0.83,
                "rationale": (
                    "GV.PO-02 requires policies to be enforced. Enforcement "
                    "requires an accountable party — a policy without a named "
                    "owner is enforced by no one specifically."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Policy owners are named in documents but never informed "
                "of their ownership responsibilities. The most common "
                "gap: HR Director is listed as policy owner for the "
                "acceptable use policy; HR Director has never been told, "
                "has never reviewed the policy, and would be surprised "
                "to learn they are accountable for its currency. "
                "Ownership in documentation without ownership in practice "
                "is the same as no ownership."
            ),
            (
                "Policy ownership is assigned to roles that have no ability "
                "to fulfill the responsibility. A policy owned by 'IT' "
                "or 'the Security Team' is owned by a group, not an "
                "individual — accountability diffuses across the group "
                "until it belongs to no one."
            ),
            (
                "Policy owners are not re-assigned when the named individual "
                "changes roles or leaves. Policies accumulate departed-employee "
                "owners discovered during audits — with no one currently "
                "accountable for content that may be years out of date."
            ),
            (
                "Owners lack the technical context to fulfill the ownership "
                "role. A business unit leader named as policy owner for a "
                "technical security standard they don't have the background "
                "to evaluate is a nominal owner — they can sign a review "
                "attestation without meaningful review."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define ownership responsibilities explicitly: each policy "
                "owner is informed in writing of their responsibilities — "
                "annual review, attestation of accuracy, exception decision "
                "authority, and escalation obligations. Owners acknowledge "
                "responsibilities annually."
            ),
            (
                "Assign individual owners, not team owners: each policy "
                "has one named individual as primary owner and one "
                "as backup. Team-level ownership is not accepted."
            ),
            (
                "Implement departure-triggered ownership transfer: HR "
                "offboarding includes a policy ownership transfer step. "
                "Departing owners must assign replacement owners before "
                "departure is complete."
            ),
            (
                "Match owner expertise to policy content: technical policies "
                "require technically-informed owners; business-facing policies "
                "may have business unit owners with security team co-ownership. "
                "The owner must have the competency to evaluate what they own."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Nominal policy ownership without accountability, informed "
                "responsibility, and expertise produces policies that "
                "exist without anyone genuinely responsible for their "
                "accuracy or enforcement."
            ),
            "likelihood": "High — nominal policy ownership is the dominant pattern in policy governance programs.",
            "impact": "High — unowned policies accumulate inaccuracies and become unenforceable.",
            "risk_owner_role": "CISO as policy program owner.",
            "acceptance_rationale_guidance": (
                "Document: owner communication status, ownership acknowledgment "
                "process, departure transfer procedure, and owner expertise validation."
            ),
            "review_period": "Annual owner acknowledgment. Triggered by organizational changes.",
            "compensating_controls_required": [
                "Policy ownership register reviewed quarterly for departed or role-changed owners.",
                "Security team co-ownership of all technical policies regardless of business unit primary owner.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_13", "NIST_CSF_2.0:chunk_12"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0135", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "SME_interview_20260515",
        "source_section": "Policy ownership — nominal ownership without responsibility, expertise, or continuity",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Each information security policy shall have a designated '
            "policy owner responsible for its accuracy, review, and "
            'enforcement."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0136 ── Policy acknowledgment — annual vs. change-triggered (tricky) ───
EXAMPLES.append((
    {
        "control_text": (
            "All employees shall acknowledge the organization's information "
            "security policies annually."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-02", "confidence": 0.87,
                "rationale": (
                    "GV.PO-02 requires policies to be communicated and enforced. "
                    "Annual acknowledgment is the primary mechanism for "
                    "confirming that employees have received and understood "
                    "current policy content."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 14.1", "confidence": 0.82,
                "rationale": (
                    "CIS 14.1 requires a security awareness program. "
                    "Policy acknowledgment is a core program element — "
                    "it closes the loop between policy publication and "
                    "employee obligation."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Annual acknowledgment doesn't cover policy changes between "
                "cycles. PCI DSS Requirement 12.6.2 requires security policies "
                "to be acknowledged at least annually AND when policies "
                "are updated — the change-triggered acknowledgment requirement "
                "is systematically absent. An employee who acknowledged "
                "policy in January and had a significant policy change "
                "in June has not acknowledged the current policy content."
            ),
            (
                "Acknowledgment confirms receipt, not comprehension. "
                "A checkbox acknowledging 'I have read the information "
                "security policies' can be completed in seconds without "
                "reading anything. The acknowledgment process doesn't "
                "distinguish between an employee who read and understood "
                "the policies and one who clicked through. "
                "Compliance is documented; comprehension is not measured."
            ),
            (
                "No process to identify employees who haven't acknowledged. "
                "Annual acknowledgment campaigns track completion rates "
                "but don't consistently enforce completion. Employees who "
                "miss the acknowledgment window retain full access — "
                "the non-acknowledgment has no operational consequence."
            ),
            (
                "Acknowledgment systems don't version-control what was acknowledged. "
                "An employee acknowledged policy version 2.1; the policy "
                "was updated to version 2.2. Whether the employee acknowledged "
                "the current version is not trackable when version "
                "history isn't maintained in the acknowledgment system."
            ),
        ],
        "remediation_suggestions": [
            (
                "Implement change-triggered acknowledgment: when a policy "
                "is materially updated, a new acknowledgment cycle is "
                "triggered for employees subject to that policy. "
                "The acknowledgment system records the policy version "
                "acknowledged."
            ),
            (
                "Enforce acknowledgment through access controls: employees "
                "who have not completed the annual acknowledgment cycle "
                "by the deadline receive escalation to their manager. "
                "For high-security roles, access may be restricted "
                "pending acknowledgment completion."
            ),
            (
                "Add knowledge checks to key policy acknowledgments: "
                "for high-risk policies (data handling, acceptable use, "
                "incident reporting), acknowledgment includes a brief "
                "knowledge check rather than just a signature."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Annual-only acknowledgment without change-triggered cycles "
                "means employees may be unaware of significant policy changes "
                "for up to 11 months — and the organization has no evidence "
                "that current policy obligations have been communicated."
            ),
            "likelihood": "High — change-triggered acknowledgment is absent in most policy governance programs.",
            "impact": "High — PCI DSS Req 12.6.2 violation; employees unaware of changed policy obligations.",
            "risk_owner_role": "CISO with HR and the LMS/policy management platform owner.",
            "acceptance_rationale_guidance": (
                "Document: acknowledgment system capabilities, change-trigger "
                "process, version tracking, and enforcement mechanism."
            ),
            "review_period": "Annual acknowledgment cycle plus triggered cycles at each material policy update.",
            "compensating_controls_required": [
                "Policy change notification to all affected employees via email at time of update.",
                "LMS acknowledgment reporting reviewed monthly for completion gaps.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "supplemental_references": [
            {
                "framework": "NIST 800-53 Rev 5",
                "control_id": "PL-4",
                "control_name": "Rules of Behavior",
                "context_note": (
                    "Here is another way to look at this: PL-4 requires "
                    "rules of behavior to be established and updated, "
                    "with users required to acknowledge the rules before "
                    "authorizing access — and to re-acknowledge when rules "
                    "are revised. This provides the change-triggered "
                    "acknowledgment requirement this control lacks."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=PL-4"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_12", "CIS_18:chunk_104"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0136", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "SME_interview_20260515",
        "source_section": "Policy acknowledgment — annual-only without change-triggered cycles (PCI DSS 12.6.2)",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"All employees shall acknowledge the organization\'s information '
            'security policies annually."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0137 ── Policy exception process (nuanced) ─────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "A formal exception process shall be established for cases "
            "where strict compliance with a policy cannot be achieved, "
            "requiring documented justification, compensating controls, "
            "and time-bound approval."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-02", "confidence": 0.86,
                "rationale": (
                    "GV.PO-02 requires policy exceptions to be managed. "
                    "A formal exception process is the mechanism for managing "
                    "exceptions in a controlled, documented, and time-bounded "
                    "way — preventing exceptions from becoming de facto policy changes."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-07", "confidence": 0.80,
                "rationale": (
                    "GV.RM-07 requires risk decisions to be documented. "
                    "A policy exception is a risk decision — the organization "
                    "accepts a higher risk level for the excepted scope. "
                    "That decision requires the same governance as "
                    "any risk acceptance."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No formal exception process — exceptions are granted verbally "
                "or through informal email approvals with no documentation, "
                "no compensating controls requirement, and no expiry. "
                "Exceptions granted informally accumulate: a single informal "
                "exception for a legacy system can persist for years after "
                "the business justification has expired, creating a permanent "
                "policy deviation that no one is actively managing."
            ),
            (
                "Exceptions are not tracked centrally. Exception requests "
                "approved by individual managers are not visible to the "
                "security team or CISO. The policy says one thing; "
                "the operational reality — shaped by undocumented exceptions — "
                "may be significantly different."
            ),
            (
                "Exceptions don't expire. A time-bound exception is a "
                "temporary accommodation while a permanent solution is "
                "implemented; a permanent exception is a policy change "
                "that hasn't been formalized. Without expiry dates and "
                "renewal requirements, exceptions outlive their justification."
            ),
            (
                "Compensating controls are not required for exceptions. "
                "An exception that reduces security posture without requiring "
                "a compensating control is an uncompensated risk acceptance — "
                "the organization accepts higher risk without any mitigating measure."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define the exception process: formal exception requests "
                "include — policy reference, scope of exception, business "
                "justification, duration requested, compensating controls, "
                "risk assessment, and approving authority. "
                "CISO approval required for all exceptions to high-risk "
                "policy requirements."
            ),
            (
                "Maintain a central exception register: all approved exceptions "
                "are recorded in a central register visible to the security "
                "team and CISO. The register includes expiry dates and "
                "renewal status."
            ),
            (
                "Enforce expiry and review: exceptions expire on their "
                "defined date. Renewal requires resubmission through "
                "the full exception process. Expired exceptions with "
                "no renewal are treated as policy violations, not open exceptions."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Informal exceptions without documentation, compensating "
                "controls, or expiry create unmanaged, invisible deviations "
                "from policy — the security posture is lower than the "
                "policy implies, without any organizational accountability."
            ),
            "likelihood": "High — informal exception management is the dominant pattern.",
            "impact": "High — untracked exceptions create audit findings and obscure true security posture.",
            "risk_owner_role": "CISO as exception approval authority for high-risk policy deviations.",
            "acceptance_rationale_guidance": (
                "Document: exception process definition, register status, "
                "expiry enforcement, and compensating control requirement."
            ),
            "review_period": "Quarterly exception register review. Automated alert for approaching expiry dates.",
            "compensating_controls_required": [
                "Exception register reviewed by CISO quarterly.",
                "Automatic expiry notification 30 days before exception expiry.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_12", "NIST_CSF_2.0:chunk_17"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0137", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "SME_interview_20260515",
        "source_section": "Policy exceptions — informal grants, no tracking, no expiry, no compensating controls",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"A formal exception process shall be established for cases '
            "where strict compliance with a policy cannot be achieved, "
            "requiring documented justification, compensating controls, "
            'and time-bound approval."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0138 ── Policy vs. procedure vs. standard confusion (tricky) ───────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall maintain a policy hierarchy that "
            "distinguishes between policies, standards, procedures, "
            "and guidelines, with each document type serving its "
            "defined governance purpose."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-01", "confidence": 0.84,
                "rationale": (
                    "GV.PO-01 requires cybersecurity policy to be established "
                    "based on risk management strategy. A clear document "
                    "hierarchy is the structural prerequisite for a policy "
                    "program that can be consistently developed, maintained, "
                    "and enforced."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-02", "confidence": 0.81,
                "rationale": (
                    "GV.PO-02 requires policies to be communicated and enforced. "
                    "Documents that mix policy obligations with procedural "
                    "guidance in a single document create enforcement ambiguity — "
                    "what must be done vs. how to do it vs. what is recommended "
                    "is unclear."
                ),
            },
        ],
        "gaps_identified": [
            (
                "The organization has one large document called 'Information "
                "Security Policy' that contains mandatory controls, "
                "recommended practices, specific procedures, and configuration "
                "standards — all in a single document. When the document "
                "is reviewed, everything requires review. When it's updated, "
                "everything requires re-acknowledgment. When procedures "
                "change (frequent), policy re-approval is required — "
                "a governance mismatch that produces either excessive "
                "approvals or stale operational procedures."
            ),
            (
                "Policy language mixes 'shall' (mandatory), 'should' "
                "(recommended), and 'may' (optional) without consistent "
                "definition or enforcement distinction. Employees and "
                "auditors cannot determine from the document what is "
                "mandatory vs. guidance — compliance is inconsistently "
                "interpreted and unevenly enforced."
            ),
            (
                "Standards documents specify the 'what' but are written "
                "as procedures (the 'how'). A password standard that "
                "describes how to configure Azure AD password policies "
                "is a configuration guide — not a standard. When Azure AD "
                "is replaced, the 'standard' requires rewriting even "
                "if the security requirement hasn't changed."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define and enforce a document hierarchy: policy (mandatory "
                "requirements, technology-agnostic, infrequently changed, "
                "executive-approved); standard (specific measurable requirements, "
                "technology-informed, annually reviewed); procedure (step-by-step "
                "how-to, frequently updated, operationally owned); guideline "
                "(recommended practice, not mandatory). Each document type has "
                "a defined template, approval level, and review cycle."
            ),
            (
                "Establish consistent control language: shall = mandatory; "
                "should = recommended; may = optional. Definitions are in "
                "all policy documents. Auditors and compliance reviewers "
                "know what is enforceable."
            ),
            (
                "Separate policy from procedure in existing documents: "
                "a policy modernization project identifies documents that "
                "mix document types and separates them. The policy "
                "contains the 'what must be done'; the procedure contains "
                "'how to do it.'"
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undifferentiated policy documents create enforcement "
                "ambiguity, excessive revision burden, and reviewer "
                "confusion — ultimately producing either over-governed "
                "operational procedures or under-enforced mandatory requirements."
            ),
            "likelihood": "High — document hierarchy confusion is a primary finding in policy governance maturity assessments.",
            "impact": "Moderate to High — enforcement gaps, audit findings, and operational inefficiency from governance-procedure conflation.",
            "risk_owner_role": "CISO with policy program governance lead.",
            "acceptance_rationale_guidance": (
                "Document: current document hierarchy definition, modernization "
                "plan, and control language standardization status."
            ),
            "review_period": "Annual policy program maturity review.",
            "compensating_controls_required": [
                "Policy document type labeling (Policy/Standard/Procedure/Guideline) on all documents.",
                "Control language guide distributed to all policy authors.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_11", "NIST_CSF_2.0:chunk_12"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0138", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "SME_interview_20260515",
        "source_section": "Document hierarchy — policy/procedure/standard conflation and inconsistent control language",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall maintain a policy hierarchy that '
            "distinguishes between policies, standards, procedures, "
            "and guidelines, with each document type serving its "
            'defined governance purpose."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0139 ── Policy not operationalized (tricky) ────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Information security policies shall be operationalized "
            "through supporting standards, procedures, and technical "
            "controls that implement the policy requirements."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-01", "confidence": 0.85,
                "rationale": (
                    "GV.PO-01 requires cybersecurity policy to be established "
                    "based on risk management strategy. Operationalization "
                    "is the translation of that strategy into implementable "
                    "requirements — the gap between policy intent and "
                    "operational reality."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-02", "confidence": 0.83,
                "rationale": (
                    "GV.PO-02 requires policies to be enforced. Enforcement "
                    "requires something to enforce: technical controls, "
                    "procedures, and standards that translate policy language "
                    "into operational reality. A policy that says 'access "
                    "shall be restricted to authorized users' is not "
                    "enforced by the policy itself."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Policy requirements have no implementing controls. "
                "A data classification policy that defines four classification "
                "levels without specifying how data is identified, labeled, "
                "handled, or protected at each level is aspirational. "
                "Employees cannot comply with 'confidential data shall be "
                "encrypted at rest' if there is no standard specifying "
                "the encryption algorithm, key management requirements, "
                "and applicable systems — and no technical control enforcing it."
            ),
            (
                "The policy-to-control traceability chain is absent. "
                "Organizations cannot demonstrate which controls implement "
                "which policy requirements — making compliance verification, "
                "gap analysis, and control rationalization impossible. "
                "Auditors ask 'how do you comply with this policy requirement?' "
                "and the answer is a gesture toward general security practices, "
                "not a specific control reference."
            ),
            (
                "Policy is treated as the control rather than the authority "
                "for controls. Leadership approves the policy and considers "
                "the requirement addressed — the implementing controls, "
                "standards, and procedures that make the policy actionable "
                "are treated as an implementation detail that will happen later. "
                "Later becomes never."
            ),
        ],
        "remediation_suggestions": [
            (
                "Require each policy statement to have at least one implementing "
                "control reference: for each 'shall' requirement in a policy, "
                "the policy owner documents how compliance is achieved — "
                "which standard specifies the detail, which technical control "
                "enforces it, or which procedure operationalizes it."
            ),
            (
                "Maintain a policy-to-control traceability matrix: each policy "
                "requirement is mapped to at least one implementing control, "
                "standard, or procedure. Gaps in the matrix are remediation "
                "priorities."
            ),
            (
                "Include operationalization as a policy publication gate: "
                "policies are not published without a plan for implementation — "
                "the implementing standards and procedures are developed "
                "concurrently with the policy, not after publication."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Published policies without implementing controls are "
                "compliance theater — they create the appearance of governance "
                "without the security outcomes governance is intended to produce."
            ),
            "likelihood": "High — policy-to-control traceability gaps are a primary governance finding.",
            "impact": "High — policy requirements without implementing controls are unenforced requirements.",
            "risk_owner_role": "CISO with policy owners.",
            "acceptance_rationale_guidance": (
                "Document: policy-to-control mapping status, gap identification, "
                "and remediation plan for unimplemented requirements."
            ),
            "review_period": "Annual policy-to-control traceability review.",
            "compensating_controls_required": [
                "Policy-to-control traceability matrix reviewed at every policy update.",
                "Compliance gap register for unimplemented policy requirements.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_11", "NIST_CSF_2.0:chunk_12"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0139", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "SME_interview_20260515",
        "source_section": "Policy operationalization — published requirements without implementing controls",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Information security policies shall be operationalized '
            "through supporting standards, procedures, and technical "
            'controls that implement the policy requirements."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0140 ── Policy scope definition gap (nuanced) ──────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Each information security policy shall define its scope, "
            "including the organizational units, systems, and personnel "
            "to which it applies."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OC-01", "confidence": 0.83,
                "rationale": (
                    "GV.OC-01 requires organizational mission, stakeholder "
                    "expectations, and legal requirements to be understood "
                    "and inform the cybersecurity strategy. Policy scope "
                    "reflects organizational context — undefined scope "
                    "produces policies that can't be consistently applied."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-02", "confidence": 0.82,
                "rationale": (
                    "GV.PO-02 requires policies to be enforced. Enforcement "
                    "requires a defined scope — you cannot enforce a policy "
                    "for an undefined population."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Policy scope is 'all employees' without addressing contractors, "
                "vendors, or subsidiary organizations. A policy that applies "
                "to 'all employees' leaves contractors with privileged access, "
                "outsourced IT operations, and subsidiary staff in undefined "
                "compliance status. Each of these groups may access systems "
                "covered by the policy while being outside the scope "
                "that is enforced."
            ),
            (
                "Scope doesn't include cloud and SaaS systems. Policies "
                "written for on-premises environments define scope in terms "
                "of organizational systems — which typically means "
                "on-premises systems. Cloud-hosted data, SaaS applications, "
                "and third-party systems are outside the literal scope "
                "of policies that haven't been updated for the cloud era."
            ),
            (
                "Inconsistent scope across related policies creates gaps. "
                "A data classification policy with broader scope than "
                "the data handling policy leaves data classified but not "
                "handled under any requirement. Scope inconsistencies "
                "across the policy program create unintended compliance gaps."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define scope explicitly in every policy: scope includes "
                "who (employees, contractors, vendors, subsidiaries), "
                "what (systems, data, processes), and where "
                "(on-premises, cloud, third-party). Ambiguous scope "
                "is resolved toward broader coverage."
            ),
            (
                "Review scope consistency across related policies: when "
                "a policy is reviewed, related policies are checked for "
                "scope consistency. Gaps between related policy scopes "
                "are flagged and resolved."
            ),
            (
                "Update scopes for cloud and hybrid environments: policies "
                "with legacy on-premises scope definitions are updated "
                "to explicitly include cloud workloads, SaaS applications, "
                "and hybrid environments."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undefined or incomplete policy scope creates structured "
                "compliance gaps — entire populations (contractors, cloud "
                "workloads, subsidiaries) fall outside policy requirements "
                "by design, not by exception."
            ),
            "likelihood": "High — scope limitations that exclude contractors and cloud systems are near-universal.",
            "impact": "High — out-of-scope populations and systems are unprotected by policy governance.",
            "risk_owner_role": "CISO with policy owners.",
            "acceptance_rationale_guidance": (
                "Document: scope definitions in current policies, known "
                "exclusions, and scope update plan."
            ),
            "review_period": "Annual scope review coincident with policy review.",
            "compensating_controls_required": [
                "Contractor acceptable use agreement as scope-independent baseline.",
                "Cloud security policy or addendum for environments excluded from legacy scope.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_11", "NIST_CSF_2.0:chunk_14"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0140", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "best_practice_20260515",
        "source_section": "Policy scope — contractor, cloud, and subsidiary exclusions",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Each information security policy shall define its scope, '
            "including the organizational units, systems, and personnel "
            'to which it applies."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0141 ── New policy communication gap (nuanced) ─────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "New and revised information security policies shall be "
            "communicated to all affected personnel in a timely manner "
            "following approval."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-02", "confidence": 0.88,
                "rationale": (
                    "GV.PO-02 requires policies to be communicated and enforced. "
                    "Communication is a prerequisite for enforcement — "
                    "employees cannot comply with policies they are unaware "
                    "of or have not been notified about."
                ),
            },
        ],
        "gaps_identified": [
            (
                "New policies are published to a policy portal without "
                "active communication. Publication to an intranet page "
                "or SharePoint site is treated as communication. "
                "Employees who don't regularly check the policy portal — "
                "which is most employees — are unaware new policies exist. "
                "The policy was communicated; no one received the communication."
            ),
            (
                "'Timely manner' is undefined. Some policies require immediate "
                "communication (new prohibition on shadow AI tools, "
                "new data handling requirement for a regulatory change); "
                "others can be distributed through the normal awareness cycle. "
                "Without defined communication timelines by policy risk tier, "
                "all new policies receive the same low-urgency treatment."
            ),
            (
                "Communication doesn't include context. An email attachment "
                "containing the full policy text communicates the policy's "
                "existence — it doesn't explain what changed, why it matters "
                "to the recipient, or what specific action is required. "
                "Effective communication requires plain-language summary "
                "and role-specific action guidance."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define communication requirements by policy tier: "
                "high-impact policy changes require immediate direct "
                "communication to all affected employees; standard updates "
                "are communicated through the next training cycle with "
                "a notification; minor revisions may be published with "
                "a change summary."
            ),
            (
                "Use active communication channels: new policy notification "
                "goes through channels employees actually see — email "
                "from the CISO or their management chain, team meeting "
                "agenda items, or HR communication channels. "
                "Portal publication is supplementary."
            ),
            (
                "Include plain-language summaries: policy communication "
                "includes a one-paragraph plain-language summary of "
                "what changed, why, and what employees need to do. "
                "The full policy is linked, not embedded."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Passive policy communication through portal publication "
                "produces policies that employees are legally obligated "
                "to follow but practically unaware of — creating compliance "
                "gaps through a broken communication mechanism."
            ),
            "likelihood": "High — portal-only publication is the dominant policy communication approach.",
            "impact": "High — employees unaware of policy changes cannot comply and may inadvertently violate new requirements.",
            "risk_owner_role": "CISO with HR and Communications.",
            "acceptance_rationale_guidance": (
                "Document: communication channel approach, tier definitions, "
                "and delivery confirmation mechanism."
            ),
            "review_period": "Quarterly review of policy communication completion rates.",
            "compensating_controls_required": [
                "New policy notification acknowledged by employees before next access session for high-impact changes.",
                "Manager briefings on significant policy changes for team communication.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_12", "NIST_CSF_2.0:chunk_36"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0141", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "best_practice_20260515",
        "source_section": "Policy communication — portal publication mistaken for active communication",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"New and revised information security policies shall be '
            "communicated to all affected personnel in a timely manner "
            'following approval."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0142 ── Policy conflict detection and resolution (nuanced) ──────────────
EXAMPLES.append((
    {
        "control_text": (
            "Conflicting requirements across information security policies "
            "shall be identified and resolved to ensure consistent and "
            "enforceable compliance obligations."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-01", "confidence": 0.82,
                "rationale": (
                    "GV.PO-01 requires cybersecurity policy to be established "
                    "consistently with organizational strategy. Conflicting "
                    "policies represent a failure to maintain that consistency — "
                    "the policy program makes contradictory demands."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-02", "confidence": 0.80,
                "rationale": (
                    "GV.PO-02 requires policies to be enforced. Conflicting "
                    "policies cannot both be enforced simultaneously — "
                    "compliance with one requirement produces non-compliance "
                    "with the other."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Policy conflicts emerge over time without detection. "
                "The password policy requires passwords to expire every "
                "90 days; the authentication standard references NIST 800-63B "
                "guidance that recommends against periodic expiration. "
                "Both documents are in the policy library; neither references "
                "the other; employees and auditors receive contradictory guidance. "
                "Conflicts accumulate as policies are updated independently "
                "without cross-reference review."
            ),
            (
                "No process for detecting cross-policy conflicts. "
                "Policy reviews are conducted in isolation — each policy "
                "is reviewed against its own content, not against "
                "the broader policy library. Conflicts introduced by "
                "updating one policy without reviewing related policies "
                "are discovered by employees or auditors, not by the "
                "policy governance process."
            ),
            (
                "No authority hierarchy for resolving conflicts. "
                "When a conflict is discovered, there is no documented "
                "authority structure for determining which policy takes "
                "precedence — resulting in inconsistent resolution "
                "by individual managers."
            ),
        ],
        "remediation_suggestions": [
            (
                "Cross-reference related policies in each document: "
                "policies that overlap in scope or requirements include "
                "a 'related documents' section. Policy owners of related "
                "documents are consulted during reviews."
            ),
            (
                "Conduct an annual cross-policy conflict review: a structured "
                "review compares requirements across related policies for "
                "consistency. Identified conflicts are resolved before "
                "the next policy publication cycle."
            ),
            (
                "Define policy authority hierarchy: in cases of conflict, "
                "the most specific policy takes precedence; ties are resolved "
                "by the CISO. The hierarchy is documented."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Conflicting policies create compliance confusion, "
                "inconsistent enforcement, and audit findings where "
                "compliance with one policy constitutes non-compliance "
                "with another."
            ),
            "likelihood": "Moderate — policy conflicts are common in organizations with large policy libraries and independent update cycles.",
            "impact": "Moderate — compliance inconsistency, audit findings, and employee confusion.",
            "risk_owner_role": "CISO as policy program owner.",
            "acceptance_rationale_guidance": (
                "Document: known conflicts, resolution status, and "
                "annual conflict review process."
            ),
            "review_period": "Annual cross-policy consistency review.",
            "compensating_controls_required": [
                "Policy cross-reference table maintained for related policy families.",
                "CISO as tie-breaker authority for any conflict identified.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_11", "NIST_CSF_2.0:chunk_12"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0142", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "best_practice_20260515",
        "source_section": "Policy conflicts — independent update cycles creating contradictory requirements",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Conflicting requirements across information security policies '
            "shall be identified and resolved to ensure consistent and "
            'enforceable compliance obligations."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0143 ── Policy regulatory mapping gap (nuanced) ────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Information security policies shall be mapped to applicable "
            "regulatory requirements to ensure compliance obligations "
            "are addressed and demonstrable."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OC-03", "confidence": 0.88,
                "rationale": (
                    "GV.OC-03 requires legal and regulatory requirements "
                    "to be understood and inform risk management. "
                    "Policy-to-regulation mapping demonstrates that "
                    "organizational policy addresses specific regulatory obligations."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-01", "confidence": 0.83,
                "rationale": (
                    "GV.PO-01 requires policy to be established based on "
                    "organizational context including legal requirements. "
                    "Regulatory mapping makes that alignment explicit "
                    "and auditable."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Policy exists but its regulatory basis is undocumented. "
                "An organization subject to HIPAA, PCI DSS, and SOX "
                "maintains policies covering encryption, access control, "
                "and audit logging — but cannot demonstrate which policy "
                "addresses which regulatory requirement. When an auditor "
                "asks 'how does your organization comply with HIPAA "
                "Technical Safeguard §164.312(e)(1)?', the answer involves "
                "searching multiple policies for relevant language rather "
                "than pointing to a specific mapped control."
            ),
            (
                "Policy gaps from regulatory changes are not identified. "
                "When a new regulation takes effect or an existing regulation "
                "is amended, the impact on the policy program cannot be "
                "assessed without a mapping. Organizations learn of policy "
                "gaps during audits rather than through proactive gap analysis."
            ),
            (
                "Framework updates require manual gap assessment without "
                "mapping. When PCI DSS updates from v3.2.1 to v4.0 or "
                "NIST CSF updates from 1.1 to 2.0, understanding the "
                "policy program impact requires reviewing the entire policy "
                "library against the changed requirements."
            ),
        ],
        "remediation_suggestions": [
            (
                "Develop a policy-to-regulation crosswalk: for each applicable "
                "regulation and framework, map each requirement to the "
                "policy(ies) that address it. Unmapped requirements are "
                "compliance gaps requiring policy development or update."
            ),
            (
                "Maintain the crosswalk as a living document: "
                "regulatory updates trigger crosswalk review. New requirements "
                "without policy coverage are flagged for policy program action."
            ),
            (
                "Use the crosswalk for audit preparation: the crosswalk "
                "provides auditors with direct evidence of how organizational "
                "policy addresses each regulatory requirement — reducing "
                "audit burden and demonstrating governance maturity."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Policy without regulatory mapping creates compliance "
                "assurance gaps — the organization may believe it is compliant "
                "without being able to demonstrate compliance, and may miss "
                "regulatory requirements not explicitly addressed in any policy."
            ),
            "likelihood": "Moderate — regulatory mapping is present in mature programs, absent in developing ones.",
            "impact": "High — undemonstratable compliance and undetected regulatory gaps create enforcement risk.",
            "risk_owner_role": "CISO with Compliance and Legal.",
            "acceptance_rationale_guidance": (
                "Document: applicable regulations, crosswalk development "
                "status, and identified coverage gaps."
            ),
            "review_period": "Annual crosswalk review against regulatory landscape.",
            "compensating_controls_required": [
                "Annual compliance review with Legal to identify regulatory coverage gaps.",
                "Regulatory monitoring service to detect new requirements.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_14", "NIST_CSF_2.0:chunk_11"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0143", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "SME_interview_20260515",
        "source_section": "Policy-regulatory mapping — undocumented compliance basis and gap identification",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Information security policies shall be mapped to applicable '
            "regulatory requirements to ensure compliance obligations "
            'are addressed and demonstrable."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0144 ── Policy tiering and audience differentiation (nuanced) ───────────
EXAMPLES.append((
    {
        "control_text": (
            "Information security policies shall be structured to "
            "differentiate requirements by audience and risk level, "
            "ensuring that applicable requirements are actionable "
            "by the intended audience."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-01", "confidence": 0.83,
                "rationale": (
                    "GV.PO-01 requires policy to be established based on "
                    "stakeholder expectations. Stakeholder differentiation — "
                    "what is required of the help desk vs. the developer "
                    "vs. the executive — is a stakeholder-alignment requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.AT-02", "confidence": 0.78,
                "rationale": (
                    "PR.AT-02 requires specialized role training. Policy "
                    "tiering by audience enables role-specific enforcement "
                    "and training — a tiered policy structure is a prerequisite "
                    "for role-specific compliance communication."
                ),
            },
        ],
        "gaps_identified": [
            (
                "All employees receive the same policy regardless of role, "
                "access level, or data exposure. A single acceptable use "
                "policy covering the CEO, the help desk analyst, the developer "
                "with production credentials, and the remote intern "
                "must either be too specific for some or too generic for others. "
                "One-size-fits-all policies are typically too generic for "
                "high-risk roles and overly complex for low-risk roles."
            ),
            (
                "Elevated-risk personnel have no additional policy requirements. "
                "Privileged account holders, executives, and developers with "
                "production access have a materially different risk profile "
                "than standard employees — they should have correspondingly "
                "higher policy requirements. Without tiering, all personnel "
                "are governed to the same minimum standard regardless of risk."
            ),
        ],
        "remediation_suggestions": [
            (
                "Implement a policy tiering model: at minimum, two tiers — "
                "a standard employee baseline policy and an elevated-access "
                "addendum covering privileged account holders, developers, "
                "and executives with elevated system access. Higher tiers "
                "build on lower tiers; they don't replace them."
            ),
            (
                "Define tier criteria: which roles, access levels, or data "
                "exposure types require elevated policy compliance. "
                "Tier assignment is part of role provisioning."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Flat policy structures apply minimum standards to all roles — "
                "leaving high-risk roles under-governed while potentially "
                "over-burdening low-risk roles with irrelevant requirements."
            ),
            "likelihood": "Moderate — flat policy structures are common; tiering is a maturity improvement.",
            "impact": "High — elevated-risk roles without elevated requirements are primary breach vectors.",
            "risk_owner_role": "CISO with HR for role assignment integration.",
            "acceptance_rationale_guidance": (
                "Document: current tier structure, elevated-risk role "
                "identification, and tiering implementation plan."
            ),
            "review_period": "Annual policy tiering review.",
            "compensating_controls_required": [
                "Technical controls (PAM, enhanced logging) as backstop for roles without elevated policy tier.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_11", "NIST_CSF_2.0:chunk_37"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0144", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "SME_interview_20260515",
        "source_section": "Policy tiering — flat one-size-fits-all structure without elevated-risk differentiation",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Information security policies shall be structured to '
            "differentiate requirements by audience and risk level, "
            "ensuring that applicable requirements are actionable "
            'by the intended audience."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0145 ── Policy version control and retirement (nuanced) ─────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Information security policies shall be version-controlled "
            "to maintain a history of changes, and superseded policy "
            "versions shall be formally retired."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-02", "confidence": 0.82,
                "rationale": (
                    "GV.PO-02 requires policies to be enforced. Version "
                    "control ensures that the policy being enforced is "
                    "the current authorized version — not a superseded "
                    "version cached in an employee's email or personal drive."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Multiple versions of policies exist simultaneously in "
                "circulation. Policy version 2.0 was published to the portal; "
                "employees have version 1.3 bookmarked from a 2022 email "
                "and version 1.5 saved locally. All three claim to be "
                "current. There is no mechanism to retire distributed "
                "copies — the 'published' version and the 'in use' version "
                "are different documents."
            ),
            (
                "Policy change history is not maintained. Without a version "
                "history, the organization cannot determine when a requirement "
                "was added or removed, what change triggered a specific "
                "provision, or whether a current version is consistent "
                "with prior commitments."
            ),
            (
                "Superseded policies are not formally retired. Old policy "
                "documents remain discoverable in file systems and email "
                "archives without any indication they are no longer current — "
                "discovered by employees who follow superseded requirements."
            ),
        ],
        "remediation_suggestions": [
            (
                "Implement policy version control: all policies are maintained "
                "in a version-controlled repository. Version numbers, "
                "effective dates, and change summaries are displayed on "
                "every policy document."
            ),
            (
                "Formally retire superseded versions: when a policy is "
                "updated, the prior version is archived with a clear "
                "'superseded by version X.X as of [date]' notation. "
                "Retired versions are removed from active circulation "
                "but retained for audit purposes."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Multiple simultaneous policy versions in circulation "
                "create compliance confusion and an unverifiable compliance "
                "posture — it is unclear which version was in effect at "
                "any given time."
            ),
            "likelihood": "High — version control gaps in policy management are common.",
            "impact": "Moderate — compliance confusion and audit difficulties.",
            "risk_owner_role": "CISO with policy management platform owner.",
            "acceptance_rationale_guidance": (
                "Document: version control mechanism, retirement process, "
                "and distribution control approach."
            ),
            "review_period": "At each policy update cycle.",
            "compensating_controls_required": [
                "Single authoritative policy portal as canonical source.",
                "Policy header with version number, effective date, and superseded-version notice.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_11", "NIST_CSF_2.0:chunk_12"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0145", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "best_practice_20260515",
        "source_section": "Policy version control — multiple simultaneous versions and absent retirement process",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Information security policies shall be version-controlled '
            "to maintain a history of changes, and superseded policy "
            'versions shall be formally retired."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0146 ── Executive policy exceptions (nuanced) ──────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Policy exceptions requested by or on behalf of senior "
            "executives shall follow the same formal exception process "
            "as exceptions requested by any other employee."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RR-01", "confidence": 0.85,
                "rationale": (
                    "GV.RR-01 requires organizational leadership to be "
                    "accountable for cybersecurity risk. Executive exceptions "
                    "without formal process are an accountability gap — "
                    "leadership exempts itself from the governance it is "
                    "responsible for enforcing."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-02", "confidence": 0.83,
                "rationale": (
                    "GV.PO-02 requires policies to be enforced. Policies "
                    "that are enforced for all employees except executives "
                    "are not enforced policies — they are selective guidelines."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Executive exception requests bypass the formal process. "
                "An IT administrator who receives a verbal request from "
                "the CFO to disable MFA on their account — or not "
                "to restrict their personal device — may comply without "
                "any documentation, risk assessment, or alternative "
                "control. The request is from the CFO; the process "
                "is for other employees."
            ),
            (
                "No CISO override authority for executive exception requests "
                "that exceed risk tolerance. If the CISO is not empowered "
                "to decline or require compensating controls for executive "
                "exceptions, the exception process is advisory for executives "
                "and mandatory for everyone else."
            ),
            (
                "Executive exception precedents cascade through the "
                "organization. When employees become aware that executives "
                "are exempt from specific requirements, informal pressure "
                "to extend the same exceptions increases — undermining "
                "the policy broadly."
            ),
        ],
        "remediation_suggestions": [
            (
                "Apply the exception process universally: executive requests "
                "follow the same form, require the same documentation, "
                "and require the same CISO review. The approving authority "
                "for executive exceptions is the CISO — not the executive's "
                "management chain."
            ),
            (
                "Establish CISO authority to decline executive exceptions "
                "above risk tolerance: the CISO has explicit authority to "
                "decline exceptions — including executive exceptions — that "
                "would create risks above the organization's risk tolerance. "
                "This authority is documented in the exception process policy."
            ),
            (
                "Report executive exceptions to the board risk committee: "
                "exceptions granted to executives are reported to the board "
                "risk committee or audit committee annually, ensuring "
                "independent oversight."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Executive exceptions without formal process create the "
                "highest-risk accounts in the organization — senior executives "
                "with broad access and no security controls become primary "
                "targets for spear phishing and business email compromise."
            ),
            "likelihood": "Moderate — informal executive exceptions are confirmed across industries.",
            "impact": "Critical — executive account compromise through bypassed security controls is a primary advanced threat scenario.",
            "risk_owner_role": "CISO with board risk committee oversight.",
            "acceptance_rationale_guidance": (
                "Document: CISO authority for executive exceptions, "
                "universal process application, and board reporting."
            ),
            "review_period": "Annual board committee review of executive exception register.",
            "compensating_controls_required": [
                "Enhanced monitoring on all executive accounts regardless of exceptions granted.",
                "Security awareness briefing for executives on the risks that triggered exception requests.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_13", "NIST_CSF_2.0:chunk_12"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0146", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "SME_interview_20260515",
        "source_section": "Executive policy exceptions — informal process bypass and CISO override gap",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Policy exceptions requested by or on behalf of senior '
            "executives shall follow the same formal exception process "
            'as exceptions requested by any other employee."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0147 ── Policy program metrics and KPIs (nuanced) ──────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The information security policy program shall be measured "
            "through defined metrics that assess policy coverage, "
            "lifecycle health, and compliance posture."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OV-02", "confidence": 0.84,
                "rationale": (
                    "GV.OV-02 requires cybersecurity program results to "
                    "inform and improve strategy. Policy program metrics "
                    "provide the governance result data that enables "
                    "program-level improvement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OV-01", "confidence": 0.81,
                "rationale": (
                    "GV.OV-01 requires leadership review of the cybersecurity "
                    "risk management strategy. Policy program metrics "
                    "provide the data for that review at the policy governance level."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Policy program KPIs are undefined. Policy governance programs "
                "often lack metrics — they produce policies but don't measure "
                "whether the policy program is healthy. Critical KPIs — "
                "policy review compliance rate (% reviewed on schedule), "
                "exception aging (average age of open exceptions), policy "
                "acknowledgment completion rate, and policy coverage gap "
                "count — are not defined or reported."
            ),
            (
                "No executive-level reporting on policy program health. "
                "Policy governance is reported as 'we published X policies "
                "this year' rather than as a program health assessment. "
                "Leadership receives no indication of whether the policy "
                "program is achieving its governance objectives."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define policy program KPIs: at minimum — policy review "
                "compliance rate, average policy age, exception register "
                "currency (% with active expiry), acknowledgment completion "
                "rate, and policy-regulatory coverage gap count. "
                "Reported quarterly to CISO; annually to executive leadership."
            ),
            (
                "Include policy program health in the CISO board report: "
                "annual CISO report to board includes a one-page policy "
                "program health summary with KPI trends."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Policy programs without metrics cannot demonstrate governance "
                "value, identify deterioration, or justify investment — "
                "the program exists but its health is unknown."
            ),
            "likelihood": "High — policy program KPI definition is absent in most governance programs.",
            "impact": "Moderate — governance gap affecting program credibility and improvement.",
            "risk_owner_role": "CISO as policy program owner.",
            "acceptance_rationale_guidance": (
                "Document: KPI definitions, reporting cadence, and leadership "
                "reporting approach."
            ),
            "review_period": "Annual KPI definition review. Quarterly metric reporting.",
            "compensating_controls_required": [
                "Qualitative annual policy program assessment as minimum if quantitative KPIs not yet defined.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_12", "NIST_CSF_2.0:chunk_11"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0147", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "SME_interview_20260515",
        "source_section": "Policy program metrics — undefined KPIs and absent executive health reporting",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The information security policy program shall be measured '
            "through defined metrics that assess policy coverage, "
            'lifecycle health, and compliance posture."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0148 ── Policy committee governance (nuanced) ──────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "An information security policy committee or equivalent "
            "governance body shall be responsible for policy review, "
            "approval, and oversight of the policy lifecycle management program."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RR-01", "confidence": 0.85,
                "rationale": (
                    "GV.RR-01 requires organizational leadership to be "
                    "accountable for cybersecurity risk. A policy committee "
                    "provides the multi-stakeholder accountability structure "
                    "for policy governance — ensuring policies reflect both "
                    "security requirements and business operations."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-01", "confidence": 0.82,
                "rationale": (
                    "GV.PO-01 requires policy to be established based on "
                    "stakeholder expectations. A policy committee is the "
                    "stakeholder engagement mechanism — it ensures policies "
                    "are developed with organizational input, not just "
                    "security team imposition."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Policy governance is the CISO's sole responsibility. "
                "Policies developed solely by the security team without "
                "business unit involvement are perceived as security impositions "
                "rather than organizational requirements. Adoption resistance, "
                "informal exceptions, and poor accountability outside the "
                "security team are predictable outcomes of security-only "
                "policy governance."
            ),
            (
                "No forum for cross-functional policy conflict resolution. "
                "When a new security policy requirement conflicts with "
                "an operational need, there is no established forum to "
                "resolve the conflict through legitimate organizational "
                "decision-making. Conflicts are resolved either by the "
                "security team imposing the requirement or the business "
                "unit informally ignoring it."
            ),
            (
                "Policy approvals are CISO signatures without business "
                "leadership involvement. A policy requiring business unit "
                "compliance but approved only by the CISO has narrower "
                "organizational authority than one approved through a "
                "governance committee with business representation."
            ),
        ],
        "remediation_suggestions": [
            (
                "Establish a policy committee with business representation: "
                "members include CISO, Legal, HR, IT, and key business "
                "unit representatives. The committee meets quarterly to "
                "review new policies, major updates, and exception trend data."
            ),
            (
                "Define committee authority: the committee approves new "
                "policies and major updates. CISO retains authority for "
                "minor updates and emergency policy changes. Committee "
                "membership includes the approval authority that makes "
                "policies organizationally legitimate."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Security-only policy governance produces technically accurate "
                "policies with limited organizational buy-in — and limited "
                "accountability from the business units that must comply."
            ),
            "likelihood": "Moderate — CISO-only policy governance is common in organizations with less mature governance programs.",
            "impact": "Moderate — adoption resistance, informal exceptions, and limited cross-functional accountability.",
            "risk_owner_role": "CISO with executive sponsorship for committee establishment.",
            "acceptance_rationale_guidance": (
                "Document: committee charter, member composition, "
                "meeting cadence, and approval authority."
            ),
            "review_period": "Annual committee charter review.",
            "compensating_controls_required": [
                "Business unit policy review before publication as minimum cross-functional input.",
                "Executive sign-off on high-impact policies.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_13", "NIST_CSF_2.0:chunk_11"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0148", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "SME_interview_20260515",
        "source_section": "Policy committee — CISO-only governance without cross-functional authority",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"An information security policy committee or equivalent '
            "governance body shall be responsible for policy review, "
            "approval, and oversight of the policy lifecycle management program.\""
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0149 ── Policy readability and plain language (nuanced) ─────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Information security policies shall be written in plain "
            "language appropriate to the intended audience, avoiding "
            "unnecessary technical jargon in employee-facing requirements."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-02", "confidence": 0.82,
                "rationale": (
                    "GV.PO-02 requires policies to be communicated. "
                    "A policy that cannot be understood by its audience "
                    "is not effectively communicated regardless of "
                    "publication method. Plain language is a communication "
                    "requirement, not a stylistic preference."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Employee-facing policy requirements are written in technical "
                "and legal language that employees outside the security team "
                "cannot practically apply. A policy that requires employees "
                "to 'maintain data confidentiality using encryption algorithms "
                "meeting FIPS 140-2 Level 1 compliance for data in transit "
                "and at rest' does not tell most employees what to do. "
                "A policy that says 'use the company-approved file sharing "
                "tool when sharing files outside the organization' does."
            ),
            (
                "Policies are written by technical authors for technical "
                "audiences and distributed to general employees without "
                "translation. The same policy serves as the governance "
                "document for auditors and the operational guide for "
                "employees — conflating two different purposes with two "
                "different audience needs."
            ),
        ],
        "remediation_suggestions": [
            (
                "Develop a plain-language policy writing standard: employee-facing "
                "policy requirements use short, active sentences — "
                "'You must do X' rather than 'Personnel shall ensure that "
                "X is performed in accordance with applicable requirements.' "
                "Technical details belong in standards, not employee policies."
            ),
            (
                "Separate governance documents from employee guidance: "
                "the full policy serves as the authoritative governance document; "
                "employee-facing summaries or quick reference guides translate "
                "requirements into plain language for non-technical audiences."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Incomprehensible policies produce employees who cannot "
                "comply because they don't understand what compliance requires — "
                "technically published but functionally unenforceable."
            ),
            "likelihood": "High — technical policy language for general audiences is common.",
            "impact": "Moderate — compliance gaps from incomprehensible requirements.",
            "risk_owner_role": "CISO with policy authors.",
            "acceptance_rationale_guidance": (
                "Document: plain language standard adoption, readability "
                "testing approach, and employee guide development."
            ),
            "review_period": "Annual policy readability review.",
            "compensating_controls_required": [
                "Employee policy FAQ or quick reference guides for complex technical policies.",
                "Manager briefings on key policy requirements for their teams.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_11", "NIST_CSF_2.0:chunk_36"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0149", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "SME_interview_20260515",
        "source_section": "Policy readability — technical language in employee-facing requirements",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Information security policies shall be written in plain '
            "language appropriate to the intended audience, avoiding "
            'unnecessary technical jargon in employee-facing requirements."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0150 ── Framework coverage mapping (nuanced) ───────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization's information security policy program "
            "shall be mapped to at least one recognized security "
            "framework to identify coverage gaps and support compliance "
            "reporting."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OC-03", "confidence": 0.86,
                "rationale": (
                    "GV.OC-03 requires legal and regulatory requirements "
                    "to inform risk management. Framework mapping provides "
                    "the structured basis for demonstrating that organizational "
                    "policies address recognized security requirements."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-01", "confidence": 0.83,
                "rationale": (
                    "GV.PO-01 requires policy to be established based on "
                    "organizational mission and risk management strategy. "
                    "Framework mapping ensures the policy program covers "
                    "the recognized security domains required by the "
                    "organization's risk profile."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Policy coverage is developed organically rather than "
                "framework-driven. Policies are written when gaps are "
                "noticed, not systematically against a framework. "
                "The resulting policy library covers some NIST CSF categories "
                "well, misses others entirely, and has no structural visibility "
                "into what remains uncovered. Coverage assessment requires "
                "a manual comparison between the policy library and the "
                "framework — which no one has performed."
            ),
            (
                "Coverage gaps are identified during audits rather than "
                "through proactive gap analysis. The first time an auditor "
                "asks 'what policy addresses NIST CSF RC.RP-04?' is not "
                "the right time to discover the answer is 'nothing.'"
            ),
        ],
        "remediation_suggestions": [
            (
                "Map existing policies to a primary framework: select NIST CSF 2.0, "
                "CIS 18, or an applicable regulatory framework as the primary "
                "reference. Map each policy to the framework categories it "
                "addresses. Unmapped categories are coverage gaps."
            ),
            (
                "Use the coverage map to drive policy development: "
                "the policy development roadmap prioritizes coverage gaps "
                "identified by the framework mapping. New policies are written "
                "against specific framework categories, not in reaction "
                "to noticed gaps."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Policy programs without framework coverage mapping have "
                "unknown coverage — they may have large systematic gaps "
                "that only become visible during audits."
            ),
            "likelihood": "Moderate — framework coverage mapping is a maturity improvement common in developing policy programs.",
            "impact": "High — unknown coverage gaps create audit findings and unaddressed security domains.",
            "risk_owner_role": "CISO with policy program governance lead.",
            "acceptance_rationale_guidance": (
                "Document: selected framework, current coverage mapping "
                "status, and gap remediation roadmap."
            ),
            "review_period": "Annual coverage map update coincident with policy review cycle.",
            "compensating_controls_required": [
                "Annual compliance assessment against selected framework.",
                "Coverage gap register with remediation priorities.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_11", "NIST_CSF_2.0:chunk_14"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0150", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "SME_interview_20260515",
        "source_section": "Framework coverage — organically developed policies with unknown framework gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization\'s information security policy program '
            "shall be mapped to at least one recognized security "
            "framework to identify coverage gaps and support compliance "
            'reporting."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0151 ── Policy plain language gold standard (nuanced) ──────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Policies shall state what is required using clear, "
            "direct language — one requirement per statement, "
            "no sub-bullets, no explanatory clauses embedded "
            "in control language."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-02", "confidence": 0.81,
                "rationale": (
                    "GV.PO-02 requires policies to be communicated and "
                    "enforced. Structural clarity in policy writing is a "
                    "direct communication enabler — ambiguous policy structure "
                    "produces compliance ambiguity."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Policy requirements embed explanatory context in control "
                "language, creating compound and ambiguous obligations. "
                "Example: 'The organization shall, in accordance with "
                "the principle of least privilege and considering the "
                "potential impact of unauthorized access, ensure that "
                "user accounts are provisioned with the minimum access "
                "required to perform job functions, unless a business "
                "justification exists, in which case additional access "
                "may be granted following documented approval.' "
                "This is one policy requirement. It contains a principle, "
                "a scope condition, an exception clause, and a procedural "
                "requirement — mixed into a single run-on sentence."
            ),
            (
                "Sub-bullets embed procedural guidance in policy requirements. "
                "Policy 'shall' statements followed by bullet-point "
                "sub-requirements conflate policy and procedure — the "
                "bullets belong in a procedure, not in a policy."
            ),
        ],
        "remediation_suggestions": [
            (
                "Apply a gold standard policy statement format: "
                "one requirement per statement. Active voice. No sub-bullets "
                "in policy requirements — bullets belong in procedures. "
                "No explanatory context in control language — context belongs "
                "in the policy rationale section. Maximum two clauses per statement."
            ),
            (
                "Review existing policies against the format standard: "
                "a policy modernization effort identifies compound requirements "
                "and separates them into single-requirement statements. "
                "Explanatory content moves to policy purpose or rationale sections."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Compound and ambiguous policy statements produce inconsistent "
                "compliance interpretations — each reader applies their own "
                "parsing of what is and isn't required."
            ),
            "likelihood": "High — compound policy requirements are near-universal in legacy policy documents.",
            "impact": "Moderate — compliance inconsistency and enforcement ambiguity.",
            "risk_owner_role": "CISO with policy authors.",
            "acceptance_rationale_guidance": (
                "Document: writing standard adoption, modernization plan, "
                "and format review process."
            ),
            "review_period": "Annual policy format compliance review.",
            "compensating_controls_required": [
                "Policy author training on the format standard.",
                "Peer review for new policies against format standard before publication.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_11", "NIST_CSF_2.0:chunk_12"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0151", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "SME_interview_20260515",
        "source_section": "Policy writing quality — compound requirements and embedded procedures",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Policies shall state what is required using clear, '
            "direct language — one requirement per statement, "
            "no sub-bullets, no explanatory clauses embedded "
            'in control language."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0152 ── Third-party policy applicability (nuanced) ─────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Applicable information security policy requirements shall "
            "be communicated to third-party vendors and contractors "
            "as a condition of their engagement with the organization."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-05", "confidence": 0.86,
                "rationale": (
                    "GV.SC-05 requires cybersecurity requirements in supplier "
                    "agreements. Communicating applicable policy requirements "
                    "to third parties is the policy governance component "
                    "of supplier agreement management."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-02", "confidence": 0.80,
                "rationale": (
                    "GV.PO-02 requires policies to be enforced. Third-party "
                    "personnel with organizational access are within the "
                    "policy enforcement scope — they cannot comply with "
                    "requirements they haven't received."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Third-party vendors and contractors access organizational "
                "systems without knowing which policies apply to them. "
                "Employee onboarding includes policy review; contractor "
                "onboarding focuses on access provisioning. Contractors "
                "who handle organizational data, access production systems, "
                "or work with sensitive information have no formal basis "
                "for knowing what security behavior is expected of them."
            ),
            (
                "Policy applicability to third parties is not defined. "
                "Most policies define scope as 'all employees' — leaving "
                "contractors, consultants, and managed service providers "
                "in undefined compliance status even when they have "
                "equivalent or broader access than employees."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define policy applicability for third parties: each policy "
                "explicitly states whether it applies to contractors, vendors, "
                "and managed service providers. Scope that includes "
                "organizational access should include all parties with that access."
            ),
            (
                "Communicate applicable policies at contractor onboarding: "
                "a contractor security acknowledgment package includes "
                "the policies applicable to contractors, the contractor's "
                "obligations, and a signed acknowledgment."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Third parties with organizational access who have not "
                "received applicable policy requirements cannot be held "
                "accountable for policy compliance — creating governance "
                "gaps precisely where third-party access risk is highest."
            ),
            "likelihood": "High — contractor policy communication gaps are near-universal.",
            "impact": "High — unaware third parties are primary policy violation sources.",
            "risk_owner_role": "CISO with Procurement.",
            "acceptance_rationale_guidance": (
                "Document: policy applicability definitions, contractor "
                "communication package, and acknowledgment tracking."
            ),
            "review_period": "Annual contractor policy communication review.",
            "compensating_controls_required": [
                "Contractor acceptable use agreement as minimum policy communication.",
                "Technical access controls not dependent on policy awareness.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_15", "NIST_CSF_2.0:chunk_12"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0152", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "best_practice_20260515",
        "source_section": "Third-party policy applicability — contractors without policy communication",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Applicable information security policy requirements shall '
            "be communicated to third-party vendors and contractors "
            'as a condition of their engagement with the organization."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0153 ── AI policy gap (nuanced) ────────────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization's information security policy program "
            "shall include policies governing the acceptable use, "
            "deployment, and governance of artificial intelligence "
            "systems."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "GOVERN",
                "category": "GOVERN 1.1", "confidence": 0.73,
                "rationale": (
                    "GOVERN 1.1 requires policies for AI risk management "
                    "to be established and communicated. AI policy coverage "
                    "in the security policy program is the primary mechanism "
                    "for meeting this requirement at the organizational level."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-01", "confidence": 0.83,
                "rationale": (
                    "GV.PO-01 requires policy to be established based on "
                    "organizational mission and risk. AI adoption creates "
                    "new risk categories requiring policy coverage — "
                    "the absence of AI policy is a policy program gap "
                    "as AI deployment scales."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No AI-specific policy exists. Organizations actively deploying "
                "AI tools — procuring AI-powered products, allowing employees "
                "to use external AI services, and building AI-powered features — "
                "have no governance document defining what is permitted, "
                "what is prohibited, and what requires approval. "
                "AI governance defaults to whatever each team decides, "
                "which is wild west by any other name."
            ),
            (
                "Existing policies don't address AI-specific risks. "
                "Data classification policy covers data handling but doesn't "
                "address the unique risk of data submitted to AI systems — "
                "where it goes, how it's retained, whether it trains models. "
                "Acceptable use policy covers software use but doesn't "
                "address AI tool categories, approved vs. prohibited services, "
                "or the data handling requirements specific to AI interactions."
            ),
            (
                "Policy program framework coverage maps don't include "
                "AI governance. NIST AI RMF, NIST SP 800-218A, and emerging "
                "AI regulations are not yet mapped to organizational policy "
                "coverage — the policy program doesn't know what it's missing."
            ),
        ],
        "remediation_suggestions": [
            (
                "Develop an AI acceptable use policy: approved tools, "
                "prohibited services, data handling requirements by "
                "classification tier, employee obligations, and reporting "
                "requirements for AI-related incidents. Built on the "
                "NIST AI RMF GOVERN function as the policy framework."
            ),
            (
                "Update existing policies for AI-specific risks: data "
                "classification policy includes a section on AI data "
                "handling; acceptable use policy includes AI tool categories; "
                "incident response policy includes AI-specific incident types."
            ),
            (
                "Add AI governance frameworks to policy coverage mapping: "
                "NIST AI RMF categories are added to the policy program "
                "coverage map. Gaps between AI RMF requirements and current "
                "policy coverage are identified and drive AI policy development."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "The absence of AI policy creates organizational AI governance "
                "entirely dependent on individual judgment — in the fastest-moving "
                "technology adoption cycle most organizations have seen."
            ),
            "likelihood": "High — AI policy coverage gap is near-universal in current policy programs.",
            "impact": "High — ungoverned AI adoption creates data exposure, regulatory, and operational risks at organizational scale.",
            "risk_owner_role": "CISO with Legal and AI governance leadership.",
            "acceptance_rationale_guidance": (
                "Document: interim guidance status, AI policy development "
                "roadmap, and framework coverage map update."
            ),
            "review_period": "Quarterly during initial AI policy development. Annual once established.",
            "compensating_controls_required": [
                "Interim AI usage guidance memo while formal policy is developed.",
                "DLP controls as technical backstop to absent AI policy governance.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_12", "NIST_CSF_2.0:chunk_11"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0153", "source_type": "core",
        "category": "policies_standards",
        "source_doc": "SME_interview_20260515",
        "source_section": "AI policy gap — no AI governance in policy program, no NIST AI RMF coverage mapping",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization\'s information security policy program '
            "shall include policies governing the acceptable use, "
            "deployment, and governance of artificial intelligence "
            'systems."'
        ),
        "assistant_content": "populated by writer",
    },
))


# ── BATCH RUNNER ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\nControlSense — Writing batch_core_011_policies_standards")
    print(f"{'─' * 56}")
    success = 0
    for analysis_dict, metadata_dict in EXAMPLES:
        if validate_and_write(analysis_dict, metadata_dict):
            success += 1
    print(f"{'─' * 56}")
    print(f"Written: {success} / {len(EXAMPLES)}")
    print(f"\nRun python3 training/writer.py to verify total count.")
