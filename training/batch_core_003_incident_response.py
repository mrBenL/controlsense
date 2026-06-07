"""
ControlSense — Core Training Batch 003
Category: Incident Response
Examples: cs-0022 through cs-0034
Run: python3 training/batch_core_003_incident_response.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from training.writer import validate_and_write

EXAMPLES = []

# ── cs-0022 ── Tabletop exercise frequency and rigor (nuanced) ────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall conduct annual tabletop exercises "
            "to test the incident response plan."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.MA-01", "confidence": 0.88,
                "rationale": (
                    "RS.MA-01 requires the incident response plan to be executed "
                    "in coordination with relevant parties. Tabletop exercises "
                    "are the primary validation mechanism for plan executability."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.IM-04", "confidence": 0.82,
                "rationale": (
                    "ID.IM-04 requires response plans to incorporate lessons "
                    "learned. Tabletop exercises are the mechanism for generating "
                    "those lessons — without testing, improvement is theoretical."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 17.7", "confidence": 0.91,
                "rationale": (
                    "CIS 17.7 directly requires conducting routine incident "
                    "response exercises — exact alignment with this control."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Annual frequency is insufficient for complex IR plans. "
                "A plan tested once per year is not a practiced plan — "
                "it is a documented plan. High-risk scenarios (ransomware, "
                "supply chain compromise) warrant quarterly exercises at minimum."
            ),
            (
                "Tabletops are not consistently followed as prescribed. "
                "The most common failure mode: exercise facilitators guide "
                "participants toward comfortable outcomes rather than testing "
                "the hard decision points. The plan appears exercised — "
                "its failure modes are never discovered."
            ),
            (
                "No accountability mechanism when exercise reveals plan gaps. "
                "Lessons learned from tabletops are documented but not tracked "
                "to closure. The same gaps appear in successive annual exercises "
                "because no one is held accountable for remediation."
            ),
            (
                "Actual responders frequently don't participate. Senior leadership "
                "attends tabletops; the technical personnel who would execute "
                "the plan during a real incident often do not. The plan is "
                "exercised by the wrong audience."
            ),
        ],
        "remediation_suggestions": [
            (
                "Increase frequency and differentiate by scenario: annual "
                "full-plan tabletop, quarterly scenario-specific exercises "
                "(ransomware, data breach, insider threat). Rotate scenarios "
                "to prevent over-preparation for a single scenario."
            ),
            (
                "Require actual responders to participate: the exercise roster "
                "must include the technical personnel who would execute containment, "
                "communication, and recovery — not only leadership."
            ),
            (
                "Track lessons learned to closure: each gap identified in a "
                "tabletop generates a remediation action with an owner and "
                "deadline. Open items are reviewed at the next exercise and "
                "reported to leadership."
            ),
            (
                "Use external facilitators periodically to prevent guided "
                "outcomes. Internal facilitators may unconsciously avoid "
                "scenarios that expose organizational weaknesses."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "An untested IR plan is a hypothesis, not a capability. "
                "Annual insufficiently-rigorous tabletops create false confidence "
                "in response readiness — gaps surface during actual incidents."
            ),
            "likelihood": "High — untested plans fail predictably under incident pressure.",
            "impact": (
                "High — response delays from plan failures extend incident "
                "duration, data exposure, and recovery costs."
            ),
            "risk_owner_role": "CISO with direct accountability for IR program readiness.",
            "acceptance_rationale_guidance": (
                "Document: current exercise frequency, scenarios covered in "
                "the last 24 months, open lessons-learned action items, and "
                "a committed schedule for increased exercise frequency."
            ),
            "review_period": "Semi-annual review of exercise completion and lessons-learned closure rates.",
            "compensating_controls_required": [
                "Mandatory post-incident review after every real incident to supplement exercise gaps.",
                "Lessons-learned tracking register reviewed quarterly by CISO.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_55", "CIS_18:chunk_128"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0022", "source_type": "core",
        "category": "incident_response",
        "source_doc": "SME_interview_20260515",
        "source_section": "IR tabletop — insufficient frequency and guided outcomes",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall conduct annual tabletop exercises '
            'to test the incident response plan."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0023 ── IR playbook testing gap (nuanced) ──────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Incident response playbooks shall be developed and maintained "
            "for all critical incident types."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.MA-01", "confidence": 0.86,
                "rationale": (
                    "RS.MA-01 requires the IR plan to be executed per defined "
                    "procedures. Playbooks are the operational procedures that "
                    "make execution possible — development without testing "
                    "leaves executability unvalidated."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 17.4", "confidence": 0.89,
                "rationale": (
                    "CIS 17.4 requires establishing and maintaining an incident "
                    "response process. Playbooks are the documented procedures "
                    "of that process — maintenance without testing is insufficient."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Playbooks are developed but not tested against realistic scenarios. "
                "A playbook that has never been executed under simulated conditions "
                "will contain untested assumptions, missing steps, and unclear "
                "decision points that surface only during actual incidents."
            ),
            (
                "'Critical incident types' is undefined — each team determines "
                "which scenarios require playbooks independently. Ransomware, "
                "insider threat, supply chain compromise, and cloud-specific "
                "incidents may be absent from playbook coverage."
            ),
            (
                "Playbook ownership is commonly undefined. Without a named owner "
                "responsible for currency and testing, playbooks become stale "
                "as the environment changes and are not updated after incidents "
                "reveal their gaps."
            ),
            (
                "Playbooks do not account for tool or system unavailability. "
                "A ransomware playbook that requires SIEM access during a "
                "SIEM-impacting incident is an unusable playbook — "
                "degraded-mode procedures are absent."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define required playbook coverage: at minimum, ransomware, "
                "data breach, insider threat, DDoS, and supply chain compromise. "
                "AI-specific incident playbooks should be added as AI systems "
                "are deployed."
            ),
            (
                "Require annual playbook testing through tabletop or simulation: "
                "each playbook must be executed against a realistic scenario "
                "annually. Test results generate remediation actions."
            ),
            (
                "Assign named playbook owners: each playbook has a named owner "
                "responsible for annual review, post-incident updates, and "
                "testing coordination."
            ),
            (
                "Add degraded-mode procedures: for each critical tool required "
                "by the playbook, document the manual alternative if the tool "
                "is unavailable during the incident."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Untested playbooks contain silent failure points that become "
                "active failures during incidents — at the worst possible time."
            ),
            "likelihood": "High — untested playbooks reliably fail on first use under pressure.",
            "impact": "High — playbook failures extend containment time and data exposure duration.",
            "risk_owner_role": "CISO or IR program owner with playbook currency accountability.",
            "acceptance_rationale_guidance": (
                "Document: playbooks in existence, last test date for each, "
                "open gaps from last test, and a testing schedule. "
                "Untested playbooks must be explicitly listed as unvalidated."
            ),
            "review_period": "Annual testing of all playbooks. Post-incident review updates playbook within 30 days.",
            "compensating_controls_required": [
                "Mandatory post-incident review documents playbook gaps for immediate remediation.",
                "Playbook currency review checklist in change management process.",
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
                "control_id": "IR-3",
                "control_name": "Incident Response Testing",
                "context_note": (
                    "Here is another way to look at this: IR-3 requires testing "
                    "incident response capability using defined tests to determine "
                    "effectiveness — providing the testing cadence and methodology "
                    "requirements this control omits."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=IR-3"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_55", "CIS_18:chunk_127"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0023", "source_type": "core",
        "category": "incident_response",
        "source_doc": "SME_interview_20260515",
        "source_section": "IR playbooks — developed but not tested, coverage and ownership gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Incident response playbooks shall be developed and maintained '
            'for all critical incident types."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0024 ── IR role accountability gap (tricky) ────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "All personnel with incident response responsibilities shall "
            "execute their assigned roles in accordance with the incident "
            "response plan when an incident is declared."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RR-01", "confidence": 0.83,
                "rationale": (
                    "GV.RR-01 requires organizational leadership to be accountable "
                    "for cybersecurity risk. IR role execution without accountability "
                    "is a governance failure at the leadership level."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.MA-01", "confidence": 0.87,
                "rationale": (
                    "RS.MA-01 requires the IR plan to be executed. This control "
                    "addresses the human execution gap — the plan exists, "
                    "but role fulfillment during actual incidents is unenforceable."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 17.1", "confidence": 0.84,
                "rationale": (
                    "CIS 17.1 requires designating personnel to manage incident "
                    "handling. Designation without accountability for execution "
                    "satisfies the letter of CIS 17.1 while failing its intent."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No enforcement mechanism exists when assigned personnel do not "
                "fulfill their IR roles during an incident. 'Shall execute' "
                "without consequence for non-execution is aspirational, not "
                "operational. The needle moves — the organization's own rules "
                "don't hold it accountable during high-pressure incidents."
            ),
            (
                "Personnel frequently don't know their specific IR roles. "
                "Role assignments documented in the IR plan are not communicated "
                "to the individuals assigned — they discover their responsibilities "
                "when an incident is declared."
            ),
            (
                "No training requirement for IR role execution. Knowing a role "
                "exists does not prepare someone to execute it. Role-specific "
                "training that covers decision authority, escalation paths, "
                "and tool access is absent."
            ),
            (
                "Role coverage during personnel absence is undefined. Key IR "
                "roles without designated alternates create single points of "
                "failure — an incident during vacation or illness finds "
                "a critical role vacant."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define accountability: IR role non-fulfillment during a declared "
                "incident is documented in the post-incident review with root "
                "cause and remediation. Repeated non-fulfillment escalates to "
                "HR and CISO."
            ),
            (
                "Communicate roles directly: each person with an assigned IR role "
                "receives written notification of their role, responsibilities, "
                "and required actions. Role acceptance is documented annually."
            ),
            (
                "Require role-specific training: each IR role requires annual "
                "training on execution procedures, decision authority, escalation "
                "paths, and tool access. Training completion is tracked."
            ),
            (
                "Designate alternates: every critical IR role has a named primary "
                "and alternate. Coverage schedule is maintained and communicated."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "IR roles without accountability and training produce a response "
                "team that exists on paper — during actual incidents, role "
                "execution is ad hoc, delayed, and inconsistent."
            ),
            "likelihood": "High — accountability gaps in IR role execution are common and persistent.",
            "impact": "High — uncoordinated IR response extends containment time and breach scope.",
            "risk_owner_role": "CISO with HR as co-owner for personnel accountability mechanisms.",
            "acceptance_rationale_guidance": (
                "Document: how roles are communicated, what training exists, "
                "how alternates are covered, and what consequence exists for "
                "non-fulfillment. Accept only with specific compensating accountability measures."
            ),
            "review_period": "Annual review of role assignments, training completion, and alternate coverage.",
            "compensating_controls_required": [
                "Annual IR role acknowledgment signed by each assigned person.",
                "Mandatory IR training tracked to completion for all role holders.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_14", "CIS_18:chunk_124"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0024", "source_type": "core",
        "category": "incident_response",
        "source_doc": "SME_interview_20260515",
        "source_section": "IR accountability — role execution without consequence or training",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"All personnel with incident response responsibilities shall '
            "execute their assigned roles in accordance with the incident "
            'response plan when an incident is declared."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0025 ── Breach notification legal coordination (nuanced) ───────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall notify affected individuals and applicable "
            "regulatory bodies of data breaches within the timeframes "
            "required by applicable law."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.CO-02", "confidence": 0.91,
                "rationale": (
                    "RS.CO-02 requires internal and external stakeholders to be "
                    "notified of incidents consistent with response plans. "
                    "Regulatory breach notification is the primary external "
                    "stakeholder communication requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OC-03", "confidence": 0.86,
                "rationale": (
                    "GV.OC-03 requires legal and regulatory requirements to be "
                    "understood and inform risk management. Breach notification "
                    "obligations under HIPAA, GDPR, state laws, and PCI must "
                    "be known before an incident occurs."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 17.6", "confidence": 0.83,
                "rationale": (
                    "CIS 17.6 requires defining mechanisms for communicating "
                    "during incident response. Regulatory notification is a "
                    "required communication mechanism that must be pre-defined."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Legal counsel relationship for breach notification is undefined "
                "in the IR plan. When a breach is declared, who engages legal? "
                "How quickly? What is legal's role in notification decisions? "
                "Organizations with no pre-established legal coordination "
                "lose critical time establishing the relationship during an incident."
            ),
            (
                "'Applicable law' is undefined — organizations, particularly "
                "smaller ones, may not know which breach notification laws apply "
                "to their specific situation. HIPAA, state breach notification "
                "laws, GDPR, PCI DSS, and SEC rules each have different triggers, "
                "timeframes, and required content."
            ),
            (
                "Notification timeframes by jurisdiction are not documented in "
                "the IR plan. When the pressure of an active breach demands "
                "immediate decisions, the relevant timeframes must be immediately "
                "accessible — not researched under time pressure."
            ),
            (
                "No documented process for determining notification scope: "
                "which individuals are affected, which jurisdictions apply, "
                "and what data elements trigger notification in each jurisdiction."
            ),
        ],
        "remediation_suggestions": [
            (
                "Pre-establish legal counsel relationship: outside breach counsel "
                "is identified before an incident, contact information is in "
                "the IR plan, and a pre-authorization for engagement exists "
                "so the relationship can be activated immediately."
            ),
            (
                "Document applicable notification laws by data type and jurisdiction: "
                "for each type of data the organization holds, document which "
                "notification laws apply, the required timeframe, required "
                "notification content, and the regulatory body to notify."
            ),
            (
                "Create a notification decision tree: a documented process for "
                "determining whether notification is required, who is affected, "
                "and what content is required — usable under incident pressure."
            ),
            (
                "Conduct annual regulatory landscape review: notification law "
                "requirements change. Annual legal review ensures the documented "
                "obligations reflect current law."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undefined legal coordination and undocumented notification "
                "obligations create regulatory exposure during breach response — "
                "organizations miss notification deadlines because they didn't "
                "know the requirement existed or couldn't act quickly enough."
            ),
            "likelihood": "Moderate — notification deadline failures are common, particularly for multi-jurisdiction obligations.",
            "impact": "Critical — missed notification deadlines trigger regulatory penalties on top of breach consequences.",
            "risk_owner_role": "CISO, Legal Counsel, and Privacy Officer as co-owners.",
            "acceptance_rationale_guidance": (
                "Document: applicable notification laws for each data type held, "
                "legal counsel pre-engagement status, and notification decision "
                "process. Acceptance without documented applicable laws is not defensible."
            ),
            "review_period": "Annual review with legal counsel to verify notification requirements are current.",
            "compensating_controls_required": [
                "Pre-signed legal engagement authorization enabling immediate activation.",
                "Regulatory notification obligation matrix maintained and accessible in IR documentation.",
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
                "control_id": "IR-6",
                "control_name": "Incident Reporting",
                "context_note": (
                    "Here is another way to look at this: IR-6 requires reporting "
                    "incidents consistent with established criteria and to defined "
                    "authorities — providing the regulatory mapping framework "
                    "and reporting authority definitions this control lacks."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=IR-6"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_62", "CIS_18:chunk_126"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0025", "source_type": "core",
        "category": "incident_response",
        "source_doc": "SME_interview_20260515",
        "source_section": "Breach notification — legal coordination and regulatory obligation gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall notify affected individuals and applicable '
            "regulatory bodies of data breaches within the timeframes "
            'required by applicable law."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0026 ── SIEM data source coverage gap (tricky) ─────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall deploy a security information and event "
            "management (SIEM) system to collect, correlate, and analyze "
            "security events from organizational systems."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "DETECT",
                "category": "DE.CM-01", "confidence": 0.89,
                "rationale": (
                    "DE.CM-01 requires networks and network services to be "
                    "monitored. A SIEM is the primary mechanism for centralized "
                    "network and system event monitoring."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "DETECT",
                "category": "DE.AE-03", "confidence": 0.86,
                "rationale": (
                    "DE.AE-03 requires event data to be aggregated and correlated "
                    "from multiple sources. SIEM correlation is the primary "
                    "mechanism for meeting this requirement."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 8.2", "confidence": 0.84,
                "rationale": (
                    "CIS 8.2 requires collecting audit logs. SIEM serves as "
                    "the centralized log collection and correlation platform "
                    "for enterprise audit log management."
                ),
            },
        ],
        "gaps_identified": [
            (
                "SIEM visibility is bounded by its onboarded data sources. "
                "The most critical gap — confirmed repeatedly in real assessments — "
                "is that subnets and systems unknown to the SIEM deployment team "
                "are never onboarded. The SIEM reports coverage of 'all systems' "
                "based on what it knows, not what exists. Unscoped subnets "
                "generate no events and trigger no alerts — they are invisible "
                "during incidents that originate within them."
            ),
            (
                "Scanner placement and log forwarding configuration are not "
                "validated against a complete asset inventory. Without an "
                "authoritative asset inventory driving SIEM onboarding, "
                "coverage gaps are systematic and self-concealing — "
                "you don't know what you're missing."
            ),
            (
                "No coverage validation process exists. SIEM 'deployment' "
                "is declared complete without a regular audit comparing "
                "onboarded sources to the current asset inventory. "
                "Coverage gaps introduced by new system deployments are "
                "never detected."
            ),
            (
                "Log quality and completeness are not validated. A system "
                "may be 'onboarded' while forwarding incomplete logs, "
                "misconfigured log formats, or logs with critical event "
                "types disabled — providing false coverage assurance."
            ),
        ],
        "remediation_suggestions": [
            (
                "Drive SIEM onboarding from the authoritative asset inventory: "
                "every system in the inventory must have a corresponding SIEM "
                "data source or a documented exception. Coverage gaps are "
                "findings, not exclusions."
            ),
            (
                "Implement quarterly coverage audits: compare onboarded SIEM "
                "sources against current asset inventory. Gaps discovered "
                "generate remediation actions with 30-day closure targets."
            ),
            (
                "Validate log quality for each source: confirm critical event "
                "types (authentication, privilege use, network connections) "
                "are present and correctly formatted. Onboarding is not "
                "complete until log quality is validated."
            ),
            (
                "Automate new system onboarding: new systems added to the "
                "asset inventory trigger a SIEM onboarding workflow. Systems "
                "not onboarded within 30 days of deployment generate an alert."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "SIEM blind spots in unscoped subnets mean incidents originating "
                "in those areas generate no alerts, leave no evidence, and are "
                "discovered only through external notification or damage assessment."
            ),
            "likelihood": "High — incomplete SIEM coverage matching incomplete asset inventories is the norm.",
            "impact": (
                "Critical — unmonitored network segments are the preferred "
                "attacker staging ground precisely because they generate no alerts."
            ),
            "risk_owner_role": "CISO or Security Operations Center manager with asset inventory co-ownership.",
            "acceptance_rationale_guidance": (
                "Document: known unmonitored subnets or systems, why they are "
                "excluded, what compensating detective controls exist, and "
                "a coverage expansion timeline. Blanket acceptance without "
                "identifying specific gaps is not defensible."
            ),
            "review_period": "Quarterly coverage audit against asset inventory.",
            "compensating_controls_required": [
                "Network flow monitoring (NetFlow/IPFIX) on all segments as minimum coverage floor.",
                "Asset discovery scanning to identify systems not in the SIEM inventory.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "cross_domain_inferences": [
            {
                "domain": "Asset Management",
                "description": (
                    "SIEM coverage gaps are a downstream symptom of asset "
                    "inventory gaps. A SIEM can only monitor what the asset "
                    "management program knows exists. The root cause of "
                    "monitoring blind spots is an incomplete or unmaintained "
                    "asset inventory — the SIEM gap is a detection failure "
                    "caused by an identification failure."
                ),
                "frameworks": ["NIST CSF 2.0 ID.AM-01", "CIS 18 CIS 1.1"],
                "confidence": 0.76,
                "rationale": (
                    "Control text requires SIEM to collect events 'from "
                    "organizational systems' — enforcing the word 'all' "
                    "requires a complete asset inventory. The same incomplete "
                    "inventory pattern that produces segmentation gaps produces "
                    "SIEM coverage gaps by the same mechanism."
                ),
                "label": "high_confidence_inference",
            }
        ],
        "supplemental_references": [
            {
                "framework": "NIST 800-53 Rev 5",
                "control_id": "AU-12",
                "control_name": "Audit Record Generation",
                "context_note": (
                    "Here is another way to look at this: AU-12 requires "
                    "audit record generation at defined system components "
                    "for auditable events — providing the component-level "
                    "coverage requirement and audit event specification that "
                    "drives SIEM onboarding completeness."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=AU-12"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_71", "CIS_18:chunk_61"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0026", "source_type": "core",
        "category": "incident_response",
        "source_doc": "SME_interview_20260515",
        "source_section": "SIEM coverage — unscoped subnets creating monitoring blind spots",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall deploy a security information and event '
            "management (SIEM) system to collect, correlate, and analyze "
            'security events from organizational systems."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0027 ── Incident communication procedures (nuanced) ────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall maintain documented communication procedures "
            "for use during security incidents, including internal escalation "
            "and external notification paths."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.CO-03", "confidence": 0.88,
                "rationale": (
                    "RS.CO-03 requires information to be shared consistent "
                    "with response plans. Documented communication procedures "
                    "are the response plan element governing information sharing "
                    "during incidents."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 17.6", "confidence": 0.91,
                "rationale": (
                    "CIS 17.6 directly requires defining mechanisms for "
                    "communicating during incident response — exact alignment."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Communication procedures are documented but not tested. "
                "Contact lists become stale, communication channels fail "
                "under incident load, and escalation paths involve personnel "
                "who have left the organization — none discovered until "
                "a real incident."
            ),
            (
                "Out-of-band communication during a network-impacting incident "
                "is not addressed. If the incident has taken down email and "
                "internal messaging, the communication procedures requiring "
                "those channels are unusable. No alternate communication "
                "method is documented."
            ),
            (
                "External communication includes customers and media — "
                "both are high-risk without a defined approval process. "
                "Who is authorized to communicate externally? Who approves "
                "the content? Unauthorized external statements during an "
                "incident create legal and reputational risk."
            ),
            (
                "Contact information is not validated on a regular basis. "
                "Vendor support numbers, regulatory body contacts, and law "
                "enforcement liaison information becomes outdated — "
                "discovered wrong during an incident."
            ),
        ],
        "remediation_suggestions": [
            (
                "Test communication procedures annually: validate every contact "
                "number, email address, and escalation path. Assign a 'communications "
                "test owner' responsible for annual validation and updates."
            ),
            (
                "Document out-of-band communication: for each primary communication "
                "channel, document the fallback if it is unavailable. "
                "Cell phones, pre-shared emergency contact lists, and "
                "conference bridge numbers not dependent on organizational "
                "infrastructure must be included."
            ),
            (
                "Define external communication authority: only specifically "
                "authorized roles (CISO, Legal, Communications) may communicate "
                "externally during an incident. All external statements require "
                "Legal review before release."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Untested communication procedures with stale contacts and "
                "no out-of-band fallback fail silently until an incident "
                "exposes them at the worst moment."
            ),
            "likelihood": "High — communication procedure staleness is universal without active validation.",
            "impact": "High — communication failure during an incident delays response and extends damage.",
            "risk_owner_role": "CISO with Communications and Legal as co-owners for external communication.",
            "acceptance_rationale_guidance": (
                "Document: last validation date for all contacts, "
                "out-of-band communication alternatives, and external "
                "communication authorization chain."
            ),
            "review_period": "Annual contact validation. Triggered review after any organizational restructuring.",
            "compensating_controls_required": [
                "Printed emergency contact list maintained offline and updated quarterly.",
                "Pre-established conference bridge for incident response team communications.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_62", "CIS_18:chunk_126"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0027", "source_type": "core",
        "category": "incident_response",
        "source_doc": "best_practice_20260515",
        "source_section": "IR communication — stale contacts and out-of-band gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall maintain documented communication procedures '
            "for use during security incidents, including internal escalation "
            'and external notification paths."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0028 ── Containment SLA and enforcement (nuanced) ──────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Upon confirmation of a security incident, the organization shall "
            "implement containment measures within 4 hours."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.MI-01", "confidence": 0.91,
                "rationale": (
                    "RS.MI-01 requires incidents to be contained. A 4-hour "
                    "containment SLA is a specific implementation of the "
                    "containment requirement with a defined time objective."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.MA-04", "confidence": 0.79,
                "rationale": (
                    "RS.MA-04 requires incidents to be escalated as needed. "
                    "The 4-hour SLA implies escalation triggers when containment "
                    "cannot be achieved within the window."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 17.4", "confidence": 0.83,
                "rationale": (
                    "CIS 17.4 requires an incident response process. "
                    "Containment timing is a core element of that process "
                    "that must be defined and enforced."
                ),
            },
        ],
        "gaps_identified": [
            (
                "'Confirmation' is undefined — what constitutes confirmed incident "
                "status, who has authority to declare confirmation, and when "
                "the 4-hour clock starts are all absent. Organizations commonly "
                "use extended 'investigation' phases before declaring confirmation, "
                "effectively pausing the 4-hour SLA indefinitely."
            ),
            (
                "No escalation path when the 4-hour SLA is not met. 'Shall "
                "implement within 4 hours' without a consequence or escalation "
                "trigger for breach of the SLA is unenforceable. Who is notified "
                "at hour 4 if containment has not occurred?"
            ),
            (
                "Business approval requirements may extend the containment window. "
                "Containing a production system may require business owner "
                "approval — the approval process timeline is not factored "
                "into the 4-hour requirement, creating a structural conflict."
            ),
            (
                "Containment measures are not defined. 'Implement containment' "
                "without specifying what constitutes containment for different "
                "incident types (isolation, account lockout, service shutdown) "
                "results in inconsistent containment actions."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define 'confirmation': specific criteria that declare an event "
                "a confirmed incident, the role authorized to make that declaration, "
                "and the timestamp that starts the containment clock."
            ),
            (
                "Define escalation at SLA breach: at hour 4, CISO is automatically "
                "notified. At hour 8, executive leadership is notified. "
                "Escalation is automatic, not discretionary."
            ),
            (
                "Pre-authorize containment actions: for defined incident types, "
                "containment actions are pre-authorized without requiring "
                "business owner approval during the incident. Business owners "
                "are notified, not consulted."
            ),
            (
                "Define containment by incident type: each playbook specifies "
                "the containment actions for that scenario — network isolation, "
                "account lockout, service shutdown — removing ambiguity under pressure."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undefined confirmation criteria and absent SLA enforcement "
                "allow the containment window to expand indefinitely through "
                "extended investigation phases — during which attacker activity continues."
            ),
            "likelihood": "High — undefined confirmation triggers and absent SLA enforcement are common.",
            "impact": "Critical — delayed containment directly extends attacker dwell time and data exposure.",
            "risk_owner_role": "CISO with direct accountability for containment SLA compliance.",
            "acceptance_rationale_guidance": (
                "Document: how confirmation is declared, what the escalation "
                "path is at SLA breach, and what business approval conflicts "
                "exist with the 4-hour requirement."
            ),
            "review_period": "Review SLA compliance metrics quarterly from incident data.",
            "compensating_controls_required": [
                "Automated network isolation capability pre-authorized for use during declared incidents.",
                "Incident timer tooling that starts at confirmation and alerts at SLA milestones.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_64", "CIS_18:chunk_127"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0028", "source_type": "core",
        "category": "incident_response",
        "source_doc": "best_practice_20260515",
        "source_section": "Containment SLA — undefined confirmation trigger and enforcement gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Upon confirmation of a security incident, the organization shall '
            'implement containment measures within 4 hours."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0029 ── Post-incident review (straightforward) ─────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "A post-incident review shall be conducted following every "
            "confirmed security incident."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.IM-01", "confidence": 0.88,
                "rationale": (
                    "ID.IM-01 requires improvements to be identified from "
                    "evaluations. Post-incident reviews are the primary "
                    "mechanism for identifying IR program improvements."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 17.8", "confidence": 0.93,
                "rationale": (
                    "CIS 17.8 directly requires conducting post-incident reviews — "
                    "exact alignment with this control's requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.AN-08", "confidence": 0.81,
                "rationale": (
                    "RS.AN-08 requires incidents to be cataloged and tracked. "
                    "Post-incident reviews generate the catalog entries and "
                    "tracking records that make incident data actionable."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No timeline defined for post-incident review completion. "
                "'Following every incident' without a deadline means reviews "
                "are deferred when operations normalize — 30+ days after an "
                "incident, accurate recall is significantly degraded."
            ),
            (
                "Lessons learned are documented but not tracked to closure. "
                "Post-incident reviews produce findings — but the same findings "
                "appear in successive reviews because no owner and deadline "
                "are assigned to remediation actions."
            ),
            (
                "No required participants are defined. The post-incident review "
                "without required technical and business participation produces "
                "an incomplete view — the people who actually executed response "
                "may not participate in analyzing it."
            ),
            (
                "'Confirmed incident' threshold may exclude significant events. "
                "Near-misses and high-severity events that narrowly avoided "
                "incident declaration should also trigger reviews — "
                "they contain the most actionable learning at the lowest cost."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define timeline: post-incident review must be completed within "
                "15 business days of incident closure. Review report is "
                "distributed to CISO and relevant stakeholders within 5 days "
                "of completion."
            ),
            (
                "Track lessons learned to closure: each finding generates "
                "a remediation action with a named owner and deadline. "
                "Open actions are reviewed at the next review and reported "
                "to leadership quarterly."
            ),
            (
                "Define required participants: technical responders, IR team lead, "
                "affected business owner, and CISO or delegate. Optional: "
                "legal counsel for significant incidents."
            ),
            (
                "Expand scope to near-misses: significant events that did not "
                "meet incident declaration criteria but warrant review are "
                "included. Near-miss reviews are lighter-weight but still required."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Post-incident reviews without timelines and lessons-learned "
                "tracking produce documentation without improvement — "
                "the same vulnerabilities and response gaps recur."
            ),
            "likelihood": "High — lessons-learned closure tracking is absent in most IR programs.",
            "impact": "Moderate — compounding risk as unresolved gaps accumulate across incidents.",
            "risk_owner_role": "CISO with IR program management accountability.",
            "acceptance_rationale_guidance": (
                "Document: current review completion rate, average time to "
                "review completion, and open lessons-learned action item count."
            ),
            "review_period": "Quarterly review of post-incident review completion rates and open action items.",
            "compensating_controls_required": [
                "Lessons-learned register maintained and reviewed at CISO level quarterly.",
                "IR program annual maturity assessment incorporating review completion metrics.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_21", "CIS_18:chunk_128"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0029", "source_type": "core",
        "category": "incident_response",
        "source_doc": "SME_interview_20260515",
        "source_section": "Post-incident review — timeline and lessons-learned closure gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"A post-incident review shall be conducted following every '
            'confirmed security incident."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0030 ── Incident classification (straightforward) ──────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Security events shall be classified by severity level to "
            "determine appropriate response priority and escalation."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.AN-07", "confidence": 0.89,
                "rationale": (
                    "RS.AN-07 requires incidents to be categorized consistent "
                    "with response plans. Severity classification is the "
                    "primary categorization mechanism."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.MA-03", "confidence": 0.88,
                "rationale": (
                    "RS.MA-03 requires incidents to be categorized and prioritized. "
                    "Severity levels are the mechanism for operationalizing "
                    "categorization and prioritization."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 17.4", "confidence": 0.82,
                "rationale": (
                    "CIS 17.4 requires an incident response process. Classification "
                    "criteria are a core element of that process that must be "
                    "defined before incidents occur."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Severity levels and classification criteria are not defined. "
                "'Classify by severity' without severity definitions results "
                "in classification driven by individual judgment — "
                "identical events are classified differently by different responders, "
                "producing inconsistent response and escalation."
            ),
            (
                "No escalation path tied to severity levels. Classification "
                "without defined response actions per severity level is a "
                "categorization exercise, not a response trigger."
            ),
            (
                "Reclassification criteria are absent. Incidents commonly "
                "escalate in severity as investigation progresses — "
                "no process for upgrading severity mid-incident means "
                "response resources lag the actual incident scope."
            ),
            (
                "AI and LLM-specific incident types are not included in "
                "classification criteria. As AI systems are deployed, "
                "incidents involving model manipulation, data poisoning, "
                "and prompt injection require specific classification criteria."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define severity levels with criteria: P1 (critical — active "
                "breach, ransomware, executive system compromise), P2 "
                "(high — confirmed unauthorized access, data at risk), "
                "P3 (medium — suspicious activity, policy violation), "
                "P4 (low — informational, false positive). Criteria must be "
                "objective and consistently applicable."
            ),
            (
                "Define response SLAs per severity: response initiation time, "
                "escalation path, and required notifications for each severity level."
            ),
            (
                "Define reclassification process: criteria for upgrading severity "
                "mid-incident, who has authority to reclassify, and how "
                "response resources are adjusted upon reclassification."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undefined classification criteria produce inconsistent response "
                "prioritization — high-severity incidents may receive low-severity "
                "response resources based on individual classifier judgment."
            ),
            "likelihood": "High — ad hoc classification is universal without defined criteria.",
            "impact": "High — misclassified high-severity incidents receive delayed response.",
            "risk_owner_role": "CISO or IR program owner.",
            "acceptance_rationale_guidance": (
                "Document: how severity is currently determined, what response "
                "SLAs exist per severity, and a timeline to define formal criteria."
            ),
            "review_period": "Annual review of classification criteria against incident data.",
            "compensating_controls_required": [
                "Severity classification checklist accessible to all first responders.",
                "Post-incident review includes classification accuracy assessment.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_63", "CIS_18:chunk_127"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0030", "source_type": "core",
        "category": "incident_response",
        "source_doc": "best_practice_20260515",
        "source_section": "Incident classification — undefined severity criteria and escalation paths",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Security events shall be classified by severity level to '
            'determine appropriate response priority and escalation."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0031 ── Third-party IR coordination (nuanced) ─────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall coordinate incident response activities "
            "with relevant third parties, including service providers, "
            "business partners, and law enforcement when appropriate."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.MA-05", "confidence": 0.91,
                "rationale": (
                    "RS.MA-05 directly requires incidents affecting other "
                    "organizations to be coordinated with relevant third parties — "
                    "exact alignment with this control's coordination requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-09", "confidence": 0.77,
                "rationale": (
                    "GV.SC-09 requires supply chain security practices to "
                    "be integrated into security programs. Third-party IR "
                    "coordination is a supply chain IR practice."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 17.3", "confidence": 0.83,
                "rationale": (
                    "CIS 17.3 requires establishing and maintaining an enterprise "
                    "process for reporting incidents. External reporting to "
                    "service providers and law enforcement is part of that process."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Third-party contact information for IR coordination is not "
                "maintained or validated. Service provider IR contacts change — "
                "without annual validation, contacts discovered wrong during "
                "an incident require time-consuming research."
            ),
            (
                "IR coordination requirements are not included in vendor contracts. "
                "'When appropriate' law enforcement coordination without a "
                "defined escalation criteria is not operationalizable. "
                "Who decides when law enforcement involvement is appropriate, "
                "and under what authority?"
            ),
            (
                "Information sharing constraints during IR coordination are "
                "undefined. What information can be shared with which third "
                "parties, under what legal authority, and with what privacy "
                "obligations is absent — creating hesitancy that delays coordination."
            ),
            (
                "No testing of third-party IR coordination. Annual exercises "
                "rarely include external parties — the first time coordination "
                "is attempted with a service provider is during a real incident."
            ),
        ],
        "remediation_suggestions": [
            (
                "Maintain validated third-party IR contact directory: key "
                "service providers, ISACs relevant to the industry, FBI cyber "
                "division, and CISA contacts. Validate annually and after "
                "vendor account changes."
            ),
            (
                "Include IR coordination requirements in vendor contracts: "
                "notification timeline, required information to share, and "
                "cooperative investigation obligations must be contractual, "
                "not assumed."
            ),
            (
                "Define information sharing boundaries: a pre-approved information "
                "sharing framework (what can be shared, with whom, under what "
                "conditions) removes IR-time decision-making on legal constraints."
            ),
            (
                "Include third parties in exercises: annual tabletop exercises "
                "should include key service providers to validate the coordination "
                "process before it is needed."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undefined third-party coordination procedures create response "
                "delays during incidents that require external support — "
                "the most complex and highest-impact incidents."
            ),
            "likelihood": "Moderate — coordination gaps surface predictably in incidents involving shared infrastructure.",
            "impact": "High — third-party coordination failures extend incident duration and may affect downstream organizations.",
            "risk_owner_role": "CISO with Legal as co-owner for information sharing authority.",
            "acceptance_rationale_guidance": (
                "Document: validated third-party contacts, contractual IR "
                "requirements in key vendor agreements, and information "
                "sharing authority framework."
            ),
            "review_period": "Annual validation of all third-party contacts and contract IR requirements.",
            "compensating_controls_required": [
                "ISAC membership for industry-relevant threat intelligence and coordination.",
                "FBI InfraGard or equivalent law enforcement relationship pre-established.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_65", "CIS_18:chunk_126"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0031", "source_type": "core",
        "category": "incident_response",
        "source_doc": "best_practice_20260515",
        "source_section": "Third-party IR coordination — contact validation and contractual requirements",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall coordinate incident response activities '
            "with relevant third parties, including service providers, "
            'business partners, and law enforcement when appropriate."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0032 ── Evidence preservation (nuanced) ────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Digital evidence shall be collected and preserved in a "
            "forensically sound manner during security incident response."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.AN-03", "confidence": 0.88,
                "rationale": (
                    "RS.AN-03 requires forensic data collection across impacted "
                    "systems. Forensically sound preservation is the methodology "
                    "requirement for making that collection legally defensible."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.AN-06", "confidence": 0.84,
                "rationale": (
                    "RS.AN-06 requires actions during investigation to be "
                    "recorded. Chain of custody and evidence integrity documentation "
                    "satisfy this requirement."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 17.4", "confidence": 0.79,
                "rationale": (
                    "CIS 17.4 requires an incident response process. "
                    "Evidence preservation is a required process element "
                    "for incidents with litigation or regulatory implications."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No chain of custody procedures defined. Evidence collected "
                "without documented chain of custody is inadmissible in legal "
                "proceedings and cannot support regulatory investigations — "
                "making forensic collection operationally useless for its "
                "most important use cases."
            ),
            (
                "First responders are not trained in evidence preservation. "
                "The most common forensic error — modifying evidence by running "
                "the system, accessing files, or installing tools — occurs "
                "because first responders prioritize recovery over preservation. "
                "Training and procedures are absent."
            ),
            (
                "Cloud evidence preservation is not addressed. Cloud provider "
                "logs have retention policies that may delete evidence before "
                "it is collected. Cloud forensics requires different techniques "
                "and provider coordination not covered by on-premises procedures."
            ),
            (
                "Legal hold process is not integrated with IR evidence preservation. "
                "Evidence required for litigation must be placed under legal "
                "hold — a legal process that must be initiated during or "
                "immediately after the incident."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define chain of custody procedures: who collects evidence, "
                "how it is documented, how it is stored and transported, "
                "and the integrity verification method (hashing)."
            ),
            (
                "Train first responders in evidence preservation basics: "
                "preserve before you recover, document before you touch, "
                "hash before you move. Annual training integrated with IR exercises."
            ),
            (
                "Add cloud-specific evidence procedures: cloud log retention "
                "periods for each major provider in use, how to export and "
                "preserve cloud logs, and provider forensic support contacts."
            ),
            (
                "Integrate legal hold: IR escalation to Legal includes a "
                "legal hold assessment. Legal determines within 24 hours "
                "whether a hold is required and initiates it."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Forensically unsound evidence collection produces evidence "
                "that cannot support legal action, regulatory investigation, "
                "or insurance claims — eliminating key recovery mechanisms "
                "after significant incidents."
            ),
            "likelihood": "Moderate — untrained first responders routinely compromise forensic integrity.",
            "impact": "High — loss of forensic integrity can prevent legal recovery and regulatory compliance.",
            "risk_owner_role": "CISO with Legal as co-owner for legal hold integration.",
            "acceptance_rationale_guidance": (
                "Document: current evidence preservation training status, "
                "chain of custody procedure existence, and cloud forensic "
                "procedure coverage."
            ),
            "review_period": "Annual review of evidence preservation procedures and training completion.",
            "compensating_controls_required": [
                "Forensic image tools pre-installed and accessible to IR team.",
                "External forensic firm on retainer for significant incidents.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_63", "CIS_18:chunk_127"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0032", "source_type": "core",
        "category": "incident_response",
        "source_doc": "best_practice_20260515",
        "source_section": "Evidence preservation — chain of custody and cloud forensic gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Digital evidence shall be collected and preserved in a '
            'forensically sound manner during security incident response."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0033 ── IR plan scope limitation (tricky) ──────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall maintain an incident response plan "
            "that covers all organizational information systems and assets."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.MA-01", "confidence": 0.86,
                "rationale": (
                    "RS.MA-01 requires the IR plan to be executed. "
                    "Executing a plan that covers 'all systems' requires "
                    "those systems to be known and included in plan scope."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.AM-01", "confidence": 0.82,
                "rationale": (
                    "ID.AM-01 requires hardware inventories to be maintained. "
                    "IR plan scope of 'all systems' is bounded by the "
                    "completeness of the asset inventory."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 17.4", "confidence": 0.84,
                "rationale": (
                    "CIS 17.4 requires an incident response process. "
                    "The scope of that process must match the scope of "
                    "the systems the organization operates."
                ),
            },
        ],
        "gaps_identified": [
            (
                "IR plan scope is bounded by the asset inventory. 'All "
                "organizational information systems' is only as complete "
                "as the asset inventory used to define 'all.' Unknown "
                "systems — shadow IT, undocumented legacy systems, and "
                "unscoped subnets — are outside the IR plan's effective scope "
                "despite the control's intent."
            ),
            (
                "Cloud assets, SaaS applications, and third-party hosted "
                "systems are commonly excluded from IR plan scope. "
                "The plan covers on-premises infrastructure — "
                "incidents originating in cloud environments trigger "
                "response procedures that don't apply to the actual environment."
            ),
            (
                "No scope validation process exists. The IR plan is written "
                "once against the asset inventory at a point in time — "
                "new systems added, acquired, or contracted after plan "
                "development are not automatically included."
            ),
            (
                "OT, IoT, and industrial control systems are commonly excluded "
                "from IR plan scope even in organizations where they are "
                "critical assets. IR procedures for IT environments don't "
                "translate to OT environments."
            ),
        ],
        "remediation_suggestions": [
            (
                "Drive IR plan scope from the asset inventory: annually "
                "validate that IR plan scope covers all assets in the current "
                "inventory. New asset categories require plan updates before "
                "they are considered covered."
            ),
            (
                "Add cloud and SaaS-specific IR procedures: each major cloud "
                "provider and critical SaaS application requires IR procedures "
                "tailored to that environment's access, logging, and containment mechanisms."
            ),
            (
                "Establish a scope update trigger: any significant infrastructure "
                "change (cloud migration, acquisition, new system deployment) "
                "triggers an IR plan scope review within 30 days."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "An IR plan that claims full coverage but is bounded by "
                "an incomplete asset inventory provides false assurance — "
                "incidents in uncovered systems trigger improvised, uncoordinated response."
            ),
            "likelihood": "High — IR plan scope gaps matching asset inventory gaps are common.",
            "impact": "High — improvised response to incidents in uncovered systems extends breach duration.",
            "risk_owner_role": "CISO with asset management program ownership.",
            "acceptance_rationale_guidance": (
                "Document: known scope exclusions (cloud, OT, specific SaaS), "
                "rationale for each exclusion, and a plan expansion timeline."
            ),
            "review_period": "Annual IR plan scope review against current asset inventory.",
            "compensating_controls_required": [
                "Asset discovery tool covering all network segments to identify inventory gaps.",
                "IR plan scope exclusion register maintained and reviewed quarterly.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "cross_domain_inferences": [
            {
                "domain": "Asset Management",
                "description": (
                    "IR plan scope gaps are structurally caused by asset "
                    "inventory gaps. The same unknown subnets and undocumented "
                    "systems that evade SIEM monitoring also evade IR plan "
                    "coverage — the root cause is asset management, "
                    "not incident response planning."
                ),
                "frameworks": ["NIST CSF 2.0 ID.AM-07", "CIS 18 CIS 1.1"],
                "confidence": 0.74,
                "rationale": (
                    "Control text uses 'all organizational information systems' — "
                    "enforcement of 'all' requires an authoritative and complete "
                    "asset inventory. The absence of a scope validation process "
                    "tied to the asset inventory is the specific gap that "
                    "produces systematically incomplete IR plan coverage."
                ),
                "label": "high_confidence_inference",
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_55", "CIS_18:chunk_124"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0033", "source_type": "core",
        "category": "incident_response",
        "source_doc": "SME_interview_20260515",
        "source_section": "IR plan scope — asset-inventory-bounded coverage gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall maintain an incident response plan '
            'that covers all organizational information systems and assets."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0034 ── IR team designation and readiness (straightforward) ────────────
EXAMPLES.append((
    {
        "control_text": (
            "A designated incident response team shall be maintained "
            "with defined roles, responsibilities, and required skills."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RR-01", "confidence": 0.84,
                "rationale": (
                    "GV.RR-01 requires organizational roles to be established "
                    "and aligned with cybersecurity responsibilities. "
                    "IR team designation with defined roles directly implements "
                    "this requirement for incident response."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 17.1", "confidence": 0.92,
                "rationale": (
                    "CIS 17.1 directly requires designating personnel to manage "
                    "incident handling — exact alignment with this control."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 17.5", "confidence": 0.87,
                "rationale": (
                    "CIS 17.5 requires assigning key roles and responsibilities — "
                    "the skills and responsibility definition element of this control."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Team members don't know they are on the IR team. Role "
                "assignments documented in the IR plan are not communicated — "
                "personnel discover their IR responsibilities when an incident "
                "is declared. Preparation is impossible without awareness."
            ),
            (
                "'Required skills' are defined but not assessed or trained. "
                "Skills listed in role descriptions are aspirational — "
                "no process verifies that team members possess those skills "
                "or develops them if absent."
            ),
            (
                "IR team composition doesn't reflect current organizational "
                "structure. Teams change — the IR team roster in the plan "
                "frequently includes personnel who have left the organization "
                "or changed roles."
            ),
            (
                "No on-call rotation or availability requirement defined. "
                "An IR team that is unavailable during off-hours incidents "
                "is not a functional IR capability."
            ),
        ],
        "remediation_suggestions": [
            (
                "Formally communicate IR team membership: each team member "
                "receives written notification of their role, responsibilities, "
                "and required availability. Acknowledgment is documented annually."
            ),
            (
                "Assess and develop required skills: annual skills assessment "
                "for each IR role, with training plans for gaps. New team "
                "members complete role-specific IR training within 30 days "
                "of assignment."
            ),
            (
                "Annual team roster review: IR team roster is reviewed against "
                "current organizational structure. Changes trigger immediate "
                "role reassignment and communication."
            ),
            (
                "Define availability requirements: on-call rotation for "
                "critical IR roles with defined response time SLAs for "
                "off-hours incidents."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "An IR team whose members don't know their roles and haven't "
                "developed required skills is a nominal IR team — "
                "it exists in documentation but not in functional capability."
            ),
            "likelihood": "High — role awareness gaps and stale rosters are common in IR programs.",
            "impact": "High — functional IR team gaps produce delayed, uncoordinated response.",
            "risk_owner_role": "CISO with HR as co-owner for role communication and skills development.",
            "acceptance_rationale_guidance": (
                "Document: current team roster currency, role communication "
                "status, skills assessment completion, and on-call coverage."
            ),
            "review_period": "Annual roster review and skills assessment. Triggered by organizational changes.",
            "compensating_controls_required": [
                "External IR firm on retainer to supplement internal team during significant incidents.",
                "Annual IR training requirement tracked to completion for all team members.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_14", "CIS_18:chunk_124"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0034", "source_type": "core",
        "category": "incident_response",
        "source_doc": "best_practice_20260515",
        "source_section": "IR team — awareness, skills, and roster currency gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"A designated incident response team shall be maintained '
            'with defined roles, responsibilities, and required skills."'
        ),
        "assistant_content": "populated by writer",
    },
))


# ── BATCH RUNNER ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\nControlSense — Writing batch_core_003_incident_response")
    print(f"{'─' * 56}")
    success = 0
    for analysis_dict, metadata_dict in EXAMPLES:
        if validate_and_write(analysis_dict, metadata_dict):
            success += 1
    print(f"{'─' * 56}")
    print(f"Written: {success} / {len(EXAMPLES)}")
    print(f"\nRun python3 training/writer.py to verify total count.")
