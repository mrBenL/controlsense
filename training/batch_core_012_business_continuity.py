"""
ControlSense — Core Training Batch 012
Category: Business Continuity
Examples: cs-0154 through cs-0168
Run: python3 training/batch_core_012_business_continuity.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from training.writer import validate_and_write

EXAMPLES = []

# ── cs-0154 ── BCP not tested (nuanced) ───────────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall test its business continuity plan "
            "annually through tabletop exercises or operational tests "
            "to validate plan effectiveness."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.RP-01", "confidence": 0.88,
                "rationale": (
                    "RC.RP-01 requires the recovery portion of the incident "
                    "response plan to be executed. BCP testing validates "
                    "that recovery procedures can actually be executed — "
                    "an untested BCP is an unvalidated recovery capability."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 11.5", "confidence": 0.85,
                "rationale": (
                    "CIS 11.5 directly requires testing data recovery — "
                    "the core operational validation of BCP recovery capability."
                ),
            },
        ],
        "gaps_identified": [
            (
                "BCP testing follows the same pattern as IR tabletop failures: "
                "the plan exists, the annual test is scheduled, "
                "but the test is conducted in a controlled setting with "
                "guidance toward successful outcomes rather than genuine "
                "scenario pressure. Plans that work in a guided tabletop "
                "don't always work in an actual disruption — "
                "the difference is discovered during the disruption."
            ),
            (
                "Recovery time objectives are not validated by testing. "
                "A BCP that specifies 4-hour RTO for a critical system "
                "has never been tested against that objective. "
                "The RTO is the design target; actual recovery time "
                "under realistic conditions may be significantly longer. "
                "Organizations discover the gap during an incident."
            ),
            (
                "The same scenarios are tested year after year. "
                "A BCP test that rehearses the same datacenter failure "
                "scenario annually never tests ransomware recovery, "
                "cloud service outage, key personnel unavailability, "
                "or supply chain disruption — gaps in the plan for "
                "non-rehearsed scenarios are never discovered."
            ),
            (
                "Test results and identified gaps are not acted on. "
                "The same pattern as IR post-incident review: BCP tests "
                "produce findings; those findings are documented; "
                "they reappear in the next year's test because "
                "no one tracked them to closure."
            ),
        ],
        "remediation_suggestions": [
            (
                "Test recovery objectives, not just processes: BCP tests "
                "include time measurements against RTO/RPO objectives. "
                "Testing stops when the objective is either met or "
                "clearly exceeded — providing actionable data on "
                "recovery capability."
            ),
            (
                "Rotate test scenarios: annual tests use different scenarios. "
                "Over a three-year cycle: infrastructure failure, "
                "ransomware/cyber incident, and personnel continuity. "
                "Each scenario tests different plan components."
            ),
            (
                "Track test findings to closure: BCP test findings generate "
                "remediation actions with owners and deadlines. "
                "Open items from the prior year are reviewed at the "
                "current year's test."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Untested BCPs represent assumed recovery capability — "
                "the plan may describe recovery procedures that don't "
                "achieve the stated RTOs, involve dependencies that no "
                "longer exist, or rely on resources that aren't available."
            ),
            "likelihood": "High — BCP testing gaps parallel IR tabletop gaps across organizations.",
            "impact": "Critical — extended outage when BCP fails during actual incident.",
            "risk_owner_role": "CISO and Business Continuity program owner as co-owners.",
            "acceptance_rationale_guidance": (
                "Document: testing frequency, scenario rotation, RTO/RPO "
                "validation approach, and finding closure rate."
            ),
            "review_period": "Annual test. Post-incident review after any actual BC activation.",
            "compensating_controls_required": [
                "Component-level testing (backup restoration, failover) as continuous validation between full BC tests.",
                "Vendor-supported recovery testing for critical third-party dependencies.",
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
                "control_id": "CP-4",
                "control_name": "Contingency Plan Testing",
                "context_note": (
                    "Here is another way to look at this: CP-4 requires "
                    "testing the contingency plan using defined tests to "
                    "determine effectiveness — providing the testing frequency, "
                    "type, and documentation requirements this control lacks."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=CP-4"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_87", "CIS_18:chunk_84"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0154", "source_type": "core",
        "category": "business_continuity",
        "source_doc": "SME_interview_20260515",
        "source_section": "BCP testing — guided tabletops without RTO validation and recycled scenarios",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall test its business continuity plan '
            "annually through tabletop exercises or operational tests "
            'to validate plan effectiveness."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0155 ── RTO/RPO not defined per system (nuanced) ───────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Recovery time objectives (RTO) and recovery point objectives "
            "(RPO) shall be defined for all critical business systems "
            "based on business impact assessment."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OC-04", "confidence": 0.84,
                "rationale": (
                    "GV.OC-04 requires critical objectives, capabilities, "
                    "and services that stakeholders depend on to be communicated. "
                    "RTO/RPO definitions are the operationalization of those "
                    "critical service continuity expectations."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.RP-04", "confidence": 0.85,
                "rationale": (
                    "RC.RP-04 requires critical mission functions and "
                    "cybersecurity continuity to be in place. Defined RTO/RPO "
                    "objectives are the measurable targets that recovery "
                    "procedures must achieve."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 11.1", "confidence": 0.81,
                "rationale": (
                    "CIS 11.1 requires establishing and maintaining a data "
                    "recovery process. RTO/RPO definitions are required "
                    "inputs to a recovery process — the process cannot "
                    "be validated without defined objectives."
                ),
            },
        ],
        "gaps_identified": [
            (
                "RTO/RPO are defined at the organizational level but not "
                "per system. 'Our RTO is 4 hours' applies to the organization "
                "as a whole — but the payment processing system, email, "
                "and the internal HR portal have very different business "
                "impact profiles. A 4-hour RTO may be too aggressive "
                "for some systems and far too conservative for others, "
                "misallocating recovery investment."
            ),
            (
                "RTO/RPO definitions are not grounded in business impact "
                "analysis. Organizations define RTO/RPO targets without "
                "first measuring what the business impact of downtime "
                "actually is — at what point does downtime begin to cost "
                "significantly, and what data age is acceptable at recovery? "
                "Targets derived without BIA are typically arbitrary."
            ),
            (
                "Technical recovery capabilities are not validated against "
                "defined RTO/RPO. A system with a 2-hour RTO backed by "
                "nightly backup restores that take 8 hours has an aspirational "
                "objective — not an achievable one. The mismatch between "
                "RTO/RPO objectives and the technical recovery capability "
                "is not validated until an actual recovery is attempted."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define RTO/RPO per critical system, grounded in BIA: "
                "for each system, document the business impact of downtime "
                "at 1 hour, 4 hours, 24 hours, and beyond — and the "
                "maximum acceptable data age at recovery. RTO/RPO objectives "
                "are derived from the impact analysis."
            ),
            (
                "Validate technical recovery capability against objectives: "
                "for each critical system, test that the technical recovery "
                "mechanism achieves the defined RTO/RPO. Where capability "
                "falls short of objective, either improve the capability "
                "or formally revise the objective."
            ),
            (
                "Tier systems by recovery priority: the BIA determines "
                "which systems are tier 1 (recover first, most aggressive "
                "RTO/RPO), tier 2, and tier 3. Recovery sequencing is "
                "driven by business impact, not technical convenience."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undefined or unvalidated RTO/RPO means the organization "
                "cannot predict recovery time during an incident — "
                "and recovery planning may be entirely misaligned with "
                "business recovery requirements."
            ),
            "likelihood": "High — system-level RTO/RPO without BIA validation is common.",
            "impact": "Critical — recovery mismatch with business requirements extends incident impact.",
            "risk_owner_role": "CISO and Business Continuity program owner with business unit input.",
            "acceptance_rationale_guidance": (
                "Document: BIA status, system-level RTO/RPO definitions, "
                "and capability validation results."
            ),
            "review_period": "Annual BIA review. Triggered by significant system changes.",
            "compensating_controls_required": [
                "Recovery capability testing for all tier-1 systems annually.",
                "Business impact data for organizational insurance and risk management.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_87", "CIS_18:chunk_82"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0155", "source_type": "core",
        "category": "business_continuity",
        "source_doc": "best_practice_20260515",
        "source_section": "RTO/RPO — organizational-level without BIA, unvalidated against technical capability",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Recovery time objectives (RTO) and recovery point objectives '
            "(RPO) shall be defined for all critical business systems "
            'based on business impact assessment."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0156 ── BCP not updated after infrastructure changes (nuanced) ──────────
EXAMPLES.append((
    {
        "control_text": (
            "The business continuity plan shall be reviewed and updated "
            "when significant changes occur to critical systems, "
            "infrastructure, or key personnel."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.RP-01", "confidence": 0.83,
                "rationale": (
                    "RC.RP-01 requires recovery procedures to be executable. "
                    "A BCP that references infrastructure, systems, or "
                    "personnel that have changed since the plan was written "
                    "is not executable — update triggers maintain executability."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 11.1", "confidence": 0.82,
                "rationale": (
                    "CIS 11.1 requires establishing and maintaining a data "
                    "recovery process. 'Maintaining' requires keeping "
                    "recovery processes current with the systems they protect."
                ),
            },
        ],
        "gaps_identified": [
            (
                "BCP references systems and infrastructure that no longer "
                "exist. Migration to cloud, decommissioning of data centers, "
                "consolidation of applications, and infrastructure changes "
                "make BCP procedures technically incorrect — recovery "
                "procedures for an on-premises datacenter that was "
                "migrated three years ago don't help during a cloud outage."
            ),
            (
                "No trigger from change management to BCP review. "
                "Significant infrastructure changes go through the CAB; "
                "the BCP review is not in the CAB process. Changes that "
                "affect recovery procedures don't automatically trigger "
                "a BCP update — they're discovered when the plan is "
                "exercised against the current environment."
            ),
            (
                "Key personnel changes aren't reflected in the BCP. "
                "Recovery procedures that require specific named individuals "
                "become unexecutable when those individuals leave. "
                "Recovery contact lists referencing departed employees "
                "are discovered during actual incidents."
            ),
        ],
        "remediation_suggestions": [
            (
                "Integrate BCP review into significant change management: "
                "changes to systems or infrastructure classified as "
                "BCP-relevant trigger a BCP review within 30 days. "
                "BCP-relevance is defined in the change management process."
            ),
            (
                "Integrate personnel changes: offboarding of personnel "
                "with BCP roles triggers immediate BCP review and "
                "role reassignment. HR offboarding checklist includes "
                "BCP role transition."
            ),
            (
                "Annual BCP currency review: independent of triggered "
                "updates, the BCP is reviewed annually against the current "
                "asset inventory and organizational chart to identify "
                "stale references."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "BCPs that reference decommissioned systems and departed "
                "personnel are plans that cannot be executed in an actual "
                "disruption — the plan may increase rather than reduce recovery time."
            ),
            "likelihood": "High — BCP update triggers for infrastructure changes are absent in most organizations.",
            "impact": "High — executing an outdated BCP during an actual incident delays recovery.",
            "risk_owner_role": "Business Continuity program owner with Change Management process owner.",
            "acceptance_rationale_guidance": (
                "Document: last BCP review date, change management trigger "
                "process, and personnel transition procedure."
            ),
            "review_period": "Annual full review. Event-triggered reviews within 30 days.",
            "compensating_controls_required": [
                "BCP contact list validated quarterly regardless of change triggers.",
                "BCP version includes a 'current as of' date on each recovery procedure.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_87", "CIS_18:chunk_82"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0156", "source_type": "core",
        "category": "business_continuity",
        "source_doc": "best_practice_20260515",
        "source_section": "BCP currency — stale infrastructure references and no change management trigger",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The business continuity plan shall be reviewed and updated '
            "when significant changes occur to critical systems, "
            'infrastructure, or key personnel."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0157 ── Key person dependency (nuanced) ────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Critical recovery procedures shall not be dependent on "
            "a single individual, and backup personnel shall be "
            "identified and trained for all critical recovery roles."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.RP-04", "confidence": 0.83,
                "rationale": (
                    "RC.RP-04 requires critical mission functions and "
                    "continuity to be in place. Single-person dependencies "
                    "in recovery functions are single points of failure "
                    "in the continuity capability."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RR-01", "confidence": 0.77,
                "rationale": (
                    "GV.RR-01 requires organizational roles to be aligned "
                    "with cybersecurity responsibilities. Recovery roles "
                    "without backup personnel are governance gaps — "
                    "the role exists without continuity coverage."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Critical recovery procedures require the one person who "
                "knows how to execute them. The database administrator "
                "who knows the recovery sequence, the network engineer "
                "who knows the failover configuration, and the backup "
                "administrator who knows the restoration process are "
                "each single points of failure. When that person is "
                "unavailable during an incident — through illness, "
                "vacation, or the incident itself affecting them — "
                "the recovery is delayed or improvised."
            ),
            (
                "Backup personnel are identified but not trained. "
                "A BCP that lists a backup for each critical role "
                "without ensuring those backups have practiced the "
                "procedures is a documented fiction. Backup personnel "
                "need to execute recovery procedures, not just be available."
            ),
            (
                "Tribal knowledge is not documented. Recovery procedures "
                "that rely on an individual's undocumented knowledge "
                "cannot be executed by a backup regardless of training. "
                "Undocumented procedures are the highest-risk key person "
                "dependency."
            ),
        ],
        "remediation_suggestions": [
            (
                "Document all recovery procedures at the step level: "
                "recovery procedures are sufficiently detailed that "
                "a trained but non-specialist employee can execute them. "
                "The goal is for the primary person to be absent and "
                "recovery to still succeed."
            ),
            (
                "Cross-train backup personnel: each critical recovery role "
                "has a named backup who has actually executed the recovery "
                "procedure in a test environment. Cross-training is "
                "documented and refreshed annually."
            ),
            (
                "Identify and eliminate tribal knowledge: annual BCP review "
                "includes a tribal knowledge assessment — which procedures "
                "rely on undocumented individual expertise. Those procedures "
                "are documented as a remediation priority."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Key person dependencies in critical recovery roles "
                "create scenarios where the person most needed in an incident "
                "is also the most likely to be unavailable — "
                "they were involved in the incident itself."
            ),
            "likelihood": "High — key person dependencies in recovery roles are near-universal in organizations that don't actively manage them.",
            "impact": "Critical — single-person recovery dependencies during major incidents extend recovery time significantly.",
            "risk_owner_role": "Business Continuity program owner with HR.",
            "acceptance_rationale_guidance": (
                "Document: key person dependency inventory, procedure "
                "documentation status, and backup training completion."
            ),
            "review_period": "Annual backup training validation. Triggered by personnel changes.",
            "compensating_controls_required": [
                "Procedure documentation review before any key recovery role holder takes extended leave.",
                "Vendor support contracts as supplementary recovery resource for critical systems.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_87", "NIST_CSF_2.0:chunk_13"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0157", "source_type": "core",
        "category": "business_continuity",
        "source_doc": "best_practice_20260515",
        "source_section": "Key person dependency — single points of failure in recovery roles",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Critical recovery procedures shall not be dependent on '
            "a single individual, and backup personnel shall be "
            'identified and trained for all critical recovery roles."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0158 ── Business impact analysis absent (nuanced) ──────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "A business impact analysis shall be conducted to identify "
            "critical business processes, their dependencies, and the "
            "potential impact of disruption."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OC-04", "confidence": 0.85,
                "rationale": (
                    "GV.OC-04 requires critical objectives, capabilities, "
                    "and services that stakeholders depend on to be communicated. "
                    "BIA is the process for identifying those critical "
                    "dependencies — it's the foundation of BC planning."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.RP-04", "confidence": 0.82,
                "rationale": (
                    "RC.RP-04 requires critical mission functions and "
                    "cybersecurity continuity to be in place. BIA defines "
                    "what 'critical' means — without BIA, recovery prioritization "
                    "is based on assumption."
                ),
            },
        ],
        "gaps_identified": [
            (
                "BCP exists without a BIA. Recovery priorities are assumed "
                "rather than derived from business impact data. "
                "The IT team determines which systems to recover first "
                "based on technical dependencies and available tooling — "
                "not based on which processes generate the most revenue, "
                "serve the most customers, or have the highest compliance obligations."
            ),
            (
                "Business unit input is absent from BC planning. "
                "A BCP developed by IT without business unit participation "
                "reflects IT's priorities, not business priorities. "
                "The most impactful business process may not be the "
                "most technically complex — but without BIA data, "
                "the distinction isn't made."
            ),
            (
                "Dependencies between business processes are not mapped. "
                "A BIA that identifies critical processes without mapping "
                "their upstream and downstream dependencies misses "
                "cascading failure scenarios. Recovering the primary "
                "system doesn't help if it depends on an unrecovered system."
            ),
        ],
        "remediation_suggestions": [
            (
                "Conduct a BIA with business unit participation: "
                "each business unit identifies their critical processes, "
                "the revenue/compliance/customer impact of disruption "
                "at defined intervals (1 hour, 4 hours, 24 hours, 72 hours), "
                "and the maximum data age acceptable at recovery."
            ),
            (
                "Map process dependencies: for each critical process, "
                "document the systems, data, personnel, and external services "
                "it depends on. Dependencies are reflected in recovery sequencing."
            ),
            (
                "Use BIA outputs to drive RTO/RPO and recovery sequencing: "
                "BIA findings directly determine tier-1/2/3 classification "
                "and RTO/RPO objectives per system."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "BCP without BIA produces recovery plans that may restore "
                "the wrong systems first, allocate recovery resources "
                "incorrectly, and miss cascading dependencies — extending "
                "actual business disruption."
            ),
            "likelihood": "High — BIA-driven BCP planning is common only in mature BC programs.",
            "impact": "High — incorrect recovery prioritization extends business impact duration.",
            "risk_owner_role": "Business Continuity program owner with business unit leaders.",
            "acceptance_rationale_guidance": (
                "Document: BIA completion status, business unit participation, "
                "and dependency mapping coverage."
            ),
            "review_period": "Annual BIA review or when significant business process changes occur.",
            "compensating_controls_required": [
                "Interim recovery prioritization based on executive business priority input.",
                "Business unit validation of current recovery sequencing.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_14", "NIST_CSF_2.0:chunk_87"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0158", "source_type": "core",
        "category": "business_continuity",
        "source_doc": "best_practice_20260515",
        "source_section": "BIA — absent or IT-only without business unit input and dependency mapping",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"A business impact analysis shall be conducted to identify '
            "critical business processes, their dependencies, and the "
            'potential impact of disruption."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0159 ── Ransomware-specific recovery gap (nuanced) ─────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Business continuity and disaster recovery plans shall "
            "include procedures for recovering from ransomware attacks, "
            "including isolated backup restoration and clean rebuild."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.RP-01", "confidence": 0.89,
                "rationale": (
                    "RC.RP-01 requires recovery procedures to be executed. "
                    "Ransomware recovery has specific procedural requirements "
                    "that differ from standard disaster recovery — "
                    "backup isolation, malware removal, and clean rebuild "
                    "are not covered by generic recovery procedures."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 11.4", "confidence": 0.87,
                "rationale": (
                    "CIS 11.4 requires maintaining an isolated instance "
                    "of recovery data — directly addressing the ransomware "
                    "recovery requirement for backup isolation. "
                    "Backups reachable by the ransomware are not isolated recovery data."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Generic BCP/DR procedures don't address ransomware-specific "
                "recovery requirements. Standard DR assumes a failed system "
                "is restored from backup — for ransomware, the backup may "
                "also be encrypted, the malware may persist after restoration, "
                "and recovery may require clean rebuilding from known-good images "
                "rather than restoring encrypted files. Generic DR procedures "
                "applied to ransomware produce reinfection."
            ),
            (
                "Backup isolation is not verified. Backups accessible from "
                "the same network segment as production systems can be "
                "encrypted by ransomware before backup procedures are "
                "initiated. The 'backups exist' fact provides no assurance "
                "if those backups are in the same blast radius as the "
                "infected systems."
            ),
            (
                "Recovery time from ransomware vs. hardware failure is "
                "significantly different — BCPs with hardware-failure RTOs "
                "are not valid for ransomware scenarios. Full environment "
                "rebuild from clean images takes much longer than restoring "
                "from backup. The RTO reality for ransomware is rarely "
                "accounted for in BC planning."
            ),
        ],
        "remediation_suggestions": [
            (
                "Develop a ransomware-specific recovery playbook: steps for "
                "containing the spread, identifying the scope of encryption, "
                "locating and validating isolated backups, determining "
                "whether to restore vs. rebuild, executing restoration "
                "in isolation, and validating clean state before reconnecting "
                "to production networks."
            ),
            (
                "Test and validate backup isolation: isolated backups are "
                "verified to be unreachable from production network segments. "
                "Air-gapped or immutable backup copies are tested for "
                "restorability annually."
            ),
            (
                "Define a ransomware-specific RTO: the BCP includes a "
                "ransomware scenario with a realistic RTO based on the "
                "actual time required for clean rebuild — not the hardware "
                "failure RTO."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Standard DR procedures applied to ransomware incidents "
                "can result in restoring malware-infected systems or "
                "discovering that backups are also encrypted — "
                "invalidating the entire recovery assumption."
            ),
            "likelihood": "High — ransomware is the dominant enterprise cyber disruption scenario.",
            "impact": "Critical — ransomware without isolated backups and specific recovery procedures can result in weeks of downtime.",
            "risk_owner_role": "CISO and Business Continuity program owner as co-owners.",
            "acceptance_rationale_guidance": (
                "Document: backup isolation validation, ransomware playbook "
                "status, and ransomware-specific RTO."
            ),
            "review_period": "Annual ransomware recovery test. Backup isolation verified quarterly.",
            "compensating_controls_required": [
                "Immutable backup copies (WORM storage or air-gapped) for all critical systems.",
                "Ransomware tabletop exercise including recovery procedure validation.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_87", "CIS_18:chunk_85"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0159", "source_type": "core",
        "category": "business_continuity",
        "source_doc": "best_practice_20260515",
        "source_section": "Ransomware recovery — generic DR procedures without backup isolation and clean rebuild",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Business continuity and disaster recovery plans shall '
            "include procedures for recovering from ransomware attacks, "
            'including isolated backup restoration and clean rebuild."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0160 ── BC communication plan during outage (nuanced) ──────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The business continuity plan shall include a communication "
            "plan for use during service disruptions, covering internal "
            "stakeholders, customers, and regulators."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.CO-03", "confidence": 0.86,
                "rationale": (
                    "RC.CO-03 requires recovery activities to be communicated "
                    "to internal and external stakeholders. A BC communication "
                    "plan operationalizes this requirement for the specific "
                    "conditions of a service disruption."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.CO-02", "confidence": 0.80,
                "rationale": (
                    "RS.CO-02 requires stakeholders to be notified of incidents. "
                    "Service disruptions are incidents requiring stakeholder "
                    "communication — the BC communication plan provides "
                    "the disruption-specific communication procedures."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No communication plan for service disruptions beyond the "
                "immediate technical response team. When a major service "
                "outage occurs, internal stakeholders learn of it through "
                "informal channels; customers discover it when their service "
                "doesn't work; regulators may be notified days later "
                "or not at all. The absence of a communication plan "
                "produces inconsistent, delayed, and sometimes contradictory "
                "communication at the worst possible time."
            ),
            (
                "Communication channels assume the disrupted service is "
                "operational. A communication plan that relies on email "
                "is unusable during an email server outage. "
                "Out-of-band communication channels for disruption scenarios "
                "are absent."
            ),
            (
                "Regulatory notification obligations during disruptions "
                "are not addressed. Some disruptions trigger regulatory "
                "notification requirements (SLA breach notifications, "
                "material service disruption reports for financial services, "
                "HIPAA-reportable outages affecting patient access to records). "
                "Without a communication plan that includes regulatory "
                "obligations, these notifications are delayed or missed."
            ),
        ],
        "remediation_suggestions": [
            (
                "Develop a BC communication plan with defined stakeholder "
                "categories, notification timelines, message templates, "
                "and authorized communicators for each disruption severity tier."
            ),
            (
                "Define out-of-band communication channels: communication "
                "procedures that don't depend on the potentially-disrupted "
                "service. Cell phones, personal email for key contacts, "
                "status page, and pre-defined conference bridges."
            ),
            (
                "Include regulatory notification obligations: for each "
                "critical system, document the regulatory notification "
                "requirement if that system experiences a defined level "
                "of disruption. Legal counsel validates the regulatory "
                "notification section annually."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Disruptions without a communication plan produce stakeholder "
                "confusion, delayed notification, and missed regulatory "
                "obligations — compounding the disruption's impact."
            ),
            "likelihood": "High — BC-specific communication plans are commonly absent.",
            "impact": "High — regulatory notification failures and customer communication failures during disruptions.",
            "risk_owner_role": "CISO with Legal and Communications.",
            "acceptance_rationale_guidance": (
                "Document: communication plan scope, out-of-band channels, "
                "and regulatory notification obligations."
            ),
            "review_period": "Annual communication plan test. Legal review of regulatory obligations.",
            "compensating_controls_required": [
                "Status page configured before incidents for customer communication.",
                "Pre-drafted communication templates for common disruption scenarios.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_92", "NIST_CSF_2.0:chunk_62"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0160", "source_type": "core",
        "category": "business_continuity",
        "source_doc": "best_practice_20260515",
        "source_section": "BC communication — absent plan and missed regulatory notification obligations",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The business continuity plan shall include a communication '
            "plan for use during service disruptions, covering internal "
            'stakeholders, customers, and regulators."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0161 ── Cloud BC considerations (nuanced) ──────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Business continuity plans shall address the recovery of "
            "cloud-hosted services, including responsibilities under "
            "the cloud shared responsibility model."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.RP-01", "confidence": 0.84,
                "rationale": (
                    "RC.RP-01 requires recovery procedures to be executed. "
                    "Cloud-specific recovery requires different procedures "
                    "than on-premises recovery — the shared responsibility "
                    "model changes what the organization is responsible for."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-05", "confidence": 0.78,
                "rationale": (
                    "GV.SC-05 requires cybersecurity requirements in supplier "
                    "agreements. Cloud provider continuity obligations — "
                    "uptime SLAs, availability zones, backup responsibilities — "
                    "are a supplier agreement element affecting BC planning."
                ),
            },
        ],
        "gaps_identified": [
            (
                "BCPs written for on-premises environments are applied "
                "to cloud-hosted systems without adaptation. Recovery "
                "procedures for 'restore from tape' and 'activate DR "
                "datacenter' don't translate to cloud recovery — "
                "cloud recovery may involve enabling a standby region, "
                "restoring from cloud-native snapshots, or waiting for "
                "the cloud provider to restore service."
            ),
            (
                "Cloud provider BC responsibilities vs. customer "
                "responsibilities are not understood or documented. "
                "Organizations assume cloud providers handle continuity "
                "for their workloads — but cloud providers are responsible "
                "for infrastructure availability, not for customer "
                "workload recovery. Customer data backup, workload "
                "failover, and recovery configuration are customer responsibilities."
            ),
            (
                "Multi-cloud or hybrid dependencies create recovery "
                "complexity not addressed in single-environment BCPs. "
                "An on-premises system that depends on a SaaS service "
                "for authentication cannot recover in isolation — "
                "the dependency creates a recovery ordering requirement "
                "not reflected in the BCP."
            ),
        ],
        "remediation_suggestions": [
            (
                "Document cloud-specific recovery procedures: for each "
                "major cloud environment, document the recovery procedure "
                "specific to that platform — region failover, snapshot "
                "restoration, infrastructure-as-code redeployment, "
                "and configuration recovery."
            ),
            (
                "Document shared responsibility for BC per cloud service: "
                "for each cloud service, explicitly document what the "
                "provider is responsible for and what the customer is "
                "responsible for in a disruption scenario."
            ),
            (
                "Map cross-environment dependencies: the BCP includes "
                "a dependency map showing which on-premises systems "
                "depend on cloud services and vice versa. Recovery "
                "sequencing reflects those dependencies."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "On-premises BCPs applied to cloud environments are "
                "operationally incorrect — recovery procedures don't "
                "match the technical recovery mechanisms available in "
                "cloud environments."
            ),
            "likelihood": "High — cloud-specific BC gaps are common in organizations that have migrated without updating BCPs.",
            "impact": "High — incorrect recovery procedures applied during cloud outage extend downtime.",
            "risk_owner_role": "Business Continuity program owner with cloud platform engineering.",
            "acceptance_rationale_guidance": (
                "Document: cloud service inventory, cloud-specific recovery "
                "procedures, and shared responsibility documentation."
            ),
            "review_period": "Annual cloud BC review. Triggered by significant cloud architecture changes.",
            "compensating_controls_required": [
                "Cloud-native backup and snapshot validation quarterly.",
                "Multi-region deployment for tier-1 cloud workloads.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_87", "NIST_CSF_2.0:chunk_15"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0161", "source_type": "core",
        "category": "business_continuity",
        "source_doc": "best_practice_20260515",
        "source_section": "Cloud BC — on-premises procedures applied to cloud, shared responsibility gap",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Business continuity plans shall address the recovery of '
            "cloud-hosted services, including responsibilities under "
            'the cloud shared responsibility model."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0162 ── Vendor BC requirements (nuanced) ───────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Critical third-party vendors shall be required to maintain "
            "business continuity capabilities aligned with the "
            "organization's recovery objectives."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-05", "confidence": 0.85,
                "rationale": (
                    "GV.SC-05 requires cybersecurity requirements in supplier "
                    "agreements. BC capabilities are a cybersecurity requirement "
                    "for critical vendors — without BC capability alignment, "
                    "the organization's recovery depends on vendor recovery."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.RP-04", "confidence": 0.80,
                "rationale": (
                    "RC.RP-04 requires critical mission functions and continuity "
                    "to be in place. For processes that depend on vendor "
                    "services, vendor continuity capability is a required "
                    "element of the organization's continuity posture."
                ),
            },
        ],
        "gaps_identified": [
            (
                "The organization's BCP assumes vendor services are available "
                "during a disruption. Recovery procedures that depend on "
                "SaaS services, cloud providers, or managed services will "
                "fail if those services are also disrupted. The vendor "
                "dependency is not acknowledged in recovery planning."
            ),
            (
                "Vendor BC capabilities are not assessed or contracted. "
                "Vendor risk assessments evaluate security practices; "
                "they don't typically assess whether the vendor's recovery "
                "capability meets the organization's RTO requirements "
                "for dependent processes."
            ),
            (
                "No alternate vendor or manual workaround for critical "
                "vendor dependencies. If the single vendor providing "
                "a critical service is unavailable, there is no recovery "
                "path — the organizational recovery depends entirely on "
                "the vendor's recovery."
            ),
        ],
        "remediation_suggestions": [
            (
                "Identify critical vendor dependencies in the BIA: "
                "for each critical business process, identify which "
                "vendor services it depends on. Vendor dependencies "
                "become BC risks that require assessment and mitigation."
            ),
            (
                "Include BC requirements in critical vendor contracts: "
                "RTO for vendor service restoration, communication "
                "obligations during vendor outages, and BC audit rights "
                "for critical vendors."
            ),
            (
                "Develop workarounds for critical vendor dependencies: "
                "for the most critical single-vendor dependencies, "
                "document a manual workaround or alternate provider "
                "option that can be activated during vendor outage."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Critical vendor dependencies without BC requirements "
                "and workarounds create recovery bottlenecks — "
                "the organization's recovery waits for the vendor's recovery."
            ),
            "likelihood": "High — vendor BC requirements in contracts are absent in most TPRM programs.",
            "impact": "High — critical vendor outage without workaround extends organizational recovery indefinitely.",
            "risk_owner_role": "Business Continuity program owner with Procurement.",
            "acceptance_rationale_guidance": (
                "Document: critical vendor dependencies, BC requirement "
                "contract status, and workaround availability."
            ),
            "review_period": "Annual vendor BC assessment for critical vendors.",
            "compensating_controls_required": [
                "Annual vendor BC plan review for tier-1 vendors.",
                "Manual workaround procedures documented for critical vendor dependencies.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_15", "NIST_CSF_2.0:chunk_87"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0162", "source_type": "core",
        "category": "business_continuity",
        "source_doc": "best_practice_20260515",
        "source_section": "Vendor BC requirements — critical vendor dependencies without contractual BC obligations",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Critical third-party vendors shall be required to maintain '
            "business continuity capabilities aligned with the "
            'organization\'s recovery objectives."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0163 ── Recovery validation and integrity (nuanced) ────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Restored systems and data shall be validated for integrity "
            "and completeness before being returned to production operation "
            "following a disruption."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.RP-03", "confidence": 0.88,
                "rationale": (
                    "RC.RP-03 directly requires the integrity of the "
                    "organization's infrastructure to be verified after "
                    "recovery — exact alignment with this control's "
                    "validation requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.RP-05", "confidence": 0.83,
                "rationale": (
                    "RC.RP-05 requires the integrity of all components to "
                    "be verified — extending the validation requirement "
                    "to all restored components, not just primary systems."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Restored systems are returned to production without "
                "integrity validation. Under pressure to restore service, "
                "recovery teams confirm that systems are operational — "
                "not that they are correct. Restored systems may have "
                "incomplete data, malware persistence, misconfiguration "
                "from a non-current backup, or missing transaction data "
                "from the recovery window."
            ),
            (
                "No validation checklist for post-recovery system return. "
                "Recovery procedures end when the system is 'up' — "
                "not when it has been validated as correct. "
                "What constitutes acceptable post-recovery state is undefined."
            ),
            (
                "Data completeness at recovery point is not verified. "
                "Restoring from backup may produce a system with data "
                "current to the backup date — but transactions between "
                "the backup and the incident may be lost. Whether that "
                "data loss is acceptable, how to identify missing transactions, "
                "and what reconciliation is required is undefined."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define post-recovery validation checklists per system type: "
                "what constitutes a validated recovery — system functionality, "
                "data completeness to RPO, absence of malware indicators, "
                "configuration correctness, integration test pass. "
                "Systems are not returned to production without checklist completion."
            ),
            (
                "Define data reconciliation requirements by system: "
                "for transactional systems, define the reconciliation "
                "process for transactions in the recovery gap — "
                "what data is recoverable, what requires manual reconstruction, "
                "and what constitutes acceptable loss."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Systems returned to production without integrity validation "
                "may carry forward the conditions that caused the disruption — "
                "malware, corrupted data, or misconfigurations — producing "
                "a second incident from the same cause."
            ),
            "likelihood": "High — post-recovery validation is commonly skipped under restoration pressure.",
            "impact": "Critical — reinfection or corrupted data returned to production can produce a second, larger incident.",
            "risk_owner_role": "Business Continuity program owner with Security Operations.",
            "acceptance_rationale_guidance": (
                "Document: validation checklist by system type, malware "
                "scanning requirement post-recovery, and data reconciliation process."
            ),
            "review_period": "Annual recovery validation procedure review.",
            "compensating_controls_required": [
                "Mandatory malware scan before returning restored systems to production.",
                "Separate production validation network segment for testing restored systems before production return.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_89", "NIST_CSF_2.0:chunk_91"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0163", "source_type": "core",
        "category": "business_continuity",
        "source_doc": "best_practice_20260515",
        "source_section": "Recovery validation — systems returned to production without integrity check",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Restored systems and data shall be validated for integrity '
            "and completeness before being returned to production operation "
            'following a disruption."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0164 ── BCP scope bounded by asset inventory (tricky) ──────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The business continuity plan shall cover all critical "
            "organizational systems and processes."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.RP-04", "confidence": 0.83,
                "rationale": (
                    "RC.RP-04 requires critical mission functions and "
                    "cybersecurity continuity to be in place. Coverage "
                    "of 'all critical systems' requires a complete "
                    "understanding of what systems are critical."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.AM-01", "confidence": 0.79,
                "rationale": (
                    "ID.AM-01 requires hardware inventories to be maintained. "
                    "BCP scope of 'all critical systems' is bounded by "
                    "the completeness of the asset inventory — the same "
                    "pattern as IR plan scope limitations."
                ),
            },
        ],
        "gaps_identified": [
            (
                "BCP scope is bounded by the asset inventory — same pattern "
                "as IR plan scope. 'All critical systems' is only as complete "
                "as the BIA-informed asset list. Shadow IT systems, recently "
                "deployed cloud workloads, and acquired-company systems "
                "outside the main inventory are also outside BCP scope. "
                "When those systems are disrupted, there is no recovery plan."
            ),
            (
                "SaaS and cloud systems are commonly excluded from BCP scope. "
                "BCPs developed for on-premises environments typically "
                "don't include SaaS platforms, cloud workloads, or "
                "critical vendor-hosted services that are now integral "
                "to business operations."
            ),
            (
                "Business processes are covered but not the external "
                "dependencies that enable them. A BCP for the accounts "
                "payable process that doesn't include recovery of the "
                "banking integration service or ERP system is incomplete."
            ),
        ],
        "remediation_suggestions": [
            (
                "Drive BCP scope from the asset inventory and BIA: "
                "the BCP system inventory is validated against the current "
                "asset inventory annually. Gaps are remediation priorities."
            ),
            (
                "Explicitly include SaaS and cloud in BCP scope: "
                "the BCP includes a cloud/SaaS annex covering critical "
                "cloud workloads and SaaS platforms with their specific "
                "recovery procedures."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "BCP scope gaps create processes with no recovery plan — "
                "discovered during disruptions affecting uncovered systems."
            ),
            "likelihood": "High — BCP scope gaps matching asset inventory gaps are the same systematic pattern as IR scope gaps.",
            "impact": "High — unplanned recovery of critical processes extends disruption duration.",
            "risk_owner_role": "Business Continuity program owner.",
            "acceptance_rationale_guidance": (
                "Document: BCP scope validation against asset inventory, "
                "known scope exclusions, and expansion plan."
            ),
            "review_period": "Annual BCP scope validation against asset inventory.",
            "compensating_controls_required": [
                "Asset discovery scanning to identify systems outside BCP scope.",
                "Annual BCP scope audit coincident with asset inventory review.",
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
                    "BCP scope gaps are structurally caused by asset inventory "
                    "gaps — the same root cause as IR plan scope limitations "
                    "and SIEM coverage gaps. An incomplete asset inventory "
                    "systematically produces incomplete BCP coverage by "
                    "the same mechanism: you can't plan recovery for systems "
                    "you don't know exist."
                ),
                "frameworks": ["NIST CSF 2.0 ID.AM-01", "CIS 18 CIS 1.1"],
                "confidence": 0.72,
                "rationale": (
                    "Control uses 'all critical systems' — enforcement requires "
                    "a complete and current asset inventory. The same inventory "
                    "gap that creates IR and SIEM coverage holes creates BCP "
                    "coverage holes. This is a cross-cutting pattern."
                ),
                "label": "high_confidence_inference",
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_87", "NIST_CSF_2.0:chunk_20"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0164", "source_type": "core",
        "category": "business_continuity",
        "source_doc": "best_practice_20260515",
        "source_section": "BCP scope — asset-inventory-bounded coverage, same pattern as IR plan",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The business continuity plan shall cover all critical '
            'organizational systems and processes."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0165 ── Recovery procedure documentation gap (straightforward) ──────────
EXAMPLES.append((
    {
        "control_text": (
            "Detailed recovery procedures shall be documented for "
            "all systems in the business continuity plan scope."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.RP-01", "confidence": 0.87,
                "rationale": (
                    "RC.RP-01 requires recovery procedures to be executed. "
                    "Execution requires documentation — undocumented recovery "
                    "procedures that exist only in individual knowledge "
                    "cannot be consistently executed."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 11.1", "confidence": 0.84,
                "rationale": (
                    "CIS 11.1 requires establishing and maintaining a data "
                    "recovery process. A documented, step-level recovery "
                    "process is the foundation of this requirement."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Recovery procedures exist at a high level without operational "
                "step detail. A BCP that says 'restore critical systems from "
                "backup' is not an executable procedure — it describes "
                "the outcome without providing the steps to achieve it. "
                "Under incident pressure, gap-filling occurs through "
                "individual judgment rather than documented procedure."
            ),
            (
                "Procedures are documented for ideal conditions but not "
                "for degraded conditions. Backup restoration procedures "
                "assume the backup server is available, the network is "
                "operational, and the target environment exists. "
                "Degraded-mode procedures for scenarios where these "
                "assumptions don't hold are absent."
            ),
        ],
        "remediation_suggestions": [
            (
                "Document recovery procedures at step level: sufficient "
                "detail for a trained but non-specialist employee to "
                "execute the procedure. Procedures include prerequisites, "
                "step-by-step actions, expected outcomes at each step, "
                "and escalation path if a step fails."
            ),
            (
                "Add degraded-mode procedures: for each primary dependency "
                "in a recovery procedure, document the alternative if "
                "that dependency is unavailable. What is the recovery "
                "procedure if the backup server itself is in the affected zone?"
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "High-level recovery procedures without step-level detail "
                "produce improvised recovery — increasing recovery time "
                "and the probability of errors under incident pressure."
            ),
            "likelihood": "High — high-level BCPs without operational step detail are common.",
            "impact": "High — improvised recovery extends downtime and introduces errors.",
            "risk_owner_role": "Business Continuity program owner.",
            "acceptance_rationale_guidance": (
                "Document: procedure detail level assessment, degraded-mode "
                "coverage, and a documentation improvement plan."
            ),
            "review_period": "Annual procedure documentation review. Tested in BC exercises.",
            "compensating_controls_required": [
                "Recovery runbooks supplementing high-level BCP procedures.",
                "BC exercises that specifically test procedure executability.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_87", "CIS_18:chunk_82"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0165", "source_type": "core",
        "category": "business_continuity",
        "source_doc": "best_practice_20260515",
        "source_section": "Recovery procedures — high-level without operational step detail",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Detailed recovery procedures shall be documented for '
            'all systems in the business continuity plan scope."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0166 ── BC plan post-incident review (nuanced) ─────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Following any activation of the business continuity plan, "
            "a post-incident review shall be conducted to identify gaps "
            "and improve recovery capabilities."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.IM-01", "confidence": 0.85,
                "rationale": (
                    "ID.IM-01 requires improvements to be identified from "
                    "evaluations. BC post-incident reviews are the primary "
                    "mechanism for identifying improvements from actual "
                    "recovery experiences — real activations provide data "
                    "that tests cannot."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.CO-03", "confidence": 0.79,
                "rationale": (
                    "RC.CO-03 requires recovery activities to be communicated. "
                    "Post-incident review produces the documented outcome "
                    "communication for recovery activities."
                ),
            },
        ],
        "gaps_identified": [
            (
                "BC plan activations don't trigger formal post-incident review. "
                "After a major recovery event, focus shifts to normal "
                "operations — the lessons from the recovery experience "
                "are not captured while they're still fresh. "
                "Organizations repeat the same recovery difficulties "
                "because the post-activation review that would surface "
                "them doesn't happen."
            ),
            (
                "Lessons from activations are not fed back into plan updates. "
                "Even when informal lessons are captured, they don't "
                "produce plan updates. The BCP documents the original "
                "design; recovery experiences that reveal gaps in that "
                "design aren't incorporated until the next scheduled review."
            ),
        ],
        "remediation_suggestions": [
            (
                "Require post-activation review for every BC plan activation: "
                "review must be completed within 30 days of activation conclusion. "
                "Findings produce a plan update within 60 days."
            ),
            (
                "Define required review participants: technical recovery team, "
                "business unit representative, CISO or delegate, and "
                "communications lead. Each perspective provides different "
                "improvement inputs."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "BC plan activations without post-review are lost improvement "
                "opportunities — real recovery experience provides more "
                "actionable improvement data than any test, but only if "
                "it's captured and acted on."
            ),
            "likelihood": "High — post-activation review is commonly deprioritized after normal operations resume.",
            "impact": "Moderate — compounding BC program quality degradation as lessons are not incorporated.",
            "risk_owner_role": "Business Continuity program owner.",
            "acceptance_rationale_guidance": (
                "Document: post-activation review requirement, timeline, "
                "and plan update process."
            ),
            "review_period": "Within 30 days of each activation.",
            "compensating_controls_required": [
                "BC activation log maintained for all activations including minor ones.",
                "Annual BC program lessons-learned review incorporating all activation data.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_21", "NIST_CSF_2.0:chunk_92"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0166", "source_type": "core",
        "category": "business_continuity",
        "source_doc": "best_practice_20260515",
        "source_section": "BC post-activation review — absent lessons-learned capture from actual recoveries",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Following any activation of the business continuity plan, '
            "a post-incident review shall be conducted to identify gaps "
            'and improve recovery capabilities."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0167 ── Backup restoration testing (nuanced) ───────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Data backups shall be tested for restorability on a periodic "
            "basis to confirm recovery capability."
        ),
        "framework_mappings": [
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 11.5", "confidence": 0.93,
                "rationale": (
                    "CIS 11.5 directly requires testing data recovery — "
                    "exact alignment with this control's restoration "
                    "testing requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.RP-01", "confidence": 0.83,
                "rationale": (
                    "RC.RP-01 requires recovery procedures to be executed. "
                    "Backup restoration is a recovery procedure — testing "
                    "it validates that the procedure actually works."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Backups are confirmed by backup job success, not restoration "
                "success. A backup job that completes without error "
                "and a backup that can be successfully restored are "
                "not the same thing. Corrupt backup files, mismatched "
                "encryption keys, format incompatibilities, and storage "
                "media failures produce backup jobs that succeed and "
                "restores that fail. The organization discovers this "
                "only when a restore is actually required."
            ),
            (
                "Backup restoration testing is performed irregularly "
                "or only on sample data. Annual restoration tests of "
                "critical data may be performed — but the frequency "
                "is insufficient for the confidence required, and sample "
                "testing may miss the specific files or databases that "
                "matter most."
            ),
        ],
        "remediation_suggestions": [
            (
                "Implement quarterly restoration testing: for critical "
                "systems, test full data restoration quarterly. For "
                "standard systems, annually. Test results include "
                "restoration time, data completeness, and functional "
                "validation of the restored system."
            ),
            (
                "Test the complete restoration procedure, not just the "
                "data file: restoration testing confirms that the full "
                "restoration procedure — including environment rebuild, "
                "configuration restoration, and application startup — "
                "achieves an operational system within the defined RTO."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Untested backups are an assumed recovery capability — "
                "the assumption may fail at the worst possible moment."
            ),
            "likelihood": "High — backup restoration testing that goes beyond job success confirmation is commonly absent.",
            "impact": "Critical — backups that can't be restored during an incident eliminate the primary recovery path.",
            "risk_owner_role": "Business Continuity program owner with storage/infrastructure team.",
            "acceptance_rationale_guidance": (
                "Document: testing frequency, last test date per system, "
                "and test methodology (file vs. full restoration)."
            ),
            "review_period": "Quarterly for critical systems; annual for standard systems.",
            "compensating_controls_required": [
                "Backup integrity monitoring (checksum validation) as continuous validation between restoration tests.",
                "Immutable backup copies in addition to standard backups.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["CIS_18:chunk_85", "NIST_CSF_2.0:chunk_87"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0167", "source_type": "core",
        "category": "business_continuity",
        "source_doc": "best_practice_20260515",
        "source_section": "Backup restoration testing — success logs not restoration tests",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Data backups shall be tested for restorability on a periodic '
            'basis to confirm recovery capability."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0168 ── BC plan activation authority (nuanced) ─────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The business continuity plan shall define the authority "
            "and criteria for plan activation, including the roles "
            "authorized to declare a continuity event."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RR-01", "confidence": 0.82,
                "rationale": (
                    "GV.RR-01 requires organizational leadership to be "
                    "accountable for cybersecurity risk. BC plan activation "
                    "authority is an accountability requirement — who can "
                    "declare a continuity event and commit recovery resources."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RECOVER",
                "category": "RC.RP-01", "confidence": 0.84,
                "rationale": (
                    "RC.RP-01 requires recovery procedures to be executed. "
                    "Execution begins with activation — undefined activation "
                    "authority means the plan doesn't start until someone "
                    "decides they can make that call."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Activation authority is undefined — everyone assumes someone "
                "else will make the call. During an actual disruption, "
                "technical teams may be waiting for management to declare "
                "a continuity event while management waits for the technical "
                "team to confirm the severity. The plan exists; no one "
                "starts it."
            ),
            (
                "Activation criteria are undefined. How bad does it have "
                "to get before the BCP is activated? Without defined criteria "
                "(extended outage duration, affected user count, financial "
                "impact threshold), activation is a judgment call under "
                "pressure — consistently resulting in delayed activation "
                "while the organization 'waits to see if it gets better.'"
            ),
            (
                "No alternate activation authority. If the primary activation "
                "authority is unavailable during the disruption, "
                "who can make the call? An undefined alternate creates "
                "a single point of failure in the activation decision."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define activation authority: a named role (CISO, CTO, "
                "or business continuity coordinator) with explicit authority "
                "to declare a continuity event and activate the BCP. "
                "A named alternate is required for each primary authority."
            ),
            (
                "Define activation criteria: objective criteria that trigger "
                "BC consideration — service outage exceeding X hours, "
                "Y% of users affected, financial impact above Z, or "
                "regulatory reporting threshold reached. Below criteria: "
                "incident response. Above criteria: BCP activation decision."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undefined activation authority and criteria produce delayed "
                "BCP activation — every minute of delay extends the disruption "
                "impact while recovery resources go un-mobilized."
            ),
            "likelihood": "High — BC activation authority and criteria are commonly undefined.",
            "impact": "High — delayed activation directly extends recovery time.",
            "risk_owner_role": "CISO and Business Continuity program owner.",
            "acceptance_rationale_guidance": (
                "Document: activation authority assignment, alternate, "
                "and objective activation criteria."
            ),
            "review_period": "Annual review as organizational roles change.",
            "compensating_controls_required": [
                "Escalation matrix with clear decision points from incident to BC activation.",
                "Pre-authorized activation for defined objective criteria without requiring approval.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_13", "NIST_CSF_2.0:chunk_87"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0168", "source_type": "core",
        "category": "business_continuity",
        "source_doc": "best_practice_20260515",
        "source_section": "BC activation authority — undefined criteria and authority causing delayed activation",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The business continuity plan shall define the authority '
            "and criteria for plan activation, including the roles "
            'authorized to declare a continuity event."'
        ),
        "assistant_content": "populated by writer",
    },
))


# ── BATCH RUNNER ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\nControlSense — Writing batch_core_012_business_continuity")
    print(f"{'─' * 56}")
    success = 0
    for analysis_dict, metadata_dict in EXAMPLES:
        if validate_and_write(analysis_dict, metadata_dict):
            success += 1
    print(f"{'─' * 56}")
    print(f"Written: {success} / {len(EXAMPLES)}")
    print(f"\nRun python3 training/writer.py to verify total count.")
