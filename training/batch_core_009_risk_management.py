"""
ControlSense — Core Training Batch 009
Category: Risk Management
Examples: cs-0102 through cs-0121
Run: python3 training/batch_core_009_risk_management.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from training.writer import validate_and_write

EXAMPLES = []

# ── cs-0102 ── Risk matrix vs. risk framework conflation (tricky) ─────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall maintain a risk management framework "
            "to identify, assess, and manage cybersecurity risks."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-04", "confidence": 0.88,
                "rationale": (
                    "GV.RM-04 requires strategic direction for managing "
                    "cybersecurity risks to be established. A risk management "
                    "framework is the strategic infrastructure that this "
                    "control requires to exist."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-06", "confidence": 0.86,
                "rationale": (
                    "GV.RM-06 requires a standardized method for calculating, "
                    "documenting, categorizing, and prioritizing cybersecurity "
                    "risks. This is the methodology element of a risk management "
                    "framework — distinguishing it from a tool (the risk matrix)."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 18.1", "confidence": 0.83,
                "rationale": (
                    "CIS 18.1 requires establishing and maintaining a penetration "
                    "testing program, but more broadly CIS 18 addresses "
                    "penetration testing as part of organizational risk management — "
                    "indicating that risk management encompasses more than a "
                    "scoring matrix."
                ),
            },
        ],
        "gaps_identified": [
            (
                "A 5x5 risk matrix is presented as the risk management "
                "framework. The most common conflation: an organization "
                "produces a likelihood-impact matrix with color-coded cells "
                "and calls it their 'risk framework.' A risk matrix is "
                "one tool for visualizing risk — it is not a framework. "
                "A framework defines the methodology: how risks are identified, "
                "how likelihood and impact are measured, how the organization's "
                "risk appetite applies to scoring results, how risks are "
                "treated, and how the program is governed. Without these "
                "elements, risk scores are arbitrary and incomparable."
            ),
            (
                "No enterprise risk framework defined — risk analysts pull "
                "from NIST 800-30, FAIR, or SCF inconsistently. When different "
                "analysts apply different frameworks, risk scores cannot be "
                "compared, aggregated, or used to make consistent organizational "
                "risk decisions. A NIST 800-30 likelihood score of 'moderate' "
                "may represent a completely different probability than a "
                "FAIR-derived frequency estimate — but both land in the "
                "same matrix cell."
            ),
            (
                "Risk assessments are not grounded in policies, standards, "
                "or control frameworks. Risk assessors without training "
                "in the organization's policy and control baseline cannot "
                "accurately assess control effectiveness — a required input "
                "to residual risk scoring. Inherent risk is scored without "
                "considering existing controls; residual risk is estimated "
                "without validating that controls actually work."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define a single enterprise risk methodology: select one "
                "framework (NIST 800-30, FAIR, or organizational hybrid) "
                "and require all risk assessments to use it. Document the "
                "methodology in policy. Risk scores are only comparable "
                "when they use the same methodology."
            ),
            (
                "Distinguish the framework from its tools: document the "
                "risk management framework as a process (identification, "
                "assessment, treatment, monitoring, reporting) with the "
                "risk matrix as one output tool — not as the framework itself."
            ),
            (
                "Require risk assessors to be grounded in the control "
                "baseline: risk assessments must include a control effectiveness "
                "evaluation tied to organizational policies and standards. "
                "Risk assessors complete training on the organizational "
                "control framework before conducting assessments."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "An organization with a risk matrix but no risk management "
                "framework produces risk scores that feel rigorous but "
                "cannot support consistent organizational risk decisions — "
                "the numbers are not meaningful."
            ),
            "likelihood": "High — risk matrix conflated with risk framework is the dominant organizational pattern.",
            "impact": "High — risk decisions based on inconsistent methodology produce incorrect resource allocation and false assurance.",
            "risk_owner_role": "CISO and Chief Risk Officer as co-owners.",
            "acceptance_rationale_guidance": (
                "Document: chosen enterprise methodology, assessor training "
                "requirements, and a timeline to standardize existing assessments."
            ),
            "review_period": "Annual methodology review. Triggered by significant regulatory or organizational changes.",
            "compensating_controls_required": [
                "Mandatory risk assessor training before conducting assessments.",
                "Peer review requirement for risk assessments on critical systems.",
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
                "control_id": "RA-3",
                "control_name": "Risk Assessment",
                "context_note": (
                    "Here is another way to look at this: RA-3 requires "
                    "conducting risk assessments using a defined methodology — "
                    "providing the methodology specification requirement that "
                    "distinguishes a risk framework from a risk matrix."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=RA-3"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_16", "NIST_CSF_2.0:chunk_17"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0102", "source_type": "core",
        "category": "risk_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "Risk matrix vs. framework conflation — methodology inconsistency",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall maintain a risk management framework '
            'to identify, assess, and manage cybersecurity risks."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0103 ── Risk acceptance without approval (nuanced) ─────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Cybersecurity risks that the organization chooses to accept "
            "rather than mitigate shall be formally documented and approved "
            "by appropriate organizational authority."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-07", "confidence": 0.86,
                "rationale": (
                    "GV.RM-07 requires strategic opportunities and positive "
                    "risks to be characterized in organizational risk discussions. "
                    "Formal risk acceptance is the governance mechanism ensuring "
                    "risk decisions are made with appropriate authority and documentation."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.RA-06", "confidence": 0.84,
                "rationale": (
                    "ID.RA-06 requires risk responses to be chosen, prioritized, "
                    "planned, tracked, and communicated. Acceptance is a risk "
                    "response that must be tracked and communicated with the "
                    "same rigor as mitigation."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Risk acceptance occurs without approval. This is the worst "
                "case in risk management practice: someone — an analyst, "
                "a project manager, a system owner — decides that a risk "
                "will be accepted without involving anyone with organizational "
                "authority to make that decision. The risk exists in production; "
                "no one with accountability knows it was accepted rather "
                "than mitigated. When the risk materializes, the "
                "'acceptance' decision cannot be reconstructed."
            ),
            (
                "Acceptance is confused with the absence of a mitigation plan. "
                "Risks without remediation actions are often treated as "
                "'accepted by default' — but default acceptance is not "
                "acceptance. A risk without a mitigation plan and without "
                "a formal acceptance document is an unmanaged risk."
            ),
            (
                "Risk acceptance authority is not defined. The organization "
                "has no documented hierarchy of who may accept which risk "
                "levels. Individual analysts accept risks that should require "
                "CISO or executive acceptance — not because they are "
                "circumventing the process, but because the process doesn't "
                "exist."
            ),
            (
                "Accepted risks are never revisited. Risk acceptance should "
                "be conditional on the risk environment remaining stable "
                "and compensating controls remaining effective. Without "
                "a defined review period, risks accepted years ago remain "
                "accepted regardless of how the environment has changed."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define risk acceptance authority by level: low risks accepted "
                "by system owner; medium risks by CISO; high and critical risks "
                "by CISO and executive sponsor; risks above risk appetite "
                "require board notification. No acceptance without "
                "authority-appropriate documentation."
            ),
            (
                "Require formal acceptance documentation: risk description, "
                "current likelihood and impact, why mitigation was not chosen, "
                "compensating controls, accepting authority signature, "
                "and review date. Verbal acceptance is not acceptance."
            ),
            (
                "Distinguish acceptance from absence of action: all identified "
                "risks must have an explicitly chosen response — mitigate, "
                "transfer, avoid, or accept. A risk with no response "
                "is an open finding, not an accepted risk."
            ),
            (
                "Define review periods by risk level: medium risks reviewed "
                "annually; high risks reviewed semi-annually; critical risks "
                "reviewed quarterly. Environment changes trigger immediate review."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unauthorized risk acceptance produces production risks "
                "with no accountable decision-maker — when the risk "
                "materializes, there is no documented decision to review, "
                "no responsible party, and no audit trail."
            ),
            "likelihood": "High — informal risk acceptance without authority is extremely common.",
            "impact": "Critical — unaccountable risk acceptance is an audit finding and governance failure.",
            "risk_owner_role": "CISO as required acceptance authority for medium, high, and critical risks.",
            "acceptance_rationale_guidance": (
                "Document: acceptance authority matrix, risk acceptance register, "
                "and review schedule."
            ),
            "review_period": "Quarterly review of risk acceptance register by CISO.",
            "compensating_controls_required": [
                "Risk acceptance register reviewed by CISO quarterly.",
                "Automated alert for risk acceptances without required authority signature.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_17", "NIST_CSF_2.0:chunk_26"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0103", "source_type": "core",
        "category": "risk_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "Risk acceptance without approval — worst case in risk management practice",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Cybersecurity risks that the organization chooses to accept '
            "rather than mitigate shall be formally documented and approved "
            'by appropriate organizational authority."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0104 ── Risk assessor skills gap (nuanced) ─────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Personnel conducting cybersecurity risk assessments shall "
            "possess the skills, training, and knowledge required to "
            "produce accurate and consistent risk assessments."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RR-01", "confidence": 0.82,
                "rationale": (
                    "GV.RR-01 requires organizational roles to be aligned "
                    "with cybersecurity responsibilities. Risk assessors who "
                    "lack the skills to execute their role are a role-competency "
                    "gap requiring governance attention."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-06", "confidence": 0.83,
                "rationale": (
                    "GV.RM-06 requires a standardized risk calculation method. "
                    "Assessor skills directly determine whether the standardized "
                    "method is applied consistently — unskilled assessors "
                    "produce inconsistent results regardless of methodology quality."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 14.9", "confidence": 0.78,
                "rationale": (
                    "CIS 14.9 requires role-specific security awareness and "
                    "skills training. Risk assessors are a specialized role "
                    "requiring skills training beyond general awareness."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Risk assessors do not know the organization's policy and "
                "standards baseline well enough to evaluate control effectiveness. "
                "Accurate residual risk scoring requires understanding what "
                "controls should be in place, what they require, and whether "
                "they are actually working. Assessors assigned to this role "
                "without training in organizational policies, the applicable "
                "regulatory framework, and the control framework "
                "produce risk scores that reflect neither inherent nor "
                "residual risk accurately."
            ),
            (
                "No defined competency requirements for risk assessors. "
                "Organizations assign risk assessment responsibilities to "
                "analysts without defining the knowledge, skills, and "
                "experience required to perform assessments accurately. "
                "Assessment quality is entirely dependent on the individual "
                "analyst's background."
            ),
            (
                "Risk assessments are not reviewed for quality or consistency. "
                "Without peer review, assessments produced by less-skilled "
                "assessors are accepted and acted upon — producing risk "
                "management decisions based on inaccurate inputs."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define risk assessor competency requirements: knowledge of "
                "organizational policies and standards, familiarity with the "
                "adopted risk methodology (NIST 800-30, FAIR, or other), "
                "understanding of the control framework (NIST CSF, CIS 18), "
                "and completion of required training before conducting assessments."
            ),
            (
                "Provide risk assessor training: training on the organizational "
                "risk methodology, the policy and standards baseline, and "
                "the control framework is required before conducting assessments. "
                "Ongoing training as methodology or controls evolve."
            ),
            (
                "Require peer review for risk assessments: assessments of "
                "high or critical risks require review by a senior assessor "
                "or risk management program lead before finalization."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unskilled risk assessors produce inaccurate risk scores — "
                "which propagate through the risk management program, producing "
                "incorrect priorities, misallocated remediation resources, "
                "and risk acceptance decisions based on wrong information."
            ),
            "likelihood": "High — assessor competency gaps without defined requirements are common.",
            "impact": "High — inaccurate risk inputs produce incorrect organizational risk management decisions.",
            "risk_owner_role": "CISO with HR for competency standards.",
            "acceptance_rationale_guidance": (
                "Document: competency requirements, training completion "
                "status, and peer review process."
            ),
            "review_period": "Annual training refresh and competency review for all risk assessors.",
            "compensating_controls_required": [
                "Mandatory peer review for all high and critical risk assessments.",
                "Risk assessment quality sampling and calibration exercise annually.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_13", "CIS_18:chunk_107"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0104", "source_type": "core",
        "category": "risk_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "Risk assessor skills gap — policy/standards knowledge and methodology training",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Personnel conducting cybersecurity risk assessments shall '
            "possess the skills, training, and knowledge required to "
            'produce accurate and consistent risk assessments."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0105 ── Risk appetite and tolerance undefined (nuanced) ────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall define and communicate its cybersecurity "
            "risk appetite to guide risk management decisions and "
            "prioritization."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-02", "confidence": 0.89,
                "rationale": (
                    "GV.RM-02 directly requires risk appetite and risk tolerance "
                    "statements to be established, communicated, and maintained — "
                    "exact alignment with this control's requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-01", "confidence": 0.83,
                "rationale": (
                    "GV.RM-01 requires risk management objectives to be "
                    "established and agreed to by stakeholders. Risk appetite "
                    "is the organizational articulation of those objectives "
                    "in terms of acceptable risk."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Risk appetite is undefined — risk management decisions are "
                "made without an explicit organizational reference. Risk "
                "acceptance decisions, remediation prioritization, and "
                "budget allocation all implicitly reflect a risk appetite, "
                "but without an explicit statement, each decision-maker "
                "applies their own interpretation. The CISO's risk appetite, "
                "the system owner's, and the executive sponsor's may differ "
                "significantly."
            ),
            (
                "Risk appetite and risk tolerance are conflated or undefined "
                "separately. Risk appetite is the amount of risk an organization "
                "is willing to pursue; risk tolerance is the acceptable "
                "variation around that appetite. Organizations without "
                "separate definitions cannot communicate either clearly."
            ),
            (
                "Risk appetite is not cascaded to operational decisions. "
                "Even when a risk appetite statement exists at the board level, "
                "it is not translated into operational thresholds — "
                "quantitative levels at which risks require escalation, "
                "remediation, or acceptance by higher authority."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define risk appetite at the organizational level: a board "
                "or executive-approved statement defining the organization's "
                "overall willingness to accept cybersecurity risk — "
                "qualitative (low, moderate, high tolerance for each "
                "risk category) and quantitative where possible."
            ),
            (
                "Define risk tolerance thresholds by risk level: translate "
                "the appetite statement into operational thresholds — "
                "residual risk scores at or above threshold X require "
                "CISO approval; above Y require executive approval; "
                "above Z require board notification."
            ),
            (
                "Communicate appetite to all risk management stakeholders: "
                "risk owners, system owners, and risk assessors receive "
                "the appetite statement and understand its implications "
                "for their roles."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undefined risk appetite means risk decisions are made "
                "inconsistently across the organization — each decision-maker "
                "applies their own implicit threshold."
            ),
            "likelihood": "High — risk appetite definition at operational level is absent in most organizations.",
            "impact": "High — inconsistent risk decisions produce misaligned resource allocation and governance gaps.",
            "risk_owner_role": "CISO and Chief Risk Officer, with board approval.",
            "acceptance_rationale_guidance": (
                "Document: current risk appetite statement status, "
                "threshold definitions, and communication plan."
            ),
            "review_period": "Annual risk appetite review. Triggered by major organizational or regulatory changes.",
            "compensating_controls_required": [
                "Interim risk escalation thresholds communicated while formal appetite is developed.",
                "CISO review required for all risk acceptance decisions pending formal appetite definition.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_16", "NIST_CSF_2.0:chunk_15"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0105", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Risk appetite — undefined or not operationalized",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall define and communicate its cybersecurity '
            "risk appetite to guide risk management decisions and "
            'prioritization."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0106 ── Risk register maintenance (nuanced) ────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall maintain a cybersecurity risk register "
            "that is updated to reflect current risk assessments, "
            "treatment decisions, and residual risks."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.RA-06", "confidence": 0.87,
                "rationale": (
                    "ID.RA-06 requires risk responses to be chosen, prioritized, "
                    "planned, tracked, and communicated. A maintained risk "
                    "register is the mechanism for tracking and communicating "
                    "risk responses."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-03", "confidence": 0.83,
                "rationale": (
                    "GV.RM-03 requires cybersecurity risk management to be "
                    "integrated into enterprise risk management. The risk "
                    "register is the artifact connecting cybersecurity risk "
                    "to enterprise risk governance."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Risk register is not maintained between formal assessment "
                "cycles. Risks identified in an annual assessment are entered "
                "at the time of assessment and not updated until the next "
                "annual cycle — regardless of how the risk environment changes. "
                "A risk register reflecting the prior year's environment "
                "does not support current risk decisions."
            ),
            (
                "Treatment decisions are not tracked in the register. "
                "Risk register entries lack current treatment status — "
                "whether the risk was mitigated, accepted, or remains open "
                "is not visible without consulting separate project tracking "
                "or acceptance documentation."
            ),
            (
                "New risks identified between assessment cycles are not added. "
                "A new technology deployment, a significant threat actor "
                "development, or a regulatory change may introduce new risks "
                "that won't appear in the register until the next annual "
                "assessment cycle."
            ),
        ],
        "remediation_suggestions": [
            (
                "Establish a quarterly risk register review cadence: between "
                "formal annual assessments, the CISO reviews the register "
                "quarterly to update treatment status, add new risks, "
                "and remove risks that no longer apply."
            ),
            (
                "Link risk register entries to treatment actions: each register "
                "entry links to the remediation project, risk acceptance "
                "document, or compensating control implementing the treatment. "
                "Treatment status is visible in the register."
            ),
            (
                "Define triggers for out-of-cycle risk register updates: "
                "significant new system deployments, major threat intelligence "
                "developments, regulatory changes, and security incidents "
                "trigger a targeted risk register review within 30 days."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "A stale risk register produces risk management decisions "
                "based on outdated information — risks believed mitigated "
                "may have re-emerged; new risks may not appear until the "
                "next annual cycle."
            ),
            "likelihood": "High — risk register staleness between assessment cycles is universal.",
            "impact": "Moderate to High — compounding risk from delayed identification and treatment of new risks.",
            "risk_owner_role": "CISO as risk register owner.",
            "acceptance_rationale_guidance": (
                "Document: last risk register update date, update cadence, "
                "and out-of-cycle update triggers."
            ),
            "review_period": "Quarterly risk register review. Triggered by defined events.",
            "compensating_controls_required": [
                "Post-incident review includes risk register update assessment.",
                "Risk register currency report to executive leadership quarterly.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_27", "NIST_CSF_2.0:chunk_16"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0106", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Risk register — stale entries and absent treatment tracking",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall maintain a cybersecurity risk register '
            "that is updated to reflect current risk assessments, "
            'treatment decisions, and residual risks."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0107 ── Inherent vs. residual risk (nuanced) ───────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Risk assessments shall distinguish between inherent risk "
            "and residual risk, accounting for the effectiveness of "
            "existing controls."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.RA-04", "confidence": 0.86,
                "rationale": (
                    "ID.RA-04 requires potential impacts and likelihoods "
                    "to be identified and recorded. Inherent risk reflects "
                    "likelihood and impact before controls; residual risk "
                    "reflects them after — both are required for accurate "
                    "risk assessment."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.RA-05", "confidence": 0.83,
                "rationale": (
                    "ID.RA-05 requires threats, vulnerabilities, likelihoods, "
                    "and impacts to inform inherent risk and risk response "
                    "priorities. The inherent/residual distinction is a "
                    "required analytical step in this risk assessment process."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Inherent and residual risk are not distinguished — all risk "
                "scores reflect a single undifferentiated estimate. Without "
                "the distinction, the risk assessment cannot tell the "
                "difference between a risk that is high because controls "
                "are absent (a remediation priority) and a risk that is "
                "high despite strong controls (a residual condition requiring "
                "monitoring). Both appear as 'high' with no guidance on "
                "the appropriate response."
            ),
            (
                "Control effectiveness is assumed, not validated. Residual "
                "risk estimates depend on controls being effective — "
                "but assessors assume controls work as designed without "
                "testing. A firewall assumed to block a threat vector "
                "that is actually misconfigured produces an optimistic "
                "residual risk estimate."
            ),
            (
                "Controls are counted but not quality-weighted. An "
                "assessment that counts the number of existing controls "
                "but doesn't evaluate their quality, coverage, or "
                "operational effectiveness treats an outdated policy "
                "as equivalent to a functioning technical control."
            ),
        ],
        "remediation_suggestions": [
            (
                "Require explicit inherent and residual risk scores in "
                "risk assessments: document the rationale for control "
                "effectiveness credit claimed in the residual score. "
                "Risk assessments without this distinction are incomplete."
            ),
            (
                "Validate control effectiveness before applying residual "
                "credit: controls claimed as effective in residual risk "
                "scoring must have evidence of effectiveness — test results, "
                "audit findings, or monitoring data. Assumed controls "
                "receive reduced or no credit."
            ),
            (
                "Weight controls by quality: distinguish between policy "
                "controls (documents the expectation), procedural controls "
                "(defines how), and technical controls (enforces automatically). "
                "Technical controls that are tested and working receive full "
                "residual credit; policy-only controls receive minimal credit."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undifferentiated risk scores cannot guide accurate risk "
                "management decisions — the organization cannot determine "
                "whether a high score requires remediation (high inherent, "
                "weak controls) or monitoring (high inherent, strong controls)."
            ),
            "likelihood": "High — inherent/residual distinction is absent in most qualitative risk assessment programs.",
            "impact": "High — incorrect risk management decisions from undifferentiated scores.",
            "risk_owner_role": "CISO as risk assessment methodology owner.",
            "acceptance_rationale_guidance": (
                "Document: methodology requirement for inherent/residual "
                "distinction, control effectiveness validation approach."
            ),
            "review_period": "Annual methodology review.",
            "compensating_controls_required": [
                "Control effectiveness validation as part of annual risk assessment.",
                "Risk assessment peer review including inherent/residual consistency check.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_26", "NIST_CSF_2.0:chunk_27"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0107", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Inherent vs. residual risk — undifferentiated scores and assumed controls",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Risk assessments shall distinguish between inherent risk '
            "and residual risk, accounting for the effectiveness of "
            'existing controls."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0108 ── Risk treatment plan without timeline (straightforward) ──────────
EXAMPLES.append((
    {
        "control_text": (
            "Identified cybersecurity risks shall have documented treatment "
            "plans with defined owners, actions, and timelines."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.RA-06", "confidence": 0.89,
                "rationale": (
                    "ID.RA-06 requires risk responses to be chosen, prioritized, "
                    "planned, tracked, and communicated. Documented treatment "
                    "plans with owners, actions, and timelines directly "
                    "implement this requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-04", "confidence": 0.80,
                "rationale": (
                    "GV.RM-04 requires strategic direction for managing "
                    "cybersecurity risks. Risk treatment plans are the "
                    "operational implementation of that strategic direction "
                    "at the individual risk level."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Treatment plans exist without timelines. 'Implement MFA "
                "for privileged accounts' is a treatment action — 'by Q3' "
                "is a treatment plan. Without a timeline, treatment actions "
                "are aspirations that may never be prioritized against "
                "other operational demands."
            ),
            (
                "Treatment plans have no named owners. A plan owned by "
                "'IT' or 'the security team' is owned by no one. "
                "Accountability requires a named individual responsible "
                "for plan execution and status reporting."
            ),
            (
                "Treatment plans are not tracked against completion. "
                "Plans documented at risk assessment time are not "
                "revisited until the next annual assessment — "
                "when they are re-documented as new findings "
                "because their prior status was never tracked."
            ),
        ],
        "remediation_suggestions": [
            (
                "Require complete treatment plans: each risk treatment "
                "action must have a named owner, completion date, "
                "measurable success criteria, and interim milestones "
                "for multi-step treatments."
            ),
            (
                "Track treatment plan status monthly: risk treatment "
                "plan status is reviewed at the monthly risk management "
                "meeting. Plans behind schedule are escalated to CISO."
            ),
            (
                "Close the loop at next assessment: each annual assessment "
                "begins with a review of prior-year treatment plan outcomes. "
                "Incomplete treatments from prior years are escalated, "
                "not re-documented as new findings."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Treatment plans without timelines and owners are documentation "
                "of intent — not governance of action. Known risks accumulate "
                "unaddressed while the plan sits in a register."
            ),
            "likelihood": "High — treatment plans without timelines and owners are the dominant pattern.",
            "impact": "High — untracked treatment plans leave known risks unaddressed indefinitely.",
            "risk_owner_role": "CISO as treatment plan accountability owner.",
            "acceptance_rationale_guidance": (
                "Document: percentage of treatment plans with owners "
                "and timelines, tracking mechanism, and overdue plan rate."
            ),
            "review_period": "Monthly treatment plan status review.",
            "compensating_controls_required": [
                "Monthly overdue treatment plan report to CISO.",
                "Escalation process for treatments overdue by more than 90 days.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_27", "NIST_CSF_2.0:chunk_16"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0108", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Risk treatment plans — absent timelines, owners, and tracking",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Identified cybersecurity risks shall have documented treatment '
            'plans with defined owners, actions, and timelines."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0109 ── Risk reassessment after environment changes (nuanced) ──────────
EXAMPLES.append((
    {
        "control_text": (
            "Cybersecurity risk assessments shall be updated when significant "
            "changes occur to organizational systems, the threat landscape, "
            "or the regulatory environment."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.RA-07", "confidence": 0.85,
                "rationale": (
                    "ID.RA-07 requires changes and exceptions to be managed. "
                    "Environmental changes that affect risk must trigger "
                    "reassessment — risk assessments that don't reflect "
                    "the current environment do not support current decisions."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-06", "confidence": 0.80,
                "rationale": (
                    "GV.RM-06 requires a standardized risk method. Triggering "
                    "reassessment on significant changes is a required element "
                    "of a complete risk management methodology."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Risk assessments are annual — they don't reflect the current "
                "environment. Organizations with annual risk assessment cycles "
                "may deploy significant new systems, migrate to cloud, "
                "acquire companies, or face new regulatory requirements "
                "in the 12 months between assessments — without updating "
                "the risk register. The annual assessment is scheduled "
                "regardless of whether the environment has changed."
            ),
            (
                "'Significant change' is not defined. Without a definition, "
                "teams determine significance independently — and consistently "
                "under-report changes that should trigger reassessment. "
                "A new payment processing system, a cloud migration, "
                "or a significant acquisition may not be assessed as "
                "requiring risk register updates."
            ),
            (
                "No integration between change management and risk management. "
                "Significant changes are tracked in change management; "
                "risk management is a separate process. The two processes "
                "don't communicate — changes don't trigger risk review, "
                "and risk assessments don't reference change history."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define significance triggers: new system deployments above "
                "a defined data classification, cloud migrations, mergers "
                "and acquisitions, new regulatory requirements, and significant "
                "threat actor developments require targeted risk register "
                "review within 30 days."
            ),
            (
                "Integrate change management with risk management: the "
                "change advisory board reviews approved changes for risk "
                "register impact. Changes with potential risk register "
                "implications are flagged for risk team follow-up."
            ),
            (
                "Supplement annual assessments with event-driven updates: "
                "the annual assessment is a comprehensive review; event-driven "
                "updates address specific new risks created by identified "
                "triggers between annual cycles."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Static risk assessments in dynamic environments produce "
                "outdated risk intelligence — new risks go unmanaged "
                "until the next annual cycle."
            ),
            "likelihood": "High — annual-only risk assessment cycles are the dominant pattern.",
            "impact": "High — new systems deployed without risk assessment create unmanaged production risk.",
            "risk_owner_role": "CISO with Change Management process owner.",
            "acceptance_rationale_guidance": (
                "Document: defined triggers, integration with change management, "
                "and event-driven update process."
            ),
            "review_period": "Quarterly review of change log for risk register impact.",
            "compensating_controls_required": [
                "Change management review for risk register impact on all significant changes.",
                "Threat intelligence monitoring to trigger risk register updates for major threat developments.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_26", "NIST_CSF_2.0:chunk_43"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0109", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Risk reassessment triggers — static annual cycle in dynamic environment",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Cybersecurity risk assessments shall be updated when significant '
            "changes occur to organizational systems, the threat landscape, "
            'or the regulatory environment."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0110 ── Risk communication to leadership (nuanced) ─────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Cybersecurity risk information shall be communicated to "
            "organizational leadership in a form that supports informed "
            "risk management decisions."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-05", "confidence": 0.84,
                "rationale": (
                    "GV.RM-05 requires lines of communication across the "
                    "organization to be established for cybersecurity risks. "
                    "Leadership communication is the primary upward channel "
                    "in that communication structure."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OV-01", "confidence": 0.81,
                "rationale": (
                    "GV.OV-01 requires cybersecurity risk management strategy "
                    "to be reviewed by organizational leadership. Informed "
                    "review requires communication in a form leadership "
                    "can understand and act upon."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Risk reporting is too technical for leadership action. "
                "CISO reports to leadership present CVSSs, vulnerability counts, "
                "and technical control status — information that does not "
                "translate directly into business risk decisions. Leadership "
                "cannot determine from this information whether the risk level "
                "is acceptable, what decisions are required, or what resources "
                "are needed."
            ),
            (
                "Risk reporting doesn't connect to business impact. Cybersecurity "
                "risks reported without translation to business consequences "
                "(revenue impact, regulatory penalty, operational disruption) "
                "are abstract to business leadership. The connection between "
                "an unpatched vulnerability and a business outcome is not made."
            ),
            (
                "Risk reporting cadence doesn't match decision-making cadence. "
                "Annual or infrequent risk reporting to leadership produces "
                "a governance checkpoint, not ongoing risk management involvement. "
                "Leadership risk awareness is current once a year and stale "
                "for the remaining 11 months."
            ),
        ],
        "remediation_suggestions": [
            (
                "Translate risk to business language: leadership risk reporting "
                "leads with business impact — operational disruption, "
                "regulatory exposure, financial impact — and supports with "
                "technical context. Risk is presented as business risk, "
                "not security metrics."
            ),
            (
                "Define a regular risk communication cadence: monthly "
                "risk dashboard to CISO and executive team, quarterly "
                "risk briefing to executive leadership, annual risk "
                "assessment summary to board risk committee."
            ),
            (
                "Include explicit decision requests: risk communications "
                "to leadership identify decisions required — resource "
                "allocation, risk acceptance, risk appetite confirmation — "
                "not just information."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Risk information not translated for leadership decision-making "
                "produces informed security teams and uninformed business "
                "leaders — preventing the resource allocation and risk "
                "acceptance decisions that security programs require."
            ),
            "likelihood": "High — technical risk reporting to business leadership is the dominant pattern.",
            "impact": "High — uninformed leadership cannot make risk decisions, approve resources, or acknowledge acceptable risk.",
            "risk_owner_role": "CISO as owner of leadership risk communication.",
            "acceptance_rationale_guidance": (
                "Document: reporting format, cadence, and decision-request mechanism."
            ),
            "review_period": "Annual communication format review with leadership feedback.",
            "compensating_controls_required": [
                "Executive risk briefing before any significant risk acceptance or resource request.",
                "Board risk committee cybersecurity agenda item at least annually.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_16", "NIST_CSF_2.0:chunk_12"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0110", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Risk communication — technical reporting not translatable to leadership decisions",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Cybersecurity risk information shall be communicated to '
            "organizational leadership in a form that supports informed "
            'risk management decisions."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0111 ── Third-party risk integration into enterprise risk (nuanced) ─────
EXAMPLES.append((
    {
        "control_text": (
            "Third-party and supply chain risks shall be identified, "
            "assessed, and integrated into the organization's enterprise "
            "risk management program."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-03", "confidence": 0.85,
                "rationale": (
                    "GV.RM-03 requires cybersecurity risk management to be "
                    "integrated into enterprise risk management. Third-party "
                    "risks are a cybersecurity risk category requiring the "
                    "same integration."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-09", "confidence": 0.82,
                "rationale": (
                    "GV.SC-09 requires supply chain security practices to "
                    "be integrated into cybersecurity and enterprise risk "
                    "programs — directly requiring the integration this "
                    "control mandates."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Third-party risk management and enterprise risk management "
                "operate as separate programs. TPRM produces vendor risk "
                "scores; ERM manages strategic and operational risk. "
                "The most significant organizational risks may come from "
                "third-party dependencies — but if those risks live only "
                "in TPRM and don't surface in ERM, leadership doesn't "
                "see them in the organizational risk picture."
            ),
            (
                "Supply chain risks are not represented in the risk register. "
                "Enterprise risk registers capture technology, operational, "
                "and financial risks — third-party technology dependencies, "
                "single-source vendors, and critical SaaS platform risks "
                "are absent."
            ),
            (
                "No aggregated third-party risk view. Individual vendor "
                "assessments exist for each vendor in isolation — but the "
                "cumulative risk from vendor concentration, common "
                "dependencies, and interconnected vendor relationships "
                "is not assessed."
            ),
        ],
        "remediation_suggestions": [
            (
                "Integrate TPRM outputs into the enterprise risk register: "
                "critical vendor risk findings above defined thresholds "
                "are escalated to the enterprise risk register. "
                "TPRM and ERM share a reporting cadence."
            ),
            (
                "Assess supply chain concentration risk: identify critical "
                "vendor dependencies, single points of failure in the "
                "vendor ecosystem, and common technology dependencies "
                "across vendors. Concentration risk is a risk register entry."
            ),
            (
                "Include TPRM in enterprise risk committee reporting: "
                "third-party risk summary is a standing agenda item in "
                "the enterprise risk committee, presented by the CISO "
                "alongside other risk categories."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Third-party risks invisible to enterprise risk governance "
                "create organizational exposures that leadership cannot see, "
                "resource, or manage at the enterprise level."
            ),
            "likelihood": "High — TPRM and ERM program integration is consistently absent.",
            "impact": "High — critical supply chain risks not in ERM are not managed at the appropriate organizational level.",
            "risk_owner_role": "CISO and Chief Risk Officer as co-owners.",
            "acceptance_rationale_guidance": (
                "Document: TPRM-ERM integration mechanism, risk register "
                "representation of third-party risks, and reporting cadence."
            ),
            "review_period": "Quarterly TPRM summary in enterprise risk committee.",
            "compensating_controls_required": [
                "Critical vendor risk threshold triggering automatic ERM escalation.",
                "Annual supply chain concentration risk assessment.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_15", "NIST_CSF_2.0:chunk_16"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0111", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Third-party risk integration — TPRM and ERM operating independently",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Third-party and supply chain risks shall be identified, '
            "assessed, and integrated into the organization's enterprise "
            'risk management program."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0112 ── Emerging risk identification (nuanced) ─────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall monitor for emerging cybersecurity "
            "threats and incorporate identified emerging risks into "
            "the risk management program."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.RA-02", "confidence": 0.84,
                "rationale": (
                    "ID.RA-02 requires cyber threat intelligence to be "
                    "received from information sharing forums. Emerging "
                    "threat monitoring through intelligence sources is "
                    "the mechanism for meeting this requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.RA-03", "confidence": 0.82,
                "rationale": (
                    "ID.RA-03 requires internal and external threats to "
                    "be identified and recorded. Emerging threats represent "
                    "a dynamic external threat category requiring active "
                    "identification, not just annual assessment."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Emerging risk monitoring is ad hoc. Risk management programs "
                "address known, previously-identified risks — they don't have "
                "a systematic process for identifying risks that don't yet "
                "appear in the risk register. AI-specific risks, new attacker "
                "techniques, and novel regulatory exposures emerge between "
                "annual assessment cycles and are missed."
            ),
            (
                "No defined threat intelligence integration into risk management. "
                "Threat intelligence may be consumed by the SOC for detection — "
                "but intelligence indicating a new attack technique targeting "
                "the organization's technology stack doesn't automatically "
                "trigger a risk register update."
            ),
            (
                "Emerging technology risks lag technology adoption. "
                "Organizations adopt new technologies (AI, cloud, IoT) "
                "before the risk management program has assessed them. "
                "The risk register reflects the prior year's technology "
                "environment, not the current one."
            ),
        ],
        "remediation_suggestions": [
            (
                "Establish a threat intelligence-to-risk management pipeline: "
                "significant threat intelligence findings that affect the "
                "organization's risk profile trigger a targeted risk register "
                "update within 30 days."
            ),
            (
                "Include emerging technology risk as an annual risk assessment "
                "scope item: technologies adopted since the last assessment "
                "are explicitly included in scope. Technology roadmap is "
                "reviewed as part of risk assessment scoping."
            ),
            (
                "Participate in industry threat sharing: ISAC membership, "
                "CISA advisories, and industry working groups provide "
                "early emerging threat intelligence relevant to the "
                "organization's sector."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Risk programs without emerging risk monitoring are always "
                "one assessment cycle behind the current threat landscape — "
                "a lag that compounds as technology adoption accelerates."
            ),
            "likelihood": "High — emerging risk monitoring processes are absent in most risk programs.",
            "impact": "Moderate to High — lag in emerging risk identification produces unmanaged exposures.",
            "risk_owner_role": "CISO as emerging risk identification owner.",
            "acceptance_rationale_guidance": (
                "Document: threat intelligence sources, integration process, "
                "and technology roadmap coverage."
            ),
            "review_period": "Quarterly emerging risk review.",
            "compensating_controls_required": [
                "ISAC or sector threat intelligence subscription.",
                "Quarterly technology roadmap review for risk register impact.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_25", "NIST_CSF_2.0:chunk_26"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0112", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Emerging risk — ad hoc monitoring and intelligence-to-risk management gap",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall monitor for emerging cybersecurity '
            "threats and incorporate identified emerging risks into "
            'the risk management program."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0113 ── Risk ownership without accountability (nuanced) ────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Each identified cybersecurity risk shall be assigned to "
            "a named risk owner who is accountable for monitoring "
            "the risk and ensuring treatment plans are executed."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RR-01", "confidence": 0.84,
                "rationale": (
                    "GV.RR-01 requires organizational leadership to be "
                    "accountable for cybersecurity risk. Risk ownership "
                    "at the individual risk level operationalizes this "
                    "accountability requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.RA-06", "confidence": 0.82,
                "rationale": (
                    "ID.RA-06 requires risk responses to be tracked and "
                    "communicated. Risk ownership is the accountability "
                    "mechanism ensuring tracking and communication occur."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Risks are owned by 'the security team' or 'IT' rather than "
                "named individuals. Shared ownership is no ownership — "
                "when everyone is responsible, no one is accountable. "
                "Risk treatment actions with team-level owners are not "
                "prioritized, are not tracked, and do not escalate when "
                "delayed."
            ),
            (
                "Risk owners are not informed they own a risk. Ownership "
                "is assigned in the risk register without communicating "
                "to the owner what ownership requires: monitoring the risk, "
                "ensuring treatment plan execution, and reporting status "
                "to the CISO."
            ),
            (
                "Risk ownership is not tied to performance management. "
                "A risk owner with no accountability mechanism — no performance "
                "objective, no escalation path, no consequence for "
                "non-execution — has the title of owner without the function."
            ),
        ],
        "remediation_suggestions": [
            (
                "Require named individual risk owners: each risk register "
                "entry has a named individual (not team) as owner. "
                "The owner is the person with authority and accountability "
                "for treatment plan execution."
            ),
            (
                "Communicate ownership requirements: each risk owner receives "
                "a written description of their ownership responsibilities — "
                "monitoring, treatment plan oversight, status reporting — "
                "and acknowledges these requirements."
            ),
            (
                "Report risk owner performance to management: quarterly "
                "risk treatment status is reported to risk owners' management "
                "chains. Persistent non-execution is an HR matter, "
                "not just a risk management matter."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Risks without named, informed, and accountable owners "
                "are unmanaged regardless of what the risk register says. "
                "Treatment actions without accountable owners don't get done."
            ),
            "likelihood": "High — team-level risk ownership without individual accountability is very common.",
            "impact": "High — unexecuted treatment plans leave known risks unaddressed.",
            "risk_owner_role": "CISO as risk program owner responsible for ownership assignment.",
            "acceptance_rationale_guidance": (
                "Document: ownership assignment process, communication "
                "to owners, and performance accountability mechanism."
            ),
            "review_period": "Quarterly owner acknowledgment and status check.",
            "compensating_controls_required": [
                "Quarterly risk ownership confirmation from each named owner.",
                "Treatment status reporting to management chains.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_13", "NIST_CSF_2.0:chunk_27"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0113", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Risk ownership — team-level assignment without individual accountability",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Each identified cybersecurity risk shall be assigned to '
            "a named risk owner who is accountable for monitoring "
            'the risk and ensuring treatment plans are executed."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0114 ── Self-assessment bias (nuanced) ──────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Cybersecurity risk assessments shall be conducted by "
            "assessors with independence from the systems and processes "
            "being assessed."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OV-03", "confidence": 0.81,
                "rationale": (
                    "GV.OV-03 requires organizational cybersecurity program "
                    "results to be used for improvement. Independent assessment "
                    "is required to produce unbiased results that can genuinely "
                    "drive improvement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-06", "confidence": 0.78,
                "rationale": (
                    "GV.RM-06 requires a standardized risk method. Assessor "
                    "independence is a methodology quality control that "
                    "ensures results reflect actual risk, not the assessor's "
                    "professional interest in the outcome."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Teams assess their own systems — self-assessment bias is "
                "systematic. System administrators who built and maintain "
                "a system conducting a risk assessment of that system have "
                "an inherent interest in a favorable outcome. Known gaps "
                "are not surfaced; strengths are emphasized. The assessment "
                "reflects what the system team wants to believe about their "
                "system, not what an independent observer would find."
            ),
            (
                "Self-assessment cannot catch blind spots. The most dangerous "
                "risks are the ones the system team doesn't know exist — "
                "which only an independent assessor can identify. "
                "Self-assessors cannot assess what they cannot see."
            ),
            (
                "Independence is not defined or required. The assessment "
                "process doesn't specify what level of independence is required — "
                "organizational separation, functional separation, or full "
                "third-party independence. Without this requirement, "
                "self-assessment is the default."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define independence requirements by assessment type: "
                "routine assessments — functional separation (different team); "
                "high and critical system assessments — organizational separation "
                "(different department or external); regulatory assessments — "
                "third-party independence."
            ),
            (
                "Require cross-team assessment for standard risk assessments: "
                "a team other than the system owner conducts or validates "
                "the assessment. Self-assessment may be used for initial "
                "data collection but not for final scoring."
            ),
            (
                "Periodic third-party assessment of high-risk systems: "
                "critical systems receive independent third-party assessment "
                "at least every three years, supplementing internal assessments."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Self-assessment of owned systems produces optimistic risk "
                "scores that conceal real gaps — the organization's risk "
                "register reflects what teams want to believe, not what "
                "they actually face."
            ),
            "likelihood": "High — self-assessment is the most common assessment approach.",
            "impact": "High — optimistic self-assessment produces risk management decisions based on false confidence.",
            "risk_owner_role": "CISO as assessment methodology owner.",
            "acceptance_rationale_guidance": (
                "Document: independence requirements, cross-team assessment "
                "process, and third-party assessment schedule."
            ),
            "review_period": "Annual review of assessment independence compliance.",
            "compensating_controls_required": [
                "Mandatory cross-team review for all high and critical risk assessments.",
                "Third-party assessment on a defined periodic schedule for critical systems.",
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
        "example_id": "cs-0114", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Self-assessment bias — teams assessing their own systems",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Cybersecurity risk assessments shall be conducted by '
            "assessors with independence from the systems and processes "
            'being assessed."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0115 ── AI risk not in risk register (nuanced) ─────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Risks associated with organizational use of artificial "
            "intelligence systems shall be identified and included "
            "in the enterprise cybersecurity risk register."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "MAP",
                "category": "MAP 5.1", "confidence": 0.70,
                "rationale": (
                    "MAP 5.1 requires AI impact likelihood and magnitude "
                    "to be estimated. Risk register inclusion provides "
                    "the tracking and governance mechanism for managing "
                    "those estimated impacts."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-03", "confidence": 0.82,
                "rationale": (
                    "GV.RM-03 requires cybersecurity risk management to be "
                    "integrated into enterprise risk management. AI-specific "
                    "cybersecurity risks are a risk category requiring the "
                    "same integration."
                ),
            },
        ],
        "gaps_identified": [
            (
                "AI systems are deployed before AI risks appear in the risk "
                "register. Organizations adopting AI tools, deploying "
                "AI-powered features, and using external AI services "
                "accumulate AI-specific risks that don't appear in the "
                "risk register because risk management programs haven't "
                "been updated to include AI as a risk category."
            ),
            (
                "AI risks don't fit standard risk categories. Traditional "
                "risk registers have categories for technology risk, "
                "operational risk, and vendor risk — but AI introduces "
                "novel risk types (model hallucination, training data "
                "exposure, prompt injection, bias in decisions) that "
                "don't map cleanly to existing categories."
            ),
            (
                "AI risk velocity exceeds risk assessment cycles. "
                "AI adoption is moving faster than annual risk assessment "
                "cycles. New AI tools, updated models, and new use cases "
                "emerge continuously — the risk register is always "
                "one cycle behind."
            ),
        ],
        "remediation_suggestions": [
            (
                "Add AI as a formal risk category: update the risk register "
                "template and risk management methodology to include "
                "AI-specific risk dimensions. AI risk owners are identified "
                "for each significant AI system."
            ),
            (
                "Conduct an AI risk inventory as a starting point: "
                "a structured inventory of current AI systems, their "
                "use cases, and associated risks provides the starting "
                "point for AI risk register population."
            ),
            (
                "Define AI risk update triggers: new AI system deployment, "
                "model provider update, or new use case triggers risk "
                "register update within 30 days — rather than waiting "
                "for the next annual cycle."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "AI risks not in the risk register are unmanaged at the "
                "program level — no treatment plans, no ownership, "
                "no leadership visibility."
            ),
            "likelihood": "High — AI risk register integration lags AI adoption velocity.",
            "impact": "High — growing AI risk exposure managed informally rather than through program governance.",
            "risk_owner_role": "CISO as risk register owner with AI governance leadership.",
            "acceptance_rationale_guidance": (
                "Document: AI risk inventory status, risk register "
                "integration timeline, and interim AI risk reporting."
            ),
            "review_period": "Quarterly AI risk register review.",
            "compensating_controls_required": [
                "AI system registry reviewed for risk register impact quarterly.",
                "Interim CISO AI risk briefing pending formal register integration.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_48", "NIST_CSF_2.0:chunk_16"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0115", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "AI risk register integration — AI adoption ahead of risk governance",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Risks associated with organizational use of artificial '
            "intelligence systems shall be identified and included "
            'in the enterprise cybersecurity risk register."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0116 ── Control effectiveness measurement gap (nuanced) ────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The effectiveness of security controls shall be measured "
            "and assessed as part of the cybersecurity risk management "
            "program."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OV-02", "confidence": 0.83,
                "rationale": (
                    "GV.OV-02 requires cybersecurity risk management results "
                    "to be used to inform and improve the cybersecurity strategy. "
                    "Control effectiveness measurement generates the inputs "
                    "for that improvement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.RA-05", "confidence": 0.81,
                "rationale": (
                    "ID.RA-05 requires threats, vulnerabilities, likelihoods, "
                    "and impacts to inform inherent risk and risk response "
                    "priorities. Residual risk scoring requires control "
                    "effectiveness as an input — unmeasured controls produce "
                    "unreliable residual risk scores."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Controls are assumed effective without measurement. "
                "Risk assessments apply residual risk reductions for controls "
                "that exist as policies or documented requirements — "
                "without testing whether those controls are actually working. "
                "A control that is documented but misconfigured, bypassed, "
                "or not enforced provides no actual risk reduction — "
                "but receives full residual risk credit."
            ),
            (
                "No defined metrics for control effectiveness. 'The firewall "
                "is effective' is not a measurement — it is an opinion. "
                "Effective control measurement requires defined metrics: "
                "firewall policy review date, rule exceptions count, "
                "IDS alert response time, blocked connection rate."
            ),
            (
                "Control effectiveness measurement is not tied to the "
                "risk management program. Security metrics may exist in "
                "operational dashboards without connecting to risk register "
                "entries. A control measured as ineffective doesn't "
                "automatically trigger risk register updates."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define effectiveness metrics for key controls: for each "
                "significant control in the risk register, document the "
                "measurable indicators of effectiveness and the testing "
                "cadence. Control effectiveness is tested, not assumed."
            ),
            (
                "Connect control testing to risk register: control effectiveness "
                "test results feed directly into residual risk scoring. "
                "A failed control test triggers risk register update "
                "and owner notification within 30 days."
            ),
            (
                "Include control testing in risk assessment scope: annual "
                "risk assessments include a control effectiveness testing "
                "component, not just a documentation review."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unmeasured controls produce unreliable residual risk scores — "
                "the risk register may show acceptable residual risk based "
                "on controls that aren't actually working."
            ),
            "likelihood": "High — control effectiveness measurement beyond documentation review is uncommon.",
            "impact": "High — incorrect residual risk scores produce false assurance and misallocated remediation resources.",
            "risk_owner_role": "CISO as risk program owner.",
            "acceptance_rationale_guidance": (
                "Document: control testing approach, metric definitions, "
                "and risk register feedback process."
            ),
            "review_period": "Annual control effectiveness assessment. Quarterly sampling for critical controls.",
            "compensating_controls_required": [
                "Annual penetration test as independent control effectiveness validation.",
                "Quarterly control status dashboard reviewed by CISO.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_12", "NIST_CSF_2.0:chunk_27"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0116", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Control effectiveness — assumed without measurement, not connected to risk register",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The effectiveness of security controls shall be measured '
            "and assessed as part of the cybersecurity risk management "
            'program."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0117 ── Risk program metrics and governance (straightforward) ───────────
EXAMPLES.append((
    {
        "control_text": (
            "The cybersecurity risk management program shall include "
            "defined metrics to measure program effectiveness and "
            "report outcomes to senior leadership."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OV-01", "confidence": 0.85,
                "rationale": (
                    "GV.OV-01 requires cybersecurity risk management strategy "
                    "to be reviewed by leadership. Program metrics provide "
                    "the objective basis for that review."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OV-02", "confidence": 0.83,
                "rationale": (
                    "GV.OV-02 requires cybersecurity risk management results "
                    "to inform and improve the strategy. Program metrics "
                    "are the results that enable this improvement loop."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Risk program metrics are undefined. Measuring risk program "
                "effectiveness requires defined metrics — risk register currency, "
                "treatment plan completion rate, risk acceptance compliance rate, "
                "assessor training completion, and risk score accuracy "
                "(validated by control testing outcomes). Without defined "
                "metrics, the program is described qualitatively, not measured."
            ),
            (
                "No feedback loop between program metrics and program improvement. "
                "Metrics collected but not connected to specific program "
                "improvement actions don't produce improvement — they produce "
                "a dashboard."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define risk program KPIs: at minimum — risk register "
                "currency (% updated within 90 days), treatment plan "
                "completion rate, risk acceptance compliance rate (% with "
                "required approvals), and assessor training completion. "
                "Report quarterly to CISO."
            ),
            (
                "Connect metric thresholds to improvement actions: metrics "
                "below threshold trigger specific program improvement "
                "actions with defined owners and timelines."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Risk programs without metrics cannot demonstrate effectiveness, "
                "identify improvement areas, or justify continued investment."
            ),
            "likelihood": "High — risk program metrics are absent in most programs.",
            "impact": "Moderate — governance gap affecting program credibility and improvement.",
            "risk_owner_role": "CISO as risk program owner.",
            "acceptance_rationale_guidance": (
                "Document: current metrics, reporting cadence, and improvement action process."
            ),
            "review_period": "Annual program metrics review. Quarterly reporting cadence.",
            "compensating_controls_required": [
                "Qualitative risk program assessment by external reviewer annually.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_12", "NIST_CSF_2.0:chunk_16"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0117", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Risk program metrics — undefined KPIs and absent improvement feedback loop",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The cybersecurity risk management program shall include '
            "defined metrics to measure program effectiveness and "
            'report outcomes to senior leadership."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0118 ── Regulatory mapping in risk assessments (nuanced) ────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Cybersecurity risk assessments shall incorporate applicable "
            "regulatory and legal requirements to ensure compliance "
            "obligations are reflected in the risk management program."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OC-03", "confidence": 0.87,
                "rationale": (
                    "GV.OC-03 requires legal and regulatory requirements "
                    "to be understood and inform risk management. Regulatory "
                    "mapping in risk assessments is the primary mechanism "
                    "for ensuring compliance obligations are managed as risks."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-03", "confidence": 0.81,
                "rationale": (
                    "GV.RM-03 requires cybersecurity risk management to be "
                    "integrated into the enterprise context. Regulatory "
                    "requirements are a key element of the enterprise context "
                    "that risk management must reflect."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Risk assessments don't reference regulatory requirements. "
                "Assessors evaluate technical risks — vulnerability exposure, "
                "control gaps — without connecting them to applicable "
                "regulatory obligations. A risk that creates HIPAA, PCI-DSS, "
                "or SOX exposure is assessed the same as a risk without "
                "regulatory implications — missing the additional urgency "
                "and specific remediation requirements that regulatory "
                "obligations impose."
            ),
            (
                "Regulatory landscape changes don't trigger risk reassessment. "
                "New regulatory requirements (amended HIPAA Security Rule, "
                "new state privacy laws, updated PCI-DSS requirements) "
                "should trigger risk register updates — but without a "
                "regulatory monitoring and integration process, they don't."
            ),
        ],
        "remediation_suggestions": [
            (
                "Map risks to applicable regulations: for each risk register "
                "entry, document which regulatory requirements it affects. "
                "Risks with regulatory implications receive elevated priority."
            ),
            (
                "Integrate regulatory monitoring into risk management: "
                "legal counsel provides annual regulatory landscape review. "
                "Significant regulatory changes trigger targeted risk "
                "register updates within 60 days."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Risk assessments without regulatory mapping miss compliance "
                "urgency and specific requirements — creating regulatory "
                "violations treated as ordinary technical risks."
            ),
            "likelihood": "Moderate — regulatory mapping in risk assessments is inconsistently applied.",
            "impact": "High for regulated industries — regulatory violations with enforcement consequences.",
            "risk_owner_role": "CISO with Legal and Compliance as co-owners.",
            "acceptance_rationale_guidance": (
                "Document: regulatory landscape, mapping approach in "
                "risk assessments, and update trigger process."
            ),
            "review_period": "Annual regulatory landscape review with Legal.",
            "compensating_controls_required": [
                "Annual compliance review as supplementary to risk-based regulatory management.",
                "Legal counsel involved in all risk acceptances with regulatory implications.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_14", "NIST_CSF_2.0:chunk_16"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0118", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Regulatory mapping — absent from risk assessments",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Cybersecurity risk assessments shall incorporate applicable '
            "regulatory and legal requirements to ensure compliance "
            'obligations are reflected in the risk management program."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0119 ── Risk transfer strategy (nuanced) ────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Cybersecurity risk transfer mechanisms, including cyber "
            "insurance, shall be evaluated as part of the organization's "
            "risk treatment strategy."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.RA-06", "confidence": 0.82,
                "rationale": (
                    "ID.RA-06 requires risk responses to be chosen and "
                    "prioritized. Transfer is a legitimate risk response "
                    "that must be evaluated alongside mitigation, avoidance, "
                    "and acceptance."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-07", "confidence": 0.78,
                "rationale": (
                    "GV.RM-07 requires strategic risk responses to be "
                    "characterized. Risk transfer through cyber insurance "
                    "is a strategic risk response requiring explicit evaluation."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Risk transfer is not evaluated as a treatment option. "
                "Risk treatment decisions default to mitigate or accept — "
                "risk transfer through cyber insurance, contractual "
                "indemnification, or service provider liability is not "
                "evaluated as an option for risks where transfer is "
                "more cost-effective than technical mitigation."
            ),
            (
                "Cyber insurance coverage is not connected to the risk "
                "register. Insurance is procured by Finance without "
                "security team input on coverage adequacy. The risk "
                "register contains risks that cyber insurance may cover — "
                "but insurance coverage terms are not evaluated against "
                "risk register entries."
            ),
            (
                "Insurance coverage requirements change as the risk "
                "environment changes. New risks, new cloud deployments, "
                "or new AI systems may change insurance requirements — "
                "but coverage is reviewed only at annual renewal without "
                "security team input on material changes."
            ),
        ],
        "remediation_suggestions": [
            (
                "Include transfer as a treatment option in the methodology: "
                "the risk treatment decision process explicitly evaluates "
                "transfer alongside mitigation. Risk register entries "
                "document whether transfer was considered and the outcome "
                "of that evaluation."
            ),
            (
                "Involve the security team in cyber insurance procurement: "
                "CISO reviews coverage terms against the risk register "
                "annually. Coverage gaps identified against risk register "
                "entries are flagged for Finance to address."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Risk treatment without transfer evaluation leaves cost-effective "
                "risk management options unexplored and coverage gaps undetected."
            ),
            "likelihood": "Moderate — risk transfer evaluation is absent in most security-led risk programs.",
            "impact": "Moderate — suboptimal risk treatment decisions from incomplete option consideration.",
            "risk_owner_role": "CISO with Finance and Legal as co-owners for insurance evaluation.",
            "acceptance_rationale_guidance": (
                "Document: transfer evaluation process, insurance coverage "
                "vs. risk register comparison, and security team input mechanism."
            ),
            "review_period": "Annual insurance coverage review with security team input.",
            "compensating_controls_required": [
                "Annual cyber insurance coverage review against risk register.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_27", "NIST_CSF_2.0:chunk_16"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0119", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Risk transfer — absent evaluation and disconnected cyber insurance",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Cybersecurity risk transfer mechanisms, including cyber '
            "insurance, shall be evaluated as part of the organization's "
            'risk treatment strategy."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0120 ── Produced artifact vs. process conflation (tricky) ──────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall conduct annual cybersecurity risk "
            "assessments and document the results."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.RA-04", "confidence": 0.85,
                "rationale": (
                    "ID.RA-04 requires potential impacts and likelihoods to "
                    "be identified and recorded. Annual risk assessment and "
                    "documentation directly implements this identification "
                    "and recording requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.RA-05", "confidence": 0.83,
                "rationale": (
                    "ID.RA-05 requires threats, vulnerabilities, likelihoods, "
                    "and impacts to inform inherent risk understanding. "
                    "Documented risk assessment results provide this basis."
                ),
            },
        ],
        "gaps_identified": [
            (
                "An assessment report is produced but the process it documents "
                "is not a risk assessment. Organizations produce annual "
                "'risk assessment' documents that are actually compliance "
                "checklists, control gap analyses, or audit findings — "
                "mislabeled as risk assessments. The distinction matters: "
                "a control gap is a finding that a control doesn't meet "
                "its requirement; a risk is a statement of likelihood and "
                "impact. Conflating these produces reports that satisfy "
                "the documentation requirement while missing the risk "
                "management purpose."
            ),
            (
                "'Annual' cadence becomes the ceiling rather than the floor. "
                "Once the annual assessment is complete, risk management "
                "activity pauses until the next annual cycle — "
                "regardless of environmental changes. 'We did our annual "
                "assessment' becomes the answer to risk management questions "
                "for the entire subsequent year."
            ),
            (
                "Documentation is confused with management. Producing "
                "a risk assessment document meets the documentation requirement — "
                "it does not manage the risks identified. Risk management "
                "requires treatment plans, owners, tracking, and reporting "
                "that extend beyond the point-in-time document."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define what a risk assessment is and isn't: the risk "
                "assessment methodology document distinguishes risk assessment "
                "(likelihood, impact, risk level) from control gap analysis "
                "(control vs. requirement). Both are valuable; "
                "they are not interchangeable."
            ),
            (
                "Treat 'annual' as minimum frequency: define event triggers "
                "for risk assessment updates between annual cycles. "
                "Annual assessment is the comprehensive baseline; "
                "event-driven updates maintain currency."
            ),
            (
                "Separate documentation from management: risk assessment "
                "documentation is one output; the risk register, treatment "
                "plans, and tracking mechanism are the management outputs. "
                "Both are required — documentation alone is insufficient."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Annual risk assessment documentation without ongoing risk "
                "management satisfies a compliance requirement while failing "
                "the security purpose — known risks are documented but not managed."
            ),
            "likelihood": "High — annual assessment as compliance exercise without ongoing management is common.",
            "impact": "High — documented risks without active management accumulate as unaddressed exposure.",
            "risk_owner_role": "CISO as risk program owner accountable for management, not just documentation.",
            "acceptance_rationale_guidance": (
                "Document: ongoing risk management activities between annual "
                "cycles, treatment plan tracking, and management vs. "
                "documentation distinction."
            ),
            "review_period": "Ongoing risk management review cycle, not annual compliance checkpoint.",
            "compensating_controls_required": [
                "Monthly risk treatment plan status review.",
                "Quarterly risk register currency check.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_26", "NIST_CSF_2.0:chunk_27"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0120", "source_type": "core",
        "category": "risk_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "Assessment as artifact — document produced but risk not managed",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall conduct annual cybersecurity risk '
            'assessments and document the results."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0121 ── Risk aggregation and portfolio view (nuanced) ───────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall maintain an aggregate view of "
            "cybersecurity risks to identify concentrations, dependencies, "
            "and systemic risk patterns."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-03", "confidence": 0.83,
                "rationale": (
                    "GV.RM-03 requires cybersecurity risk to be integrated "
                    "into enterprise risk management. An aggregate risk view "
                    "is the integration mechanism — individual risk assessments "
                    "combined into an organizational risk portfolio."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OV-02", "confidence": 0.80,
                "rationale": (
                    "GV.OV-02 requires risk management results to inform "
                    "and improve strategy. Aggregate risk view provides "
                    "the strategic-level input that individual system "
                    "assessments cannot."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Individual risk assessments exist without an aggregate "
                "view. Each system has its own risk register; no process "
                "combines them. Organizations manage twenty separate "
                "medium risks without recognizing they aggregate to a "
                "high organizational risk — or that fifteen of them "
                "share a common dependency that is a single point of failure."
            ),
            (
                "Risk concentration is invisible at the individual assessment "
                "level. Heavy reliance on a single cloud provider, single "
                "identity vendor, or single backup solution creates "
                "concentration risk that doesn't appear in any individual "
                "system's risk assessment — only in the aggregate."
            ),
            (
                "Systemic risks that cut across all systems are missed. "
                "A missing control class (no MFA on any privileged account) "
                "or a common vulnerability (all web applications have the "
                "same framework vulnerability) is a systemic risk that "
                "is ten times the impact of any single instance — "
                "invisible without an aggregate view."
            ),
        ],
        "remediation_suggestions": [
            (
                "Produce an annual aggregate risk view: a portfolio-level "
                "analysis that combines individual system risks, identifies "
                "concentrations, flags common dependencies, and surfaces "
                "systemic patterns. Presented to executive leadership "
                "annually alongside the individual risk registers."
            ),
            (
                "Identify top-5 systemic risks annually: the risk management "
                "program explicitly identifies the five most significant "
                "cross-cutting risks as priority treatment items."
            ),
            (
                "Map technology dependencies in the risk register: shared "
                "infrastructure, common platforms, and vendor dependencies "
                "are mapped across risk register entries to surface "
                "concentration and single-point-of-failure risks."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Risk management without aggregate view misses systemic "
                "risks and concentrations that are only visible across "
                "the portfolio — managing trees without seeing the forest."
            ),
            "likelihood": "High — aggregate risk view is absent in most risk programs.",
            "impact": "High — systemic risks and concentrations undetected produce catastrophic correlated failures.",
            "risk_owner_role": "CISO and Chief Risk Officer as co-owners of aggregate view.",
            "acceptance_rationale_guidance": (
                "Document: aggregate view process, concentration analysis "
                "approach, and systemic risk identification."
            ),
            "review_period": "Annual aggregate risk view. Triggered by major infrastructure changes.",
            "compensating_controls_required": [
                "Technology dependency mapping as prerequisite to concentration analysis.",
                "Executive leadership review of aggregate risk view annually.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_16", "NIST_CSF_2.0:chunk_12"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0121", "source_type": "core",
        "category": "risk_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Risk aggregation — individual assessments without portfolio view",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall maintain an aggregate view of '
            "cybersecurity risks to identify concentrations, dependencies, "
            'and systemic risk patterns."'
        ),
        "assistant_content": "populated by writer",
    },
))


# ── BATCH RUNNER ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\nControlSense — Writing batch_core_009_risk_management")
    print(f"{'─' * 56}")
    success = 0
    for analysis_dict, metadata_dict in EXAMPLES:
        if validate_and_write(analysis_dict, metadata_dict):
            success += 1
    print(f"{'─' * 56}")
    print(f"Written: {success} / {len(EXAMPLES)}")
    print(f"\nRun python3 training/writer.py to verify total count.")
