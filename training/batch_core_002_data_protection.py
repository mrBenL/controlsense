"""
ControlSense — Core Training Batch 002
Category: Data Protection
Examples: cs-0012 through cs-0021
Run: python3 training/batch_core_002_data_protection.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from training.writer import validate_and_write

EXAMPLES = []

# ── cs-0012 ── Data classification policy (straightforward) ───────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall maintain and enforce a data classification "
            "policy that categorizes data based on sensitivity."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "IDENTIFY",
                "category": "ID.AM-07",
                "confidence": 0.91,
                "rationale": (
                    "ID.AM-07 requires inventories of data and corresponding "
                    "metadata for designated data types — classification is "
                    "the foundational metadata that makes data inventories "
                    "actionable."
                ),
            },
            {
                "framework": "NIST CSF 2.0",
                "function": "IDENTIFY",
                "category": "ID.AM-05",
                "confidence": 0.84,
                "rationale": (
                    "ID.AM-05 requires assets to be prioritized based on "
                    "classification and criticality. Data classification "
                    "is the prerequisite for risk-based asset prioritization."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG2",
                "category": "CIS 3.7",
                "confidence": 0.93,
                "rationale": (
                    "CIS 3.7 directly requires establishing and maintaining "
                    "a data classification scheme — exact alignment with "
                    "this control's stated purpose."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Classification is defined but no labeling requirement exists. "
                "Data that is classified but not labeled cannot be handled "
                "correctly — users and systems cannot apply appropriate controls "
                "to data they cannot identify."
            ),
            (
                "No handling procedures tied to each classification level. "
                "A classification scheme without defined handling requirements "
                "per level is a taxonomy, not a control. What encryption, "
                "access, transmission, and retention requirements apply at "
                "each level must be specified."
            ),
            (
                "No enforcement mechanism — 'shall maintain and enforce' without "
                "defining how enforcement occurs is aspirational, not operational. "
                "No audit process, tooling, or consequence for misclassification "
                "is specified."
            ),
            (
                "Scope is undefined. Does classification apply to structured "
                "data only (databases), or also to unstructured data "
                "(documents, email, file shares)? Cloud storage? Data in transit? "
                "Without scope, coverage is inconsistent across the organization."
            ),
        ],
        "remediation_suggestions": [
            (
                "Add a labeling requirement: all data at the Confidential "
                "level and above must be marked at creation using defined "
                "labeling standards. Automated classification tooling should "
                "be evaluated for structured and unstructured data."
            ),
            (
                "Define handling procedures per classification level: minimum "
                "encryption requirements, authorized transmission methods, "
                "storage restrictions, and retention periods for each tier."
            ),
            (
                "Define enforcement: periodic data classification audits, "
                "tooling-enforced controls where technically feasible, and "
                "a defined consequence for persistent misclassification."
            ),
            (
                "Define scope explicitly: structured data, unstructured data, "
                "email, cloud storage, and data shared with third parties "
                "all require explicit inclusion or documented exclusion."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Without labeling and handling procedures, data classification "
                "exists on paper but provides no operational protection. "
                "Sensitive data is handled inconsistently, creating exposure "
                "that cannot be audited or remediated."
            ),
            "likelihood": (
                "High — classification programs without operationalization "
                "consistently fail to reduce sensitive data exposure in "
                "audit and breach investigations."
            ),
            "impact": (
                "High — inconsistent handling of sensitive data increases "
                "regulatory exposure, breach impact, and the organization's "
                "inability to demonstrate due care."
            ),
            "risk_owner_role": (
                "CISO or Data Governance program owner with authority over "
                "data classification standards and enforcement mechanisms."
            ),
            "acceptance_rationale_guidance": (
                "Document: which data types are currently classified and labeled, "
                "what handling procedures exist for each level, and a committed "
                "timeline to operationalizing the classification scheme with "
                "tooling and audit processes."
            ),
            "review_period": (
                "Annual review of classification scheme and handling procedures. "
                "Quarterly review of classification audit findings."
            ),
            "compensating_controls_required": [
                "Mandatory data handling training for all staff with access to sensitive data.",
                "Periodic spot audit of sample data for correct classification and labeling.",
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
                "control_id": "RA-2",
                "control_name": "Security Categorization",
                "context_note": (
                    "Here is another way to look at this: RA-2 requires "
                    "categorizing the system and the information it processes, "
                    "stores, and transmits consistent with applicable laws and "
                    "regulations — providing a structured methodology for "
                    "operationalizing data classification decisions."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=RA-2"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_18", "CIS_18:chunk_23"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0012",
        "source_type": "core",
        "category": "data_protection",
        "source_doc": "best_practice_20260515",
        "source_section": "Data classification — operationalization and labeling gaps",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall maintain and enforce a data classification '
            'policy that categorizes data based on sensitivity."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0013 ── Encryption at rest with key management (nuanced) ───────────────
EXAMPLES.append((
    {
        "control_text": (
            "All databases and file systems containing sensitive data "
            "shall be encrypted at rest."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.DS-01",
                "confidence": 0.92,
                "rationale": (
                    "PR.DS-01 directly requires the confidentiality, integrity, "
                    "and availability of data at rest to be protected. "
                    "Encryption at rest is the primary mechanism for this protection."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG2",
                "category": "CIS 3.11",
                "confidence": 0.94,
                "rationale": (
                    "CIS 3.11 directly requires encrypting sensitive data at rest. "
                    "Exact alignment with this control's stated requirement."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No encryption algorithm or minimum key strength specified. "
                "'Encrypted at rest' without an algorithm requirement permits "
                "weak or deprecated encryption — AES-128, 3DES, and RC4 all "
                "technically satisfy the control as written. AES-256 minimum "
                "should be specified."
            ),
            (
                "No key management process defined: who holds encryption keys, "
                "rotation schedule, escrow requirements, and key recovery process "
                "are all absent. Encryption without key management creates data "
                "that is protected until the keys are lost, then permanently "
                "inaccessible."
            ),
            (
                "'Sensitive data' is undefined without reference to a data "
                "classification policy. Without a definition, database and "
                "file system owners self-determine what qualifies — inconsistently."
            ),
            (
                "Encryption key storage is unaddressed. Keys stored on the same "
                "system as the encrypted data provide minimal protection — "
                "an attacker who compromises the system has access to both."
            ),
        ],
        "remediation_suggestions": [
            (
                "Specify minimum algorithm and key strength: AES-256 minimum "
                "for data at rest. Reference NIST FIPS 140-2/140-3 approved "
                "algorithms. Deprecated algorithms must be identified and "
                "remediated on a defined timeline."
            ),
            (
                "Define a key management process: who is authorized to hold "
                "keys, rotation frequency (annual minimum), key escrow for "
                "business continuity, and a key recovery procedure. Reference "
                "NIST SP 800-57 for key management guidance."
            ),
            (
                "Reference the data classification policy for 'sensitive data' "
                "definition. Encryption requirements should map explicitly to "
                "classification tiers — Confidential and above at minimum."
            ),
            (
                "Require key separation: encryption keys must not be stored "
                "on the same system as the data they protect. A dedicated "
                "key management service or HSM should be specified."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unspecified encryption algorithms and absent key management "
                "create encryption implementations that satisfy the control "
                "on paper while providing materially weaker protection than "
                "intended."
            ),
            "likelihood": (
                "Moderate — weak algorithm selection and poor key management "
                "are common in organizations that implement encryption "
                "reactively to satisfy a policy requirement rather than "
                "a security objective."
            ),
            "impact": (
                "Critical — data encrypted with weak algorithms or with "
                "keys stored alongside the data provides no meaningful "
                "protection against a motivated attacker with system access."
            ),
            "risk_owner_role": (
                "CISO or Data Security program owner with authority over "
                "cryptographic standards and key management infrastructure."
            ),
            "acceptance_rationale_guidance": (
                "Document: algorithms currently in use for each system, key "
                "management procedures in place, and a timeline to remediate "
                "any systems using deprecated algorithms. Acceptance of "
                "unspecified algorithm risk without an inventory is not "
                "auditably defensible."
            ),
            "review_period": (
                "Annual review of cryptographic standards as NIST guidance "
                "evolves. Immediate reassessment when deprecated algorithms "
                "are identified."
            ),
            "compensating_controls_required": [
                "Encryption algorithm inventory: all systems document their current algorithm and key strength.",
                "Key management audit: key holders identified and documented for all sensitive data systems.",
                "Monitoring for access to key material outside approved processes.",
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
                "control_id": "SC-28",
                "control_name": "Protection of Information at Rest",
                "context_note": (
                    "Here is another way to look at this: SC-28 requires "
                    "implementing cryptographic mechanisms to prevent unauthorized "
                    "disclosure and modification of data at rest, and SC-12 "
                    "addresses cryptographic key establishment and management — "
                    "together they provide the complete framework this control lacks."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=SC-28"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_41", "CIS_18:chunk_24"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0013",
        "source_type": "core",
        "category": "data_protection",
        "source_doc": "SME_interview_20260515",
        "source_section": "Encryption at rest — algorithm specification and key management gaps",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"All databases and file systems containing sensitive data '
            'shall be encrypted at rest."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0014 ── Network segmentation for PII/PHI (tricky) ──────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "All systems storing or transmitting personally identifiable "
            "information shall be isolated in a dedicated network segment "
            "with restricted access controls."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.IR-01",
                "confidence": 0.89,
                "rationale": (
                    "PR.IR-01 requires networks and environments to be protected "
                    "from unauthorized logical access. Network segmentation for "
                    "PII is the primary mechanism for implementing PR.IR-01 "
                    "for sensitive data environments."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG2",
                "category": "CIS 3.12",
                "confidence": 0.93,
                "rationale": (
                    "CIS 3.12 directly requires segmenting data processing and "
                    "storage based on sensitivity — exact alignment with this "
                    "control's requirement for PII isolation."
                ),
            },
            {
                "framework": "NIST CSF 2.0",
                "function": "IDENTIFY",
                "category": "ID.AM-07",
                "confidence": 0.81,
                "rationale": (
                    "ID.AM-07 requires inventories of data and metadata. "
                    "Segmentation of 'all systems storing PII' is only "
                    "enforceable against a complete PII data inventory — "
                    "making ID.AM-07 compliance a prerequisite for this control."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Control enforcement is bounded by the completeness of the PII "
                "data inventory. The most common failure mode — confirmed in "
                "real assessments — is administrative: a subnet containing PII "
                "was unknown to the person configuring segmentation, or was "
                "lost in configuration, and was never included in the segmented "
                "zone. Assessors shown evidence for covered subnets mark the "
                "control complied without knowing undiscovered subnets exist. "
                "Partial implementation is not compliance."
            ),
            (
                "No data discovery requirement specified. Without a mandatory "
                "PII discovery process, segmentation scope is determined by "
                "what is already known — systematically excluding undocumented "
                "data flows and legacy systems that were never inventoried."
            ),
            (
                "'Restricted access controls' is undefined. What authentication, "
                "authorization, and network access control mechanisms are required "
                "for the segmented zone must be specified — 'restricted' is "
                "interpreted differently across teams."
            ),
            (
                "No monitoring requirement for traffic crossing segment boundaries. "
                "Segmentation without monitoring cannot detect misconfiguration "
                "or policy violations. A misconfigured firewall rule allowing "
                "PII traffic out of the segment goes undetected."
            ),
            (
                "No re-validation process after infrastructure changes. Network "
                "changes, new system deployments, and configuration updates can "
                "inadvertently break segmentation — a periodic validation "
                "requirement is absent."
            ),
        ],
        "remediation_suggestions": [
            (
                "Require a PII data discovery scan as a prerequisite to "
                "declaring segmentation compliance. Automated data discovery "
                "tooling should be used to identify PII outside the segmented "
                "zone. Any discovered PII outside the zone is a finding, "
                "not an exception."
            ),
            (
                "Define the access control requirements for the segmented zone: "
                "minimum authentication strength, authorization model, network "
                "access control mechanism (VLAN, firewall rule set, micro-segmentation), "
                "and who is authorized to modify segment boundaries."
            ),
            (
                "Add a segment monitoring requirement: all traffic crossing "
                "segment boundaries must be logged. Unauthorized cross-boundary "
                "traffic must trigger an alert within a defined timeframe."
            ),
            (
                "Require periodic segmentation validation: after any significant "
                "infrastructure change, and on a defined periodic basis, "
                "segmentation must be validated against the current PII inventory."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Incomplete PII inventory leads to segmentation gaps where "
                "PII-containing systems and subnets are never included in the "
                "segmented zone. These gaps persist undetected because assessors "
                "evaluate evidence for the covered systems only."
            ),
            "likelihood": (
                "High — incomplete data inventories are the norm, not the "
                "exception. Segmentation implemented against an incomplete "
                "inventory reliably leaves systems outside the segmented zone."
            ),
            "impact": (
                "Critical — unsegmented PII systems are exposed to the same "
                "network access as non-sensitive systems, eliminating the "
                "protection the control was designed to provide."
            ),
            "risk_owner_role": (
                "CISO or Data Security program owner in coordination with "
                "Network Security. Data discovery must be owned jointly — "
                "neither team alone has complete visibility."
            ),
            "acceptance_rationale_guidance": (
                "Document: current PII inventory completeness assessment, "
                "known systems outside the segmented zone with justification, "
                "and a discovery scan timeline. Accepting partial segmentation "
                "as compliant without documenting the gap is not auditably "
                "defensible and misrepresents the control state."
            ),
            "review_period": (
                "Quarterly validation of segmentation coverage against current "
                "PII inventory. After any infrastructure change touching "
                "network architecture."
            ),
            "compensating_controls_required": [
                "Network traffic analysis to detect PII outside the segmented zone.",
                "Data loss prevention monitoring on all network egress points.",
                "Mandatory PII discovery scan before any segmentation compliance assertion.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "cross_domain_inferences": [
            {
                "domain": "Data Governance",
                "description": (
                    "The root cause of segmentation gaps is upstream: an incomplete "
                    "PII data inventory. This is a Data Governance failure — "
                    "the organization does not have authoritative knowledge of "
                    "where its PII lives. Network Security cannot segment what "
                    "Data Governance has not discovered and documented. "
                    "Segmentation compliance is a lagging indicator of data "
                    "governance maturity."
                ),
                "frameworks": [
                    "NIST CSF 2.0 ID.AM-07",
                    "CIS 18 CIS 3.2",
                ],
                "confidence": 0.74,
                "rationale": (
                    "Control text requires segmenting 'all systems storing or "
                    "transmitting PII' — enforcement of the word 'all' requires "
                    "a complete and maintained PII inventory. The absence of a "
                    "discovery requirement in the control text is the specific "
                    "language pattern that produces inventory-bounded compliance gaps."
                ),
                "label": "high_confidence_inference",
            }
        ],
        "supplemental_references": [
            {
                "framework": "NIST 800-53 Rev 5",
                "control_id": "SC-7",
                "control_name": "Boundary Protection",
                "context_note": (
                    "Here is another way to look at this: SC-7 addresses "
                    "boundary protection including monitoring and controlling "
                    "communications at external and internal boundaries — "
                    "providing the monitoring and validation requirements this "
                    "control lacks. SC-7(13) specifically addresses isolation "
                    "of security tools."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=SC-7"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_43", "CIS_18:chunk_26"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0014",
        "source_type": "core",
        "category": "data_protection",
        "source_doc": "SME_interview_20260515",
        "source_section": "PII segmentation — incomplete inventory leading to administrative coverage gaps",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"All systems storing or transmitting personally identifiable '
            "information shall be isolated in a dedicated network segment "
            'with restricted access controls."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0015 ── Backup encryption (nuanced) ────────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Critical system backups shall be encrypted and tested for "
            "integrity on a regular basis."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.DS-11",
                "confidence": 0.91,
                "rationale": (
                    "PR.DS-11 directly requires backups of data to be created, "
                    "protected, maintained, and tested — exact alignment with "
                    "this control's encryption and integrity testing requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.DS-01",
                "confidence": 0.84,
                "rationale": (
                    "PR.DS-01 requires data at rest to be protected. Backup "
                    "files are data at rest and require the same encryption "
                    "protections as production data — often with greater "
                    "risk given their portability."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG1",
                "category": "CIS 11.3",
                "confidence": 0.89,
                "rationale": (
                    "CIS 11.3 requires protecting recovery data — encryption "
                    "of backup data is the primary protection mechanism "
                    "for recovery data at rest and in transit."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG1",
                "category": "CIS 11.5",
                "confidence": 0.86,
                "rationale": (
                    "CIS 11.5 requires testing data recovery — the integrity "
                    "testing requirement in this control directly maps to "
                    "CIS 11.5's recovery validation requirement."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No encryption algorithm or key strength specified for backup "
                "encryption. Backup files commonly use weaker encryption than "
                "production systems — or are encrypted with keys stored "
                "alongside the backup media, providing no meaningful protection."
            ),
            (
                "Backup encryption keys are frequently stored with or near "
                "backup media. A backup encrypted with a key stored in the "
                "same location can be decrypted by anyone who obtains the media. "
                "Key separation for backup encryption must be explicitly required."
            ),
            (
                "Backup media in transit to offsite storage is not addressed. "
                "Physical media transported to offsite locations or cloud "
                "backup transmission may not be encrypted — a significant "
                "exposure during the transport window."
            ),
            (
                "'Regular basis' is undefined for both backup frequency and "
                "integrity testing. Without a defined cadence, 'regular' is "
                "interpreted inconsistently and testing is deferred indefinitely."
            ),
            (
                "'Critical systems' is undefined — without a classification "
                "or criticality tier, each team determines what is critical "
                "independently, resulting in inconsistent backup coverage."
            ),
        ],
        "remediation_suggestions": [
            (
                "Specify backup encryption standards: AES-256 minimum, with "
                "encryption keys managed separately from backup media. "
                "Reference the organization's cryptographic standards policy."
            ),
            (
                "Require key separation: backup encryption keys must be stored "
                "in a key management system separate from the backup storage "
                "location. Keys must not travel with backup media."
            ),
            (
                "Address transit encryption explicitly: backup data transmitted "
                "to cloud storage or offsite locations must be encrypted in "
                "transit using TLS 1.2 minimum. Physical media must use "
                "full-disk encryption before transport."
            ),
            (
                "Define cadence: backup frequency by system criticality tier, "
                "integrity testing frequency (quarterly minimum), and recovery "
                "restoration test frequency (annual minimum)."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Backup files without proper encryption and key separation "
                "represent a secondary exposure point for sensitive data — "
                "backups are portable, frequently transmitted to third parties, "
                "and often subject to weaker security controls than production systems."
            ),
            "likelihood": (
                "Moderate — backup security gaps are commonly discovered "
                "during breach investigations when attackers exfiltrate backup "
                "files that are easier to access than encrypted production databases."
            ),
            "impact": (
                "Critical — backup files typically contain a complete copy "
                "of production sensitive data. A compromised backup is "
                "equivalent to a full database breach."
            ),
            "risk_owner_role": (
                "CISO or IT Operations owner responsible for backup infrastructure, "
                "in coordination with the Data Security program owner."
            ),
            "acceptance_rationale_guidance": (
                "Document: current backup encryption algorithm and key storage "
                "location for each critical system, transit encryption status, "
                "and a timeline to remediate any gaps. Physical media transport "
                "without encryption must be explicitly accepted with compensating "
                "controls documented."
            ),
            "review_period": (
                "Annual review of backup encryption standards. Quarterly "
                "review of integrity test completion rates."
            ),
            "compensating_controls_required": [
                "Physical security controls for all backup media storage locations.",
                "Documented chain of custody for physical backup media in transit.",
                "Monitoring for unauthorized access to backup storage locations.",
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
                "control_id": "CP-9",
                "control_name": "System Backup",
                "context_note": (
                    "Here is another way to look at this: CP-9 addresses "
                    "backup frequency, testing, and protection — including "
                    "separate storage of backup copies and protection from "
                    "unauthorized modification. CP-9(8) specifically requires "
                    "cryptographic protection of backup information."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=CP-9"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_42", "CIS_18:chunk_82"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0015",
        "source_type": "core",
        "category": "data_protection",
        "source_doc": "SME_interview_20260515",
        "source_section": "Backup encryption — key separation and transit encryption gaps",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Critical system backups shall be encrypted and tested for '
            'integrity on a regular basis."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0016 ── Algorithm specification consistency (nuanced) ──────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Sensitive data shall be encrypted using approved cryptographic algorithms."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.DS-01",
                "confidence": 0.88,
                "rationale": (
                    "PR.DS-01 requires data at rest to be protected. "
                    "The use of approved cryptographic algorithms is the "
                    "technical implementation mechanism for this protection requirement."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG2",
                "category": "CIS 3.11",
                "confidence": 0.84,
                "rationale": (
                    "CIS 3.11 requires encrypting sensitive data at rest. "
                    "Algorithm approval is a prerequisite for meeting this "
                    "requirement with meaningful security assurance."
                ),
            },
        ],
        "gaps_identified": [
            (
                "'Approved cryptographic algorithms' is undefined — no list "
                "of approved algorithms is maintained or referenced. Without "
                "a defined approved algorithm list, each system owner determines "
                "compliance independently, resulting in environments where "
                "AES-256, AES-128, and deprecated 3DES coexist as 'approved.'"
            ),
            (
                "No minimum key strength specified. Algorithm approval without "
                "a key strength requirement permits weak implementations — "
                "RSA-1024 and AES-128 are technically strong algorithms at "
                "insufficient key lengths."
            ),
            (
                "No process for reviewing and updating the approved algorithm "
                "list as cryptographic standards evolve. NIST periodically "
                "deprecates algorithms — SHA-1 and 3DES are documented examples. "
                "A static approval list without a review process becomes a "
                "legacy liability."
            ),
            (
                "No inventory of current algorithms in use across systems. "
                "Without an algorithm inventory, compliance cannot be verified "
                "and deprecated algorithms cannot be identified for remediation."
            ),
        ],
        "remediation_suggestions": [
            (
                "Publish and maintain an approved algorithm list: AES-256 "
                "for symmetric encryption, RSA-2048 minimum for asymmetric "
                "encryption, SHA-256 minimum for hashing. Reference NIST FIPS "
                "140-3 and NIST SP 800-131A for current approved algorithms."
            ),
            (
                "Conduct an algorithm inventory: all systems must document their "
                "current encryption algorithm and key strength. Inventory must "
                "be reviewed annually and after any cryptographic standard update."
            ),
            (
                "Define a deprecation process: when an algorithm is removed "
                "from the approved list, affected systems are identified, "
                "a migration plan is created, and remediation is completed "
                "within a defined timeline."
            ),
            (
                "Add a sunset review cycle: the approved algorithm list is "
                "reviewed annually against current NIST guidance. Any deprecated "
                "algorithms identified in use trigger a remediation finding."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undefined algorithm approval and absent algorithm inventory "
                "result in encryption implementations ranging from adequate "
                "to critically weak across the same environment — with no "
                "mechanism to identify or remediate the weak implementations."
            ),
            "likelihood": (
                "Moderate — algorithm inconsistency is discovered in most "
                "organizations that have grown through acquisition or have "
                "legacy systems not updated during cryptographic standard changes."
            ),
            "impact": (
                "High — deprecated or weak algorithms may be actively exploitable. "
                "3DES and RC4 have documented practical attacks. "
                "RSA-1024 is considered breakable by nation-state actors."
            ),
            "risk_owner_role": (
                "CISO or Data Security program owner with authority over "
                "cryptographic standards and the approved algorithm list."
            ),
            "acceptance_rationale_guidance": (
                "Document: all known deprecated algorithms currently in use, "
                "which systems are affected, technical constraints preventing "
                "immediate migration, and a committed migration timeline. "
                "Accepting deprecated algorithm risk without a migration plan "
                "is not auditably defensible."
            ),
            "review_period": (
                "Annual review of approved algorithm list against NIST guidance. "
                "Immediate review when NIST issues deprecation guidance "
                "for any algorithm currently in the approved list."
            ),
            "compensating_controls_required": [
                "Network access controls limiting exposure of systems using deprecated algorithms.",
                "Enhanced monitoring on systems identified as using deprecated algorithms.",
                "Algorithm inventory maintained and reviewed quarterly.",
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
                "control_id": "SC-13",
                "control_name": "Cryptographic Protection",
                "context_note": (
                    "Here is another way to look at this: SC-13 requires "
                    "implementing cryptographic uses and the type of cryptography "
                    "required for each use in accordance with applicable laws, "
                    "executive orders, and FIPS standards — providing the "
                    "standards reference and review process this control lacks."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=SC-13"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_41", "CIS_18:chunk_24"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0016",
        "source_type": "core",
        "category": "data_protection",
        "source_doc": "SME_interview_20260515",
        "source_section": "Cryptographic algorithm specification — undefined approval and legacy algorithm gaps",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Sensitive data shall be encrypted using approved cryptographic algorithms."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0017 ── MFP/Printer handling PHI (tricky) ──────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "All systems storing, processing, or transmitting protected health "
            "information shall implement appropriate access controls, encryption, "
            "and audit logging."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.DS-01",
                "confidence": 0.86,
                "rationale": (
                    "PR.DS-01 requires data at rest to be protected. PHI stored "
                    "in multifunction printer internal memory and hard drives "
                    "is data at rest subject to this protection requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0",
                "function": "IDENTIFY",
                "category": "ID.AM-01",
                "confidence": 0.82,
                "rationale": (
                    "ID.AM-01 requires inventories of hardware to be maintained. "
                    "Multifunction printers processing PHI must appear in the "
                    "asset inventory as PHI-scope systems to be governed by "
                    "this control."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG1",
                "category": "CIS 1.1",
                "confidence": 0.81,
                "rationale": (
                    "CIS 1.1 requires establishing and maintaining a hardware "
                    "asset inventory. Printers are systematically excluded from "
                    "PHI-scope hardware inventories, making this control "
                    "unenforceable against them."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Multifunction printers and print servers processing PHI are "
                "almost universally excluded from 'systems' scope despite "
                "storing PHI in internal memory and hard drives. Printers "
                "are treated as office equipment rather than PHI-processing "
                "systems — a category error that creates a documented compliance gap."
            ),
            (
                "Printer internal storage retains print job history. PHI "
                "printed through a multifunction device is stored in the "
                "printer's internal memory or hard drive and can be "
                "forensically recovered. This storage is rarely encrypted "
                "and almost never sanitized at device end of life."
            ),
            (
                "Print jobs are transmitted over the network in cleartext by "
                "default. Most print protocols (LPD, RAW port 9100) transmit "
                "print data unencrypted. PHI in a print job traverses the "
                "network without the protections applied to other PHI transmissions."
            ),
            (
                "Default administrative credentials on network printers are "
                "rarely changed. Network-connected printers with default admin "
                "credentials are accessible to any user on the network segment — "
                "providing access to stored print jobs and device configuration."
            ),
            (
                "Printers are excluded from vulnerability scanning and patch "
                "management. Printer firmware vulnerabilities are documented "
                "and exploitable — but printers are rarely included in "
                "the vulnerability management program scope."
            ),
            (
                "No audit logging of print jobs containing PHI. HIPAA "
                "audit requirements apply to PHI access — printing PHI "
                "is a PHI access event that leaves no audit trail "
                "under standard printer configurations."
            ),
        ],
        "remediation_suggestions": [
            (
                "Expand 'systems' scope explicitly to include multifunction "
                "printers and print servers processing PHI. Add to PHI-scope "
                "hardware inventory and subject to all PHI system requirements."
            ),
            (
                "Enable printer hard drive encryption on all PHI-processing "
                "devices. Implement secure print release (user must authenticate "
                "at the printer before documents are printed) to prevent "
                "PHI from being left in output trays."
            ),
            (
                "Implement encrypted print protocols: IPP over TLS or "
                "IPPS for all PHI print jobs. Disable cleartext print "
                "protocols (LPD, RAW 9100) on PHI-processing printers."
            ),
            (
                "Change default administrative credentials on all network "
                "printers. Include printers in vulnerability scanning scope "
                "and firmware update program."
            ),
            (
                "Implement media sanitization for printer hard drives at "
                "device end of life. NIST SP 800-88 guidance applies to "
                "printer storage media the same as server storage media."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Multifunction printers processing PHI represent an ungoverned "
                "PHI system — storing PHI unencrypted, transmitting it in cleartext, "
                "retaining print history forensically recoverable, and operating "
                "with default credentials outside the security program scope."
            ),
            "likelihood": (
                "High — printer PHI exposure is a documented and prevalent "
                "gap. Physical access to printers is rarely controlled, "
                "and cleartext print protocols are the default configuration "
                "on most enterprise printer fleets."
            ),
            "impact": (
                "High — PHI exposure through printer hard drives, cleartext "
                "transmission, and output tray abandonment meets the definition "
                "of a HIPAA breach. Printer end-of-life without sanitization "
                "creates a persistent exposure risk after device disposal."
            ),
            "risk_owner_role": (
                "CISO with IT Operations as co-owner. Compliance and Privacy "
                "Officer must be informed given HIPAA breach implications."
            ),
            "acceptance_rationale_guidance": (
                "Document: all network printers processing PHI, current encryption "
                "and credential status for each, and a remediation timeline. "
                "Printer PHI exposure is a HIPAA Security Rule compliance "
                "requirement — acceptance requires explicit Privacy Officer "
                "and CISO sign-off."
            ),
            "review_period": (
                "Annual review of printer inventory and PHI-processing scope. "
                "Immediate review when printers are added, replaced, or decommissioned."
            ),
            "compensating_controls_required": [
                "Secure print release enabled on all printers in PHI-processing areas.",
                "Physical access controls for printer rooms in PHI processing areas.",
                "Printer hard drive sanitization documented in device decommission procedure.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "cross_domain_inferences": [
            {
                "domain": "Physical Security",
                "description": (
                    "PHI printed without secure print release is left in printer "
                    "output trays in common areas — an uncontrolled physical "
                    "disclosure of PHI to any passerby. This is a Physical "
                    "Security gap, not a technical one, and requires physical "
                    "access controls and secure print release as dual mitigations."
                ),
                "frameworks": [
                    "NIST CSF 2.0 PR.AA-06",
                    "CIS 18 CIS 1.1",
                ],
                "confidence": 0.73,
                "rationale": (
                    "Control text covers systems storing, processing, or "
                    "transmitting PHI. Printing is a PHI processing event "
                    "that results in physical PHI — the physical output is "
                    "within scope of the control's intent but requires "
                    "physical security controls not addressed by the "
                    "technical control language."
                ),
                "label": "high_confidence_inference",
            }
        ],
        "supplemental_references": [
            {
                "framework": "NIST 800-53 Rev 5",
                "control_id": "MP-6",
                "control_name": "Media Sanitization",
                "context_note": (
                    "Here is another way to look at this: MP-6 requires "
                    "sanitizing information system media before disposal or "
                    "reuse — directly applicable to printer hard drives "
                    "containing PHI print history. NIST SP 800-88 provides "
                    "the media sanitization methodology for printer storage."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=MP-6"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_41", "CIS_18:chunk_9"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0017",
        "source_type": "core",
        "category": "data_protection",
        "source_doc": "SME_interview_20260515",
        "source_section": "MFP/Printer PHI — systematic exclusion from PHI system scope",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"All systems storing, processing, or transmitting protected health '
            "information shall implement appropriate access controls, encryption, "
            'and audit logging."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0018 ── Encryption in transit / TLS (straightforward) ──────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Data in transit shall be protected using encryption."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.DS-02",
                "confidence": 0.92,
                "rationale": (
                    "PR.DS-02 directly requires the confidentiality, integrity, "
                    "and availability of data in transit to be protected. "
                    "Encryption in transit is the primary mechanism for this protection."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG1",
                "category": "CIS 3.10",
                "confidence": 0.94,
                "rationale": (
                    "CIS 3.10 directly requires encrypting sensitive data in "
                    "transit — exact alignment with this control's stated requirement."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No minimum TLS version specified. 'Encryption' without a version "
                "requirement permits TLS 1.0 and 1.1, both of which have known "
                "vulnerabilities (POODLE, BEAST). TLS 1.2 minimum should be "
                "specified; TLS 1.3 should be the target."
            ),
            (
                "No certificate management process defined. Expired certificates, "
                "self-signed certificates, and certificates with weak signature "
                "algorithms (SHA-1) all satisfy 'encrypted in transit' while "
                "providing materially weaker protection or generating warnings "
                "that users learn to ignore."
            ),
            (
                "Internal network traffic (east-west) is commonly excluded. "
                "'Data in transit' is interpreted as external traffic only — "
                "internal service-to-service communication carrying sensitive "
                "data is frequently unencrypted."
            ),
            (
                "No protocol downgrade protection specified. Without requiring "
                "HSTS and disabling weak cipher suites, encrypted connections "
                "can be downgraded to weaker encryption or cleartext by "
                "man-in-the-middle attackers."
            ),
        ],
        "remediation_suggestions": [
            (
                "Specify minimum protocol version: TLS 1.2 minimum required "
                "immediately, TLS 1.3 target within a defined timeline. "
                "TLS 1.0 and 1.1 must be explicitly disabled."
            ),
            (
                "Define certificate management requirements: certificates from "
                "approved CAs only, minimum RSA-2048 or ECDSA-256, SHA-256 "
                "signature minimum, 1-year maximum validity, and automated "
                "renewal process."
            ),
            (
                "Explicitly include east-west traffic: internal service-to-service "
                "communication carrying sensitive data must be encrypted. "
                "mTLS should be specified for service mesh environments."
            ),
            (
                "Require protocol downgrade protection: HSTS with minimum "
                "1-year max-age for all HTTPS endpoints. Weak cipher suites "
                "must be disabled on all TLS endpoints."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unspecified TLS version requirements and absent certificate "
                "management allow encryption implementations ranging from "
                "adequate to critically weak — with no mechanism to identify "
                "or remediate the weak implementations."
            ),
            "likelihood": (
                "Moderate — TLS version inconsistency and certificate management "
                "gaps are common in large organizations with legacy systems "
                "and distributed certificate ownership."
            ),
            "impact": (
                "High — cleartext or weakly encrypted data in transit is "
                "interceptable by network-positioned attackers. Internal "
                "traffic is particularly vulnerable to insider threats "
                "and lateral-moving attackers."
            ),
            "risk_owner_role": (
                "CISO or Network Security program owner with authority over "
                "TLS standards and certificate management infrastructure."
            ),
            "acceptance_rationale_guidance": (
                "Document: current TLS versions in use across all systems, "
                "certificate management process, and a timeline to remediate "
                "legacy TLS 1.0/1.1 endpoints. East-west unencrypted traffic "
                "must be inventoried and accepted individually."
            ),
            "review_period": (
                "Annual review. Immediate review when new TLS vulnerabilities "
                "are published or NIST deprecates cipher suites."
            ),
            "compensating_controls_required": [
                "Network monitoring for cleartext sensitive data transmission.",
                "Certificate expiry monitoring with alerting before expiry.",
                "TLS version scan of all external endpoints quarterly.",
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
                "control_id": "SC-8",
                "control_name": "Transmission Confidentiality and Integrity",
                "context_note": (
                    "Here is another way to look at this: SC-8 requires "
                    "implementing cryptographic mechanisms to prevent unauthorized "
                    "disclosure and modification of transmissions. SC-8(1) "
                    "specifically requires cryptographic protection — providing "
                    "the protocol specification and certificate management "
                    "requirements this control omits."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=SC-8"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_42", "CIS_18:chunk_25"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0018",
        "source_type": "core",
        "category": "data_protection",
        "source_doc": "best_practice_20260515",
        "source_section": "Encryption in transit — TLS version and certificate management gaps",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Data in transit shall be protected using encryption."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0019 ── Data retention and disposal (nuanced) ──────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Data shall be retained in accordance with applicable legal and "
            "regulatory requirements and securely disposed of when no longer needed."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.DS-01",
                "confidence": 0.81,
                "rationale": (
                    "PR.DS-01 requires data at rest to be protected — including "
                    "through its lifecycle to disposal. Data retained beyond "
                    "its requirement is data at rest with no business justification."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG1",
                "category": "CIS 3.4",
                "confidence": 0.91,
                "rationale": (
                    "CIS 3.4 directly requires enforcing data retention. "
                    "Defined retention periods and disposal requirements are "
                    "the core of CIS 3.4 compliance."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG1",
                "category": "CIS 3.5",
                "confidence": 0.88,
                "rationale": (
                    "CIS 3.5 directly requires securely disposing of data — "
                    "exact alignment with the disposal requirement in this control."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Retention periods are undefined — 'applicable legal and regulatory "
                "requirements' without a published retention schedule leaves "
                "interpretation to individuals. HIPAA, SOX, PCI-DSS, and "
                "state privacy laws each have different retention requirements "
                "that must be mapped and communicated."
            ),
            (
                "No enforcement mechanism for purging data beyond retention period. "
                "'When no longer needed' without an automated or procedural "
                "purge process results in data persisting indefinitely. "
                "Organizations commonly discover data retained 5-10 years "
                "beyond legal requirements during breach investigations."
            ),
            (
                "Disposal method is unspecified. 'Securely disposed' without "
                "defining the method (overwrite, degauss, physical destruction) "
                "results in inconsistent disposal practices. NIST SP 800-88 "
                "provides the standard methodology that should be referenced."
            ),
            (
                "No distinction between data types with different retention "
                "requirements. A single control governing all data ignores "
                "the reality that HR records, financial data, PHI, and "
                "PCI card data each have distinct and different retention obligations."
            ),
        ],
        "remediation_suggestions": [
            (
                "Publish a data retention schedule: for each data type, define "
                "the retention period, the applicable regulatory requirement, "
                "and the disposal method. The schedule must be reviewed annually "
                "and updated when regulations change."
            ),
            (
                "Implement automated data purge: data systems must enforce "
                "retention periods programmatically where technically feasible. "
                "Where not feasible, a documented manual purge process with "
                "completion evidence must exist."
            ),
            (
                "Define disposal methods by media type referencing NIST SP 800-88: "
                "electronic data overwrite or cryptographic erase, hard drive "
                "degauss or physical destruction, and paper shredding standards."
            ),
            (
                "Segment retention requirements by data type: at minimum, "
                "separate schedules for PHI, financial records, HR data, "
                "payment card data, and general business records."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Data retained beyond legal requirements represents compounded "
                "regulatory risk — in a breach, every record retained beyond "
                "its required period is a potentially reportable record that "
                "should not have existed."
            ),
            "likelihood": (
                "High — data accumulation without purge enforcement is the "
                "norm. Most organizations discover significant over-retention "
                "when they first implement a data retention audit."
            ),
            "impact": (
                "High — over-retained data expands breach scope, regulatory "
                "reporting obligations, and litigation exposure. GDPR and "
                "CCPA impose specific penalties for retention beyond legal periods."
            ),
            "risk_owner_role": (
                "CISO, Legal, and Compliance as co-owners. Retention requirements "
                "are a legal obligation — Legal must set the schedule, "
                "CISO must enforce it technically."
            ),
            "acceptance_rationale_guidance": (
                "Document: current retention periods for each data type, "
                "known over-retention, purge enforcement mechanism status, "
                "and a committed timeline to implementing automated purge. "
                "Legal review of the retention schedule is a prerequisite "
                "for defensible acceptance."
            ),
            "review_period": (
                "Annual review of retention schedule against current regulatory "
                "requirements. Quarterly review of purge completion metrics."
            ),
            "compensating_controls_required": [
                "Manual retention audit for high-risk data types (PHI, PCI) quarterly.",
                "Legal hold process that suspends automated purge for litigation-relevant data.",
                "Third-party data sharing contracts include retention and disposal requirements.",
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
                "control_id": "SI-12",
                "control_name": "Information Management and Retention",
                "context_note": (
                    "Here is another way to look at this: SI-12 requires "
                    "managing and retaining information within the system and "
                    "information output in accordance with applicable laws — "
                    "providing the regulatory anchoring mechanism and retention "
                    "schedule requirement this control references but does not define."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=SI-12"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_41", "CIS_18:chunk_27"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0019",
        "source_type": "core",
        "category": "data_protection",
        "source_doc": "best_practice_20260515",
        "source_section": "Data retention — undefined schedule and absent purge enforcement",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Data shall be retained in accordance with applicable legal and '
            "regulatory requirements and securely disposed of when no longer needed.\""
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0020 ── DLP controls (nuanced) ─────────────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Data loss prevention controls shall be implemented to prevent "
            "unauthorized transmission of sensitive data."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.DS-02",
                "confidence": 0.82,
                "rationale": (
                    "PR.DS-02 requires data in transit to be protected. "
                    "DLP is the primary control mechanism for preventing "
                    "unauthorized sensitive data transmission."
                ),
            },
            {
                "framework": "NIST CSF 2.0",
                "function": "DETECT",
                "category": "DE.CM-09",
                "confidence": 0.79,
                "rationale": (
                    "DE.CM-09 requires computing hardware, software, and data "
                    "to be monitored for adverse events. DLP serves a detection "
                    "function — monitoring data transmission for policy violations."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG3",
                "category": "CIS 3.13",
                "confidence": 0.91,
                "rationale": (
                    "CIS 3.13 directly requires deploying a data loss prevention "
                    "solution — exact alignment with this control's stated requirement."
                ),
            },
        ],
        "gaps_identified": [
            (
                "'Implemented' does not specify scope. Email, web, endpoint, "
                "and cloud DLP each address different exfiltration vectors and "
                "require separate configurations. Without scope definition, "
                "DLP is commonly implemented on one channel while others "
                "remain unmonitored."
            ),
            (
                "DLP is frequently deployed in monitor-only mode to reduce "
                "false positives — effectively converting a 'prevent' control "
                "into an alerting control. 'Shall be implemented to prevent' "
                "must specify whether block mode is required or whether "
                "monitor mode with incident response is acceptable."
            ),
            (
                "Encrypted outbound channels bypass DLP inspection by default. "
                "Personal webmail (HTTPS), encrypted messaging applications, "
                "and cloud storage accessed over HTTPS are common exfiltration "
                "paths that evade DLP without SSL inspection."
            ),
            (
                "No incident response process for DLP alerts specified. DLP "
                "that generates alerts without a defined response process "
                "creates alert fatigue and uninvestigated findings — the worst "
                "outcome of a security control investment."
            ),
            (
                "Personal devices and shadow IT are not addressed. BYOD and "
                "unmanaged devices accessing organizational data are outside "
                "endpoint DLP scope and represent significant unmonitored "
                "exfiltration risk."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define DLP scope explicitly: email (inbound and outbound), "
                "web proxy, endpoint, and cloud access broker. Each channel "
                "requires a separate DLP policy mapped to sensitive data types."
            ),
            (
                "Define block vs. monitor mode by data type: highest sensitivity "
                "data (PII, PHI, PCI card data) in block mode. Lower sensitivity "
                "data in monitor mode with defined alert response SLA."
            ),
            (
                "Address encrypted channel inspection: SSL/TLS inspection for "
                "web DLP or a CASB solution for cloud storage must be deployed "
                "to prevent encrypted exfiltration from bypassing DLP."
            ),
            (
                "Define a DLP incident response process: alert triage SLA, "
                "escalation path, investigation procedure, and closure criteria. "
                "DLP without IR is detection theater."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Monitor-only DLP deployment and encrypted channel blind spots "
                "create a control that detects exfiltration after the fact — "
                "if alerts are investigated — rather than preventing it."
            ),
            "likelihood": (
                "Moderate — data exfiltration via encrypted channels and "
                "personal cloud storage is the dominant technique for "
                "insider threat and departing employee data theft."
            ),
            "impact": (
                "High — undetected or uninvestigated exfiltration results "
                "in data loss with no forensic trail. Regulatory reporting "
                "obligations may be triggered without awareness."
            ),
            "risk_owner_role": (
                "CISO or Data Security program owner in coordination with "
                "Security Operations responsible for DLP alert response."
            ),
            "acceptance_rationale_guidance": (
                "Document: DLP channels covered vs. excluded, operating mode "
                "(block vs. monitor) per channel, encrypted channel inspection "
                "status, and alert response SLA. Monitor-only DLP must be "
                "explicitly accepted as a detection control, not a prevention control."
            ),
            "review_period": (
                "Quarterly review of DLP alert volume, investigation completion "
                "rate, and false positive rate. Annual review of channel coverage."
            ),
            "compensating_controls_required": [
                "CASB or cloud access controls for unmanaged device access to organizational data.",
                "USB and removable media controls on all managed endpoints.",
                "Defined DLP alert triage SLA with management reporting for SLA breaches.",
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
                "control_id": "SI-3",
                "control_name": "Malicious Code Protection",
                "context_note": (
                    "Here is another way to look at this: while SI-3 addresses "
                    "malicious code, SC-7(10) addresses preventing exfiltration "
                    "of information and SI-12 addresses information management — "
                    "together providing the data exfiltration prevention framework "
                    "that DLP operationalizes."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=SC-7"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_42", "CIS_18:chunk_28"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0020",
        "source_type": "core",
        "category": "data_protection",
        "source_doc": "best_practice_20260515",
        "source_section": "DLP — monitor-only mode and encrypted channel blind spots",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Data loss prevention controls shall be implemented to prevent '
            'unauthorized transmission of sensitive data."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0021 ── Data minimization / minimum necessary (nuanced) ────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall collect and process only the minimum "
            "amount of personal data necessary for the specified purpose."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "GOVERN",
                "category": "GV.OC-03",
                "confidence": 0.84,
                "rationale": (
                    "GV.OC-03 requires legal and regulatory requirements regarding "
                    "cybersecurity and privacy to be understood and managed. "
                    "Data minimization is a HIPAA minimum necessary principle "
                    "and GDPR/CCPA requirement — a legal obligation under GV.OC-03."
                ),
            },
            {
                "framework": "NIST CSF 2.0",
                "function": "IDENTIFY",
                "category": "ID.AM-07",
                "confidence": 0.79,
                "rationale": (
                    "ID.AM-07 requires inventories of data and corresponding "
                    "metadata. Data minimization cannot be enforced without "
                    "knowing what data is collected — ID.AM-07 is the "
                    "prerequisite for this control."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG2",
                "category": "CIS 3.1",
                "confidence": 0.82,
                "rationale": (
                    "CIS 3.1 requires establishing and maintaining a data "
                    "management process. Data minimization is a data management "
                    "principle requiring an operational process to define and "
                    "enforce minimum collection."
                ),
            },
        ],
        "gaps_identified": [
            (
                "'Minimum necessary' is undefined. Without a defined process "
                "for determining what minimum necessary means for each specific "
                "use case, collection decisions are made individually and "
                "inconsistently. This is the HIPAA minimum necessary principle's "
                "most common implementation gap — the principle is stated "
                "without the process."
            ),
            (
                "No data flow documentation required. Minimum necessary cannot "
                "be evaluated without knowing what data is collected, where "
                "it flows, and for what purpose. Without data flow mapping, "
                "the control is applied to known flows only."
            ),
            (
                "No periodic review to verify continued alignment with "
                "minimum necessary. Data collection scope expands over time "
                "as features are added — without periodic review, collections "
                "that were minimal at implementation become excessive."
            ),
            (
                "Third-party data sharing is not addressed. Minimum necessary "
                "applies to data shared with vendors, business associates, "
                "and partners — not only to internal collection and processing."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define a minimum necessary determination process: for each "
                "data collection use case, document the purpose, the data "
                "elements collected, and the justification for each element. "
                "Collections without documented justification are out of scope."
            ),
            (
                "Require data flow documentation: all systems collecting "
                "personal data must document the data elements collected, "
                "processing purpose, retention period, and sharing relationships."
            ),
            (
                "Implement periodic collection review: annually review all "
                "data collection practices against current business purposes. "
                "Collections no longer aligned with documented purposes must "
                "be discontinued or re-justified."
            ),
            (
                "Add third-party scope: business associate agreements and "
                "data processing agreements must include minimum necessary "
                "provisions — vendors may only receive data necessary for "
                "their specific service delivery."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undefined minimum necessary determination results in data "
                "collection that exceeds what is legally permissible. "
                "Excess collection expands breach scope, regulatory reporting "
                "obligations, and liability for data that should never have "
                "been collected."
            ),
            "likelihood": (
                "High — data collection creep is the norm. Features collect "
                "additional data, business requirements expand, and minimum "
                "necessary reviews are deferred indefinitely."
            ),
            "impact": (
                "High — HIPAA minimum necessary violations, GDPR data "
                "minimization violations, and CCPA purpose limitation violations "
                "all carry regulatory penalty exposure. Excess data also "
                "expands breach severity and reporting scope."
            ),
            "risk_owner_role": (
                "CISO, Privacy Officer, and Legal as co-owners. Minimum "
                "necessary is a legal requirement with regulatory penalty "
                "exposure requiring Privacy Officer ownership."
            ),
            "acceptance_rationale_guidance": (
                "Document: current data collection inventory, known excess "
                "collections with justification or remediation plan, and "
                "a timeline to implement the minimum necessary determination "
                "process. Legal and Privacy Officer review is required "
                "before acceptance."
            ),
            "review_period": (
                "Annual review of data collection inventory against documented "
                "purposes. Triggered review when new data collection is proposed."
            ),
            "compensating_controls_required": [
                "Privacy impact assessment required before any new data collection.",
                "Data minimization training for product and engineering teams.",
                "Third-party data sharing contracts reviewed for minimum necessary provisions.",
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
                "control_id": "PT-3",
                "control_name": "Personally Identifiable Information Processing Purposes",
                "context_note": (
                    "Here is another way to look at this: PT-3 requires "
                    "identifying and documenting the specific purposes for "
                    "which personally identifiable information is processed — "
                    "providing the purpose documentation framework that makes "
                    "minimum necessary determination operationally enforceable."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=PT-3"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_17", "CIS_18:chunk_22"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0021",
        "source_type": "core",
        "category": "data_protection",
        "source_doc": "SME_interview_20260515",
        "source_section": "Data minimization — minimum necessary principle without determination process",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall collect and process only the minimum '
            'amount of personal data necessary for the specified purpose."'
        ),
        "assistant_content": "populated by writer",
    },
))


# ── BATCH RUNNER ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\nControlSense — Writing batch_core_002_data_protection")
    print(f"{'─' * 56}")
    success = 0
    for analysis_dict, metadata_dict in EXAMPLES:
        if validate_and_write(analysis_dict, metadata_dict):
            success += 1
    print(f"{'─' * 56}")
    print(f"Written: {success} / {len(EXAMPLES)}")
    print(f"\nRun python3 training/writer.py to verify total count.")
