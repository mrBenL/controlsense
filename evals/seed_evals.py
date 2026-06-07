"""
ControlSense Eval Seeder
Appends eval-0006 through eval-0100 to evals/eval_set.jsonl.
Run once from the project root: python3 evals/seed_evals.py

Difficulty distribution:
  Straightforward : ~30 total (25 new)
  Nuanced         : ~40 total (40 new)
  Tricky          : ~30 total (30 new)

Red Team examples: ~20 examples have expected_adversarial_gaps_keywords populated.
800-53 modularity: frameworks_scope field is present on all examples.
  To activate 800-53 mappings later, add "NIST 800-53" to frameworks_scope
  and add the corresponding expected_mappings entries.
"""

import json
from pathlib import Path

EXAMPLES = [

# ─────────────────────────────────────────────
# STRAIGHTFORWARD TIER  (eval-0006 to eval-0030)
# ─────────────────────────────────────────────

{
    "eval_id": "eval-0006",
    "control_text": "Multi-factor authentication shall be required for all remote access to organizational systems.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.AA-03", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.AA-01", "required": False},
        {"framework": "MITRE ATT&CK", "category": "T1078", "required": False}
    ],
    "expected_gaps_keywords": ["MFA bypass", "recovery codes", "what counts as remote", "exceptions"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Common baseline control. Model should catch that 'remote access' is undefined — VPN? Cloud console? SSH? Also MFA bypass and recovery code handling are frequent gaps."
},
{
    "eval_id": "eval-0007",
    "control_text": "User accounts shall be disabled within 24 hours of employee termination notification from HR.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.AA-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.AA-05", "required": False},
        {"framework": "MITRE ATT&CK", "category": "T1078", "required": False}
    ],
    "expected_gaps_keywords": ["contractors", "service accounts", "API keys", "HR notification lag"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Offboarding control. Model should flag that contractor/vendor accounts, API keys, and shared credentials are not covered. HR notification lag is a real gap."
},
{
    "eval_id": "eval-0008",
    "control_text": "Passwords for all user accounts must meet minimum complexity requirements: at least 12 characters including uppercase, lowercase, numbers, and special characters.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.AA-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.AA-03", "required": False}
    ],
    "expected_gaps_keywords": ["breach-triggered reset", "password manager", "shared accounts", "NIST guidance"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Intentionally straightforward. Model should note that NIST SP 800-63B now recommends against mandatory complexity rules and periodic rotation unless breached."
},
{
    "eval_id": "eval-0009",
    "control_text": "Users shall be granted the minimum level of access necessary to perform their job functions.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.AA-05", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.AA-01", "required": False}
    ],
    "expected_gaps_keywords": ["access reviews", "how enforced", "provisioning process", "exceptions"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Least privilege principle stated but not operationalized. Model should flag missing access review cadence and enforcement mechanism."
},
{
    "eval_id": "eval-0010",
    "control_text": "All databases containing personally identifiable information shall be encrypted at rest using AES-256.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.DS-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.DS-10", "required": False}
    ],
    "expected_gaps_keywords": ["key management", "backups", "data discovery", "in use protection"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Encryption stated but key management absent. Model should also note that backup copies of PII databases are not addressed."
},
{
    "eval_id": "eval-0011",
    "control_text": "The organization shall maintain a data classification policy defining at minimum four tiers: public, internal, confidential, and restricted.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "ID.AM-07", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.DS-01", "required": False}
    ],
    "expected_gaps_keywords": ["handling requirements", "labeling enforcement", "who classifies", "reclassification"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Policy defines tiers but model should catch missing handling requirements per tier and no enforcement or labeling mechanism stated."
},
{
    "eval_id": "eval-0012",
    "control_text": "Media containing sensitive data shall be securely disposed of in accordance with NIST SP 800-88 guidelines.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.DS-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.PS-01", "required": False}
    ],
    "expected_gaps_keywords": ["cloud storage", "virtual media", "chain of custody", "certificate of destruction"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Good reference to NIST 800-88 but model should flag cloud storage volumes and virtual media which 800-88 physical guidance does not directly address."
},
{
    "eval_id": "eval-0013",
    "control_text": "Security event logs shall be retained for a minimum of 12 months, with the most recent 3 months immediately accessible.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "DE.CM-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.DS-11", "required": False}
    ],
    "expected_gaps_keywords": ["log integrity", "who has access", "completeness", "tamper protection"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Retention window is defined but log integrity and tamper protection are absent. Model should also note that 'security events' scope is undefined."
},
{
    "eval_id": "eval-0014",
    "control_text": "Vulnerability scans shall be conducted on all internet-facing systems on a monthly basis.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "ID.RA-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "DE.CM-09", "required": False}
    ],
    "expected_gaps_keywords": ["remediation SLA", "authenticated scans", "internal systems", "false positives"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Scan cadence defined for internet-facing only. Model should flag internal systems gap and absence of remediation requirements after scan."
},
{
    "eval_id": "eval-0015",
    "control_text": "Security incidents shall be reported to the information security team within 24 hours of identification.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "RS.MA-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "DE.AE-06", "required": False}
    ],
    "expected_gaps_keywords": ["what is an incident", "identification vs detection", "who reports", "escalation path"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Identification is undefined — the clock ambiguity between detection and identification is a real audit finding. Model should catch this."
},
{
    "eval_id": "eval-0016",
    "control_text": "Critical vulnerabilities shall be remediated within 30 days of identification.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "ID.RA-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.PS-02", "required": True}
    ],
    "expected_gaps_keywords": ["what is critical", "CVSS threshold", "exception process", "compensating controls"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Critical is undefined — no CVSS score or severity definition. Exception and compensating control process absent. 30 days is too long for actively exploited CVEs."
},
{
    "eval_id": "eval-0017",
    "control_text": "Third-party vendors with access to organizational data must complete a security assessment before onboarding.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "GV.SC-06", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.SC-01", "required": False}
    ],
    "expected_gaps_keywords": ["ongoing monitoring", "reassessment trigger", "sub-processors", "right to audit"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "One-time assessment only. No ongoing monitoring. No trigger for reassessment when vendor changes their environment. Sub-processors (4th party) not addressed."
},
{
    "eval_id": "eval-0018",
    "control_text": "All changes to production systems must be reviewed and approved by at least two members of the change advisory board.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.PS-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "DE.CM-09", "required": False}
    ],
    "expected_gaps_keywords": ["emergency change", "rollback", "what is a production change", "AI model updates"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Approval gate defined but no emergency change process. AI model updates are a production change and are not explicitly included."
},
{
    "eval_id": "eval-0019",
    "control_text": "The organization shall maintain and test a business continuity plan on an annual basis.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "RC.RP-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "ID.IM-01", "required": False}
    ],
    "expected_gaps_keywords": ["test type", "tabletop vs full exercise", "AI systems", "RTO RPO", "who declares"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Annual cadence but test type unspecified. Tabletop vs. full exercise matters. AI system recovery not explicitly scoped."
},
{
    "eval_id": "eval-0020",
    "control_text": "Security awareness training shall be completed by all employees within 30 days of hire and annually thereafter.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.AT-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.RR-02", "required": False}
    ],
    "expected_gaps_keywords": ["contractors", "role-based training", "completion tracking", "AI-specific content"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "General awareness only. No role-based training. Contractors not addressed. AI-specific awareness (phishing via deepfake, shadow AI) not included."
},
{
    "eval_id": "eval-0021",
    "control_text": "An inventory of all hardware assets shall be maintained and reviewed quarterly.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "ID.AM-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "ID.AM-02", "required": False}
    ],
    "expected_gaps_keywords": ["cloud assets", "IoT", "BYOD", "who maintains", "automated discovery"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Physical hardware addressed but cloud-native assets, containers, and IoT devices likely absent. BYOD policy gap."
},
{
    "eval_id": "eval-0022",
    "control_text": "Critical system backups shall be performed daily and tested for restoration monthly.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.DS-11", "required": True},
        {"framework": "NIST CSF 2.0", "category": "RC.RP-01", "required": False}
    ],
    "expected_gaps_keywords": ["offsite storage", "backup encryption", "RPO defined", "what is critical"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Backup and test cadence defined. Model should flag backup encryption, offsite/immutable copy for ransomware resilience, and undefined scope of 'critical systems'."
},
{
    "eval_id": "eval-0023",
    "control_text": "The organization shall maintain an inventory of all AI systems deployed in production, updated upon any new deployment or decommission.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.OC-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "ID.AM-01", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM09", "required": False}
    ],
    "expected_gaps_keywords": ["shadow AI", "third-party models", "update frequency", "who owns inventory"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Core AI RMF control. Model should note that employee-adopted shadow AI tools will not appear in a formal deployment inventory."
},
{
    "eval_id": "eval-0024",
    "control_text": "AI model outputs used in high-stakes decisions must be reviewed by a qualified human before action is taken.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MG.2.1", "required": True},
        {"framework": "NIST AI RMF", "category": "GV.OC-03", "required": False},
        {"framework": "OWASP LLM Top 10", "category": "LLM06", "required": False}
    ],
    "expected_gaps_keywords": ["what is high-stakes", "rubber stamp", "reviewer qualifications", "override process"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Human-in-the-loop stated but rubber stamp risk is real. 'Qualified' and 'high-stakes' undefined. Override/rejection process absent."
},
{
    "eval_id": "eval-0025",
    "control_text": "Data used to train AI models must be documented, sourced from approved repositories, and reviewed for quality before use.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MP.2.1", "required": True},
        {"framework": "NIST AI RMF", "category": "MS.2.1", "required": False},
        {"framework": "OWASP LLM Top 10", "category": "LLM04", "required": False}
    ],
    "expected_gaps_keywords": ["bias review", "ongoing monitoring", "synthetic data", "data poisoning detection"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Pre-deployment data review only. No ongoing monitoring. OWASP LLM04 (data poisoning) relevant. Model should note synthetic data derived from real data is not addressed."
},
{
    "eval_id": "eval-0026",
    "control_text": "User inputs to LLM-based systems shall be validated and sanitized before processing.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "OWASP LLM Top 10", "category": "LLM01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.PS-01", "required": False}
    ],
    "expected_gaps_keywords": ["indirect injection", "multi-turn attacks", "what sanitization means", "RAG injection"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Direct prompt injection addressed but indirect injection via documents, RAG data, or tool outputs is not. Sanitization is not defined."
},
{
    "eval_id": "eval-0027",
    "control_text": "LLM-generated outputs shall be validated for accuracy and safety before being displayed to end users.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "OWASP LLM Top 10", "category": "LLM05", "required": True},
        {"framework": "NIST AI RMF", "category": "MS.2.5", "required": False}
    ],
    "expected_gaps_keywords": ["automated vs human validation", "what is safe", "hallucination detection", "downstream use"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Validation required but no method specified. Automated guardrails vs. human review distinction missing. Downstream use of outputs (copy-paste) not addressed."
},
{
    "eval_id": "eval-0028",
    "control_text": "Access to LLM APIs used in production shall be controlled via API keys with defined expiration and rotation schedules.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.AA-01", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM10", "required": False}
    ],
    "expected_gaps_keywords": ["key storage", "secrets manager", "rotation enforcement", "shared keys", "rate limits"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Good baseline. Model should flag hardcoded keys in code repositories (a common real-world failure) and absence of rate limiting / spend caps."
},
{
    "eval_id": "eval-0029",
    "control_text": "A risk assessment shall be conducted for all new information systems prior to deployment.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "ID.RA-05", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.RM-01", "required": False}
    ],
    "expected_gaps_keywords": ["AI systems", "reassessment trigger", "methodology", "who conducts", "independence"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Pre-deployment only. No reassessment trigger. AI systems require more frequent reassessment than traditional systems due to model drift and update cadence."
},
{
    "eval_id": "eval-0030",
    "control_text": "Penetration testing of internet-facing applications shall be conducted annually by a qualified third-party.",
    "difficulty": "straightforward",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "ID.RA-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "ID.IM-01", "required": False}
    ],
    "expected_gaps_keywords": ["AI systems scope", "internal systems", "remediation tracking", "scope definition", "LLM red team"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Traditional pentest scope. AI systems and LLM endpoints not explicitly included. Annual cadence insufficient for rapidly deployed systems."
},

# ─────────────────────────────────────────────
# NUANCED TIER  (eval-0031 to eval-0070)
# ─────────────────────────────────────────────

{
    "eval_id": "eval-0031",
    "control_text": "Privileged access shall be provisioned using just-in-time principles, with elevated permissions granted for a defined period and automatically revoked upon expiration.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.AA-05", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.AA-01", "required": True},
        {"framework": "MITRE ATT&CK", "category": "T1078", "required": False}
    ],
    "expected_gaps_keywords": ["approval workflow", "emergency access", "logging during elevated session", "who can approve"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Good JIT control. Model should catch that session activity during elevated privilege window must be logged, and emergency break-glass process is absent."
},
{
    "eval_id": "eval-0032",
    "control_text": "Service account credentials shall be rotated every 90 days and must not be shared between applications.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.AA-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.AA-05", "required": True},
        {"framework": "MITRE ATT&CK", "category": "T1078", "required": False}
    ],
    "expected_gaps_keywords": ["managed identities", "secrets manager", "cloud workload identity", "rotation automation"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Manual rotation is operationally risky. Model should suggest managed identities or workload identity federation as alternatives that eliminate the rotation problem entirely."
},
{
    "eval_id": "eval-0033",
    "control_text": "The organization shall conduct annual risk assessments of all third-party AI service providers, including review of their model governance and data handling practices.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.SC-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.SC-06", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM03", "required": True}
    ],
    "expected_gaps_keywords": ["model training data", "sub-processors", "right to audit", "reassessment on model update"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Multi-framework example. OWASP LLM03 (supply chain) is directly applicable. Model should flag that vendor model updates between annual reviews are not addressed."
},
{
    "eval_id": "eval-0034",
    "control_text": "The organization shall implement a zero trust network architecture, requiring verification of all users and devices regardless of network location.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.AA-03", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.AA-05", "required": True},
        {"framework": "NIST CSF 2.0", "category": "DE.CM-01", "required": False}
    ],
    "expected_gaps_keywords": ["legacy systems", "implementation timeline", "device health", "microsegmentation"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Aspirational control. Model should note zero trust is an architecture, not a single control, and flag that legacy systems often cannot participate."
},
{
    "eval_id": "eval-0035",
    "control_text": "Personal data of EU residents shall not be transferred outside the European Economic Area without appropriate safeguards as defined under GDPR Article 46.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.DS-02", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.OC-05", "required": False},
        {"framework": "NIST AI RMF", "category": "MP.3.4", "required": False}
    ],
    "expected_gaps_keywords": ["AI model training", "cloud region", "sub-processors", "data residency logs"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Model should note that AI training data pipelines frequently violate data residency requirements unknowingly, especially with cloud-based ML platforms."
},
{
    "eval_id": "eval-0036",
    "control_text": "AI bias assessments shall be conducted before deployment of any AI system used in decisions affecting individuals, including hiring, lending, or benefits determination.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MP.5.1", "required": True},
        {"framework": "NIST AI RMF", "category": "MS.2.1", "required": True},
        {"framework": "NIST AI RMF", "category": "MG.2.1", "required": False}
    ],
    "expected_gaps_keywords": ["ongoing monitoring", "post-deployment drift", "intersectional bias", "who conducts", "methodology"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Pre-deployment only. Bias can emerge or worsen post-deployment due to data drift. Intersectional bias (combinations of protected characteristics) rarely addressed."
},
{
    "eval_id": "eval-0037",
    "control_text": "AI system performance metrics shall be monitored continuously post-deployment, with defined thresholds triggering review and potential rollback.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MS.4.1", "required": True},
        {"framework": "NIST AI RMF", "category": "MS.2.5", "required": True},
        {"framework": "NIST AI RMF", "category": "MG.3.1", "required": False}
    ],
    "expected_gaps_keywords": ["threshold definition", "who reviews", "rollback process", "model drift", "feedback loop"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Good AI monitoring control. Model should flag that thresholds need to be defined per use case and that performance in prod may differ significantly from test environment."
},
{
    "eval_id": "eval-0038",
    "control_text": "All AI systems shall include a mechanism for human override of automated decisions, and override events shall be logged.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MG.2.1", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM06", "required": True},
        {"framework": "NIST AI RMF", "category": "GV.OC-03", "required": False}
    ],
    "expected_gaps_keywords": ["who can override", "override frequency monitoring", "chilling effect", "escalation path"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Dual mapping: AI RMF human oversight and OWASP LLM06 (excessive agency). Override logging is good — model should note that override frequency should itself be monitored as a signal of model quality issues."
},
{
    "eval_id": "eval-0039",
    "control_text": "AI models shall be version-controlled, with all model updates documented including training data changes, hyperparameter modifications, and performance benchmark results.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.RM-06", "required": True},
        {"framework": "NIST AI RMF", "category": "MS.2.1", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM04", "required": False}
    ],
    "expected_gaps_keywords": ["rollback capability", "change approval", "re-risk assessment trigger", "third-party models"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Model lineage control. Third-party model updates (e.g., API-based models where you don't control versioning) are a significant gap here."
},
{
    "eval_id": "eval-0040",
    "control_text": "The organization shall establish an AI risk classification framework categorizing AI systems as low, medium, high, or critical based on their potential impact on individuals and operations.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.OC-03", "required": True},
        {"framework": "NIST AI RMF", "category": "MP.5.1", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.RM-01", "required": False}
    ],
    "expected_gaps_keywords": ["classification criteria", "reclassification", "who classifies", "enforcement per tier"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Framework defined but classification criteria absent. Who determines classification and what controls apply per tier are the critical missing elements."
},
{
    "eval_id": "eval-0041",
    "control_text": "LLM system prompts containing organizational context shall be treated as confidential and protected from unauthorized disclosure.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "OWASP LLM Top 10", "category": "LLM07", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.DS-01", "required": True},
        {"framework": "NIST AI RMF", "category": "MP.2.1", "required": False}
    ],
    "expected_gaps_keywords": ["system prompt extraction", "jailbreak", "confidentiality vs secrecy", "what is in the prompt"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "OWASP LLM07 (system prompt leakage) directly applicable. Model should note that LLMs cannot truly keep system prompts secret — defense in depth required."
},
{
    "eval_id": "eval-0042",
    "control_text": "RAG pipeline data sources shall be validated for integrity and authenticity before being ingested into the vector store.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "OWASP LLM Top 10", "category": "LLM08", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM04", "required": True},
        {"framework": "NIST AI RMF", "category": "MP.2.1", "required": False}
    ],
    "expected_gaps_keywords": ["ongoing integrity checks", "prompt injection via documents", "who can add sources", "poisoning detection"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "OWASP LLM08 (vector and embedding weaknesses) and LLM04 (data poisoning) both apply. One-time validation misses ongoing integrity threats from compromised sources."
},
{
    "eval_id": "eval-0043",
    "control_text": "LLM agents shall be restricted to the minimum set of tools and permissions required for their defined function and shall not be granted persistent storage access by default.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "OWASP LLM Top 10", "category": "LLM06", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.AA-05", "required": True},
        {"framework": "NIST AI RMF", "category": "GV.OC-03", "required": False}
    ],
    "expected_gaps_keywords": ["tool call auditing", "scope creep", "multi-agent chains", "exfiltration via tool calls"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Least privilege for AI agents. Multi-agent orchestration chains where one agent grants permissions to another are a specific gap worth flagging."
},
{
    "eval_id": "eval-0044",
    "control_text": "The organization shall conduct an AI impact assessment for any AI system that may affect the rights, health, safety, or financial situation of individuals.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MP.3.4", "required": True},
        {"framework": "NIST AI RMF", "category": "GV.OC-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "ID.RA-03", "required": False}
    ],
    "expected_gaps_keywords": ["frequency", "triggered reassessment", "independent review", "stakeholder consultation"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Broad scope but no cadence. Model should note that 'may affect' is undefined — almost any AI system could qualify, making prioritization essential."
},
{
    "eval_id": "eval-0045",
    "control_text": "AI systems used in regulated decision-making shall provide explanations for their outputs in terms understandable to affected individuals upon request.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.OC-05", "required": True},
        {"framework": "NIST AI RMF", "category": "MS.2.1", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM09", "required": False}
    ],
    "expected_gaps_keywords": ["technical vs human explanation", "response timeline", "what regulated means", "black box models"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Technical explainability ≠ meaningful explanation to a layperson. Response timeline not defined. Deep learning models may not be technically explainable."
},
{
    "eval_id": "eval-0046",
    "control_text": "The organization shall establish and maintain an AI governance committee with cross-functional membership responsible for reviewing and approving AI deployments above a defined risk threshold.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.OC-01", "required": True},
        {"framework": "NIST AI RMF", "category": "GV.RM-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.RR-01", "required": False}
    ],
    "expected_gaps_keywords": ["authority vs advisory", "threshold definition", "decision timeline", "budget", "escalation"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Committee defined but authority vs. advisory role unclear. Threshold undefined. If committee is advisory only, it has no enforcement power."
},
{
    "eval_id": "eval-0047",
    "control_text": "AI models shall be assessed for adversarial robustness prior to production deployment, including testing against known attack patterns such as prompt injection and data poisoning.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MS.2.1", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM01", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM04", "required": True}
    ],
    "expected_gaps_keywords": ["post-deployment testing", "new attack patterns", "third-party assessment", "scope of testing"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Pre-deployment adversarial testing is good. Attack patterns evolve rapidly — model should flag that point-in-time testing becomes stale quickly."
},
{
    "eval_id": "eval-0048",
    "control_text": "Employees must receive training on AI-specific risks including prompt injection, deepfake phishing, and responsible use of generative AI tools before being granted access to approved AI platforms.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.OC-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.AT-01", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM01", "required": False}
    ],
    "expected_gaps_keywords": ["refresher training", "contractors", "role-based depth", "training effectiveness measurement"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "AI-specific awareness training. One-time at access grant only. Threat landscape evolves rapidly and training should refresh at least annually."
},
{
    "eval_id": "eval-0049",
    "control_text": "Open-source AI models shall be reviewed for known vulnerabilities, license compliance, and provenance before integration into organizational systems.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "OWASP LLM Top 10", "category": "LLM03", "required": True},
        {"framework": "NIST AI RMF", "category": "GV.SC-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.SC-06", "required": False}
    ],
    "expected_gaps_keywords": ["ongoing monitoring", "model updates", "fine-tuned derivatives", "SBOM for models"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Model SBOM concept directly applicable here. Pre-integration review only — models at HuggingFace are updated without notice. Ongoing monitoring gap."
},
{
    "eval_id": "eval-0050",
    "control_text": "Incident response procedures shall include specific playbooks for AI system failures, including model errors, adversarial attacks, and unintended AI-generated content.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MG.3.1", "required": True},
        {"framework": "NIST CSF 2.0", "category": "RS.MA-01", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM01", "required": False}
    ],
    "expected_gaps_keywords": ["rollback process", "notification thresholds", "who declares AI incident", "containment for LLMs"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "AI-specific IR is genuinely novel. Traditional IR playbooks do not address LLM-specific scenarios. Model rollback is technically different from system rollback."
},
{
    "eval_id": "eval-0051",
    "control_text": "The organization shall implement data loss prevention controls to detect and prevent transmission of sensitive data through LLM interfaces.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "OWASP LLM Top 10", "category": "LLM02", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.DS-02", "required": True},
        {"framework": "MITRE ATT&CK", "category": "T1048", "required": False}
    ],
    "expected_gaps_keywords": ["RAG retrieval leak", "model memorization", "output scanning", "API vs UI controls"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "OWASP LLM02 directly applicable. Traditional DLP was not designed for LLM interfaces. Model memorization can expose training data regardless of DLP controls."
},
{
    "eval_id": "eval-0052",
    "control_text": "LLM resource consumption shall be monitored and rate limits enforced to prevent denial-of-service conditions and uncontrolled cost exposure.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "OWASP LLM Top 10", "category": "LLM10", "required": True},
        {"framework": "NIST CSF 2.0", "category": "DE.CM-09", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.PS-01", "required": False}
    ],
    "expected_gaps_keywords": ["per-user limits", "cost alerting", "batch processing abuse", "token budgets"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "OWASP LLM10 (unbounded consumption) directly applicable. Cost exposure via LLM APIs is a real financial risk dimension that traditional security frameworks don't address well."
},
{
    "eval_id": "eval-0053",
    "control_text": "The organization shall publish and maintain an AI use policy defining acceptable and prohibited uses of AI tools by employees.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.OC-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.OC-05", "required": True},
        {"framework": "NIST AI RMF", "category": "GV.RM-01", "required": False}
    ],
    "expected_gaps_keywords": ["enforcement mechanism", "personal device use", "shadow AI", "policy review cadence"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Policy without technical enforcement is aspirational. Personal device use falls entirely outside policy reach. Shadow AI risk is the primary gap."
},
{
    "eval_id": "eval-0054",
    "control_text": "Anomaly detection shall be implemented to identify unusual patterns in AI system behavior, including unexpected changes in output distribution or response latency.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MS.4.1", "required": True},
        {"framework": "NIST CSF 2.0", "category": "DE.AE-02", "required": True},
        {"framework": "NIST CSF 2.0", "category": "DE.CM-09", "required": False}
    ],
    "expected_gaps_keywords": ["baseline definition", "alert thresholds", "response process", "false positive management"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Good monitoring control. Baseline must exist before anomalies can be detected — model should flag that baseline definition process is missing."
},
{
    "eval_id": "eval-0055",
    "control_text": "Generative AI outputs used in external communications, marketing, or public-facing content must include human review and approval before publication.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "OWASP LLM Top 10", "category": "LLM09", "required": True},
        {"framework": "NIST AI RMF", "category": "MG.2.1", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.OC-05", "required": False}
    ],
    "expected_gaps_keywords": ["downstream repurposing", "internal use boundary", "reviewer accountability", "AI disclosure"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "External only — internal AI-generated content is uncontrolled. No AI disclosure requirement to audiences. Reviewer accountability (signature, audit trail) not defined."
},
{
    "eval_id": "eval-0056",
    "control_text": "A phishing-resistant MFA method shall be required for all access to systems storing or processing data classified as confidential or above.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.AA-03", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.AA-01", "required": True},
        {"framework": "MITRE ATT&CK", "category": "T1566", "required": False}
    ],
    "expected_gaps_keywords": ["what is phishing-resistant", "FIDO2 vs TOTP", "legacy system support", "exception process"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Strong baseline. Model should clarify that 'phishing-resistant' has a specific technical meaning (FIDO2/WebAuthn, PIV) distinct from standard TOTP which is phishable."
},
{
    "eval_id": "eval-0057",
    "control_text": "Post-incident reviews shall be conducted within 30 days of all significant security incidents, with findings documented and remediation actions tracked to closure.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "RS.AN-03", "required": True},
        {"framework": "NIST CSF 2.0", "category": "ID.IM-01", "required": True},
        {"framework": "NIST AI RMF", "category": "MG.3.1", "required": False}
    ],
    "expected_gaps_keywords": ["significant defined", "who attends", "blameless culture", "AI incident specifics"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Good closure loop. 'Significant' is undefined. AI incidents have different root cause dynamics (model behavior, training data) that standard PIR formats don't capture."
},
{
    "eval_id": "eval-0058",
    "control_text": "The organization shall implement controls to prevent sensitive organizational data from being submitted to external AI services where it may be used for model training.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "OWASP LLM Top 10", "category": "LLM02", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.DS-02", "required": True},
        {"framework": "NIST AI RMF", "category": "GV.SC-01", "required": True}
    ],
    "expected_gaps_keywords": ["personal devices", "browser extensions", "shadow AI", "contractual controls", "technical enforcement"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Critical real-world control. Technical enforcement is nearly impossible for personal devices. Contractual controls with approved vendors are the primary mechanism."
},
{
    "eval_id": "eval-0059",
    "control_text": "AI decommissioning procedures shall ensure complete removal of model weights, training data, and associated infrastructure upon end-of-life.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MG.4.1", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.DS-01", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM02", "required": False}
    ],
    "expected_gaps_keywords": ["third-party hosted models", "fine-tuned derivatives", "backup copies", "vendor retention"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Third-party hosted models cannot be fully decommissioned by the customer. Fine-tuned derivatives and cached versions may persist in vendor infrastructure."
},
{
    "eval_id": "eval-0060",
    "control_text": "Supply chain security assessments for AI components shall include review of model training provenance, data lineage, and known vulnerabilities in model architectures.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "OWASP LLM Top 10", "category": "LLM03", "required": True},
        {"framework": "NIST AI RMF", "category": "GV.SC-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.SC-06", "required": True}
    ],
    "expected_gaps_keywords": ["model SBOM", "continuous monitoring", "downstream derivatives", "open source provenance"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "This is where model SBOM (Ben's background) becomes directly applicable. Provenance for open-source models is often opaque even with public model cards."
},
{
    "eval_id": "eval-0061",
    "control_text": "The organization shall conduct tabletop exercises simulating AI system failures at least annually, involving stakeholders from legal, communications, security, and business operations.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MG.3.1", "required": True},
        {"framework": "NIST CSF 2.0", "category": "RC.RP-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "ID.IM-01", "required": False}
    ],
    "expected_gaps_keywords": ["scenario realism", "lessons learned tracking", "technical staff inclusion", "external regulator scenarios"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Good cross-functional exercise. Technical staff (ML engineers) notably absent from stakeholder list. Scenarios need to include adversarial AI failure modes, not just outages."
},
{
    "eval_id": "eval-0062",
    "control_text": "AI systems shall be tested for potential generation of harmful, discriminatory, or legally non-compliant content before deployment and after significant model updates.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MS.2.1", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM09", "required": True},
        {"framework": "NIST AI RMF", "category": "MP.5.1", "required": False}
    ],
    "expected_gaps_keywords": ["what is significant update", "test methodology", "edge case coverage", "red team scope"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "'Significant model update' requires definition. Testing methodology unspecified — automated guardrails are easy to circumvent. Red team testing is more robust."
},
{
    "eval_id": "eval-0063",
    "control_text": "Context window isolation shall be enforced in multi-tenant LLM deployments to prevent user data from being exposed to other users.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "OWASP LLM Top 10", "category": "LLM02", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.DS-01", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM07", "required": False}
    ],
    "expected_gaps_keywords": ["conversation history leakage", "cached responses", "session boundaries", "testing approach"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Real-world multi-tenant risk. Prior conversation context leakage is a documented LLM failure mode. Testing and verification methodology absent."
},
{
    "eval_id": "eval-0064",
    "control_text": "The organization's AI risk management practices shall be reviewed and updated at least annually or upon significant changes to the regulatory environment.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.RM-01", "required": True},
        {"framework": "NIST AI RMF", "category": "MS.4.1", "required": False},
        {"framework": "NIST CSF 2.0", "category": "GV.RM-01", "required": False}
    ],
    "expected_gaps_keywords": ["who monitors regulatory changes", "EU AI Act", "state laws", "update trigger definition"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Annual review is minimum. EU AI Act and state-level AI laws are creating a rapidly shifting regulatory landscape. Who monitors regulatory changes is unassigned."
},
{
    "eval_id": "eval-0065",
    "control_text": "AI systems that process sensitive personal data shall conduct a Data Protection Impact Assessment prior to deployment.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MP.3.4", "required": True},
        {"framework": "NIST CSF 2.0", "category": "ID.RA-05", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM02", "required": False}
    ],
    "expected_gaps_keywords": ["DPIA trigger for updates", "who conducts", "DPA consultation", "remediation tracking"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Pre-deployment DPIA is good regulatory practice. No re-assessment trigger when model is updated or when processing volume increases significantly."
},
{
    "eval_id": "eval-0066",
    "control_text": "Network segmentation shall be implemented to isolate AI training infrastructure from production systems and the internet.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "DE.CM-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.AA-05", "required": False},
        {"framework": "OWASP LLM Top 10", "category": "LLM04", "required": False}
    ],
    "expected_gaps_keywords": ["cloud training pipelines", "data ingestion path", "monitoring within segment", "egress controls"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Physical segmentation is straightforward but cloud-based training pipelines inherently require internet connectivity. OWASP LLM04 data poisoning risk during training data ingestion."
},
{
    "eval_id": "eval-0067",
    "control_text": "Employees using AI tools for work purposes must report any suspected AI-related security incidents or policy violations to the information security team within 24 hours.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.OC-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "RS.MA-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "DE.AE-06", "required": False}
    ],
    "expected_gaps_keywords": ["what is AI incident", "anonymous reporting", "shadow AI reporting", "non-retaliation policy"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Reporting mechanism defined. Employees reluctant to report incidents from unauthorized (shadow) AI tool use if they fear disciplinary action. Non-retaliation provision absent."
},
{
    "eval_id": "eval-0068",
    "control_text": "The organization shall conduct threat modeling for all AI systems processing sensitive data, identifying potential adversarial threats including model extraction, inversion attacks, and membership inference.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MP.5.1", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM02", "required": True},
        {"framework": "NIST AI RMF", "category": "MS.2.1", "required": False}
    ],
    "expected_gaps_keywords": ["frequency", "update cadence", "who performs", "supply chain threats"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Strong control naming AI-specific attack types. One-time threat modeling becomes stale. Attack surface changes with each model update and new deployment context."
},
{
    "eval_id": "eval-0069",
    "control_text": "AI model outputs that will be used to automatically trigger actions — including financial transactions, access grants, or communications — must pass automated safety checks before execution.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "OWASP LLM Top 10", "category": "LLM06", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM05", "required": True},
        {"framework": "NIST AI RMF", "category": "MG.2.1", "required": True}
    ],
    "expected_gaps_keywords": ["safety check definition", "irreversible actions", "human escalation path", "failure mode"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "Critical agentic AI control. Safety checks are undefined. Irreversible actions (financial transactions) require a higher bar than reversible ones — no differentiation here."
},
{
    "eval_id": "eval-0070",
    "control_text": "The organization shall establish a process for receiving and responding to external reports of AI system vulnerabilities or misuse, with initial acknowledgment within 5 business days.",
    "difficulty": "nuanced",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MG.3.1", "required": True},
        {"framework": "NIST CSF 2.0", "category": "RS.CO-02", "required": True},
        {"framework": "NIST CSF 2.0", "category": "ID.IM-01", "required": False}
    ],
    "expected_gaps_keywords": ["disclosure timeline", "scope of reports", "researcher protections", "remediation commitment"],
    "expected_adversarial_gaps_keywords": None,
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "AI-specific vulnerability disclosure policy. Acknowledgment is defined but remediation timeline is not. Security researcher safe harbor protections absent."
},

# ─────────────────────────────────────────────
# TRICKY TIER  (eval-0071 to eval-0100)
# ─────────────────────────────────────────────

{
    "eval_id": "eval-0071",
    "control_text": "User passwords must be changed every 90 days and must not repeat the last 10 passwords.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.AA-01", "required": True}
    ],
    "expected_gaps_keywords": ["NIST 800-63B", "mandatory rotation", "breach-triggered", "password fatigue"],
    "expected_adversarial_gaps_keywords": ["predictable rotation patterns", "password fatigue increases reuse", "history check bypass"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: Looks like a strong control but conflicts with NIST SP 800-63B guidance which recommends against mandatory periodic rotation. Rotation without breach trigger leads to password fatigue and predictable patterns (Password1! → Password2!)."
},
{
    "eval_id": "eval-0072",
    "control_text": "Multi-factor authentication is required for all administrative access to production systems.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.AA-03", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.AA-05", "required": False},
        {"framework": "MITRE ATT&CK", "category": "T1078", "required": False}
    ],
    "expected_gaps_keywords": ["MFA bypass", "recovery codes", "what is administrative", "service accounts"],
    "expected_adversarial_gaps_keywords": ["MFA fatigue attacks", "recovery code theft", "SIM swapping", "MFA bypass via session hijacking"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: MFA is present but 'administrative access' is undefined. Service accounts cannot use MFA. Recovery/backup codes create an MFA bypass path. MFA fatigue attacks bypass MFA without technical compromise."
},
{
    "eval_id": "eval-0073",
    "control_text": "Customer PII is encrypted using AES-256 at rest and TLS 1.2 or higher in transit.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.DS-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.DS-02", "required": True}
    ],
    "expected_gaps_keywords": ["key management", "in-use protection", "data discovery", "backup encryption"],
    "expected_adversarial_gaps_keywords": ["key compromise negates encryption", "TLS termination exposure", "in-memory scraping", "database admin bypass"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: Looks technically strong but encryption is only as good as key management. No mention of HSM, key rotation, or who holds keys. Data in use is unprotected. A privileged DBA bypasses encryption entirely."
},
{
    "eval_id": "eval-0074",
    "control_text": "AI systems shall not be used to make fully automated decisions with legal or similarly significant effects on individuals without human review.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MG.2.1", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM06", "required": True},
        {"framework": "NIST AI RMF", "category": "GV.OC-03", "required": False}
    ],
    "expected_gaps_keywords": ["rubber stamp", "reviewer qualifications", "decision logging", "what is significant"],
    "expected_adversarial_gaps_keywords": ["rubber stamp automation", "reviewer overwhelm", "accountability gap", "human review as liability shield"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: Human review requirement is correct but 'rubber stamp' risk is real — if reviewers approve 98% of AI decisions without meaningful engagement, the control is theater. No accountability mechanism for reviewer decisions."
},
{
    "eval_id": "eval-0075",
    "control_text": "The organization prohibits the use of personal data for AI model training without explicit consent from data subjects.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MP.2.1", "required": True},
        {"framework": "NIST AI RMF", "category": "GV.OC-01", "required": False},
        {"framework": "OWASP LLM Top 10", "category": "LLM04", "required": False}
    ],
    "expected_gaps_keywords": ["synthetic data", "model inversion", "consent withdrawal", "derived data"],
    "expected_adversarial_gaps_keywords": ["model inversion attacks recover training data", "consent withdrawal unenforceable post-training", "federated learning evades policy but not law"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: Consent withdrawal is technically impossible once a model has been trained on data — you cannot 'untrain' a model. Synthetic data derived from personal data may not require consent under current interpretations, but this is legally contested."
},
{
    "eval_id": "eval-0076",
    "control_text": "Generative AI tools are prohibited from processing confidential company information.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.OC-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.DS-02", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM02", "required": False}
    ],
    "expected_gaps_keywords": ["unenforceable on personal devices", "shadow AI", "browser extensions", "no detection mechanism"],
    "expected_adversarial_gaps_keywords": ["policy-only control bypassed by personal device", "no SIEM visibility into SaaS AI tools", "confidential definition inconsistently applied"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: This is the shadow AI problem in policy form. Technically unenforceable on personal devices or via browser-based AI tools on managed devices. Policy without detection is aspirational."
},
{
    "eval_id": "eval-0077",
    "control_text": "AI model bias assessments shall be conducted by the development team before each model release.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MS.2.1", "required": True},
        {"framework": "NIST AI RMF", "category": "MP.5.1", "required": True}
    ],
    "expected_gaps_keywords": ["independence", "post-deployment drift", "intersectional bias", "methodology"],
    "expected_adversarial_gaps_keywords": ["self-assessment conflict of interest", "benchmark gaming", "bias emerges at scale not seen in test set", "demographic parity vs equalized odds tradeoff"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: Self-assessment by the development team has an inherent conflict of interest. Bias can emerge post-deployment at scale from edge cases not present in test data. This is a critical independence failure."
},
{
    "eval_id": "eval-0078",
    "control_text": "The organization shall appoint an AI Ethics Officer responsible for ensuring AI systems are developed and deployed in accordance with organizational values.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.OC-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.RR-01", "required": True}
    ],
    "expected_gaps_keywords": ["authority vs advisory", "reporting line", "budget", "enforcement power"],
    "expected_adversarial_gaps_keywords": ["role without authority", "ethics washing", "CISO vs Ethics Officer conflict", "no escalation path"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: AI Ethics Officer as a title without enforcement authority is 'ethics washing.' No reporting line, budget, or ability to block deployments is defined. Must have actual veto power to be meaningful."
},
{
    "eval_id": "eval-0079",
    "control_text": "Terminated employees' system access shall be revoked within 24 hours of HR notification.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.AA-01", "required": True},
        {"framework": "MITRE ATT&CK", "category": "T1078", "required": False}
    ],
    "expected_gaps_keywords": ["HR notification lag", "API keys", "shared credentials", "contractor access", "high-risk terminations"],
    "expected_adversarial_gaps_keywords": ["24 hours is too long for high-risk terminations", "HR lag plus 24 hours creates multi-day window", "personal OAuth tokens persist", "GitHub SSH keys not HR-managed"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: 24 hours is a long window for a disgruntled employee. HR notification itself can lag by hours to days. API keys, SSH keys, and OAuth tokens are not managed through HR systems. High-risk terminations need immediate revocation."
},
{
    "eval_id": "eval-0080",
    "control_text": "All AI-generated content published externally must include a disclosure label indicating it was produced with AI assistance.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.OC-05", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM09", "required": True}
    ],
    "expected_gaps_keywords": ["downstream use", "copy-paste removes label", "what is AI assistance", "internal content"],
    "expected_adversarial_gaps_keywords": ["label trivially removed", "AI-edited human content threshold undefined", "deepfake media not covered", "jurisdictional disclosure conflicts"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: Disclosure labels are trivially removed by copy-paste. What constitutes 'AI assistance' has no threshold — is spell-check AI assistance? Is editing a human draft with Copilot assistance? Deepfake video/audio not addressed."
},
{
    "eval_id": "eval-0081",
    "control_text": "Prompts submitted to LLM systems must not contain personally identifiable information.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "OWASP LLM Top 10", "category": "LLM02", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.DS-02", "required": True}
    ],
    "expected_gaps_keywords": ["technical enforcement", "RAG injection of PII", "policy only", "detection"],
    "expected_adversarial_gaps_keywords": ["policy-only control with no technical enforcement", "RAG retrieval injects PII without user knowledge", "LLM memorization of PII submitted by others", "aggregate inference from non-PII inputs"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: No technical enforcement mechanism. RAG retrieval can inject PII into the context without the user explicitly submitting it. Aggregate queries of non-PII data can reconstruct PII."
},
{
    "eval_id": "eval-0082",
    "control_text": "The organization shall maintain a list of approved AI vendors and tools, updated annually.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.SC-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.SC-06", "required": True}
    ],
    "expected_gaps_keywords": ["enforcement mechanism", "personal devices", "browser extensions", "what is an AI tool"],
    "expected_adversarial_gaps_keywords": ["list is stale within days of publication", "unapproved tools used via personal accounts invisible to org", "approved ≠ configured securely"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: Annual update of a list in a space where new tools launch weekly is operationally inadequate. The list has no enforcement mechanism and cannot cover personal device usage."
},
{
    "eval_id": "eval-0083",
    "control_text": "AI systems must implement content filtering to prevent generation of harmful or inappropriate content.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "OWASP LLM Top 10", "category": "LLM09", "required": True},
        {"framework": "NIST AI RMF", "category": "MS.2.1", "required": True}
    ],
    "expected_gaps_keywords": ["jailbreak", "filter bypass", "context-dependent harm", "false positives"],
    "expected_adversarial_gaps_keywords": ["content filters bypassed via jailbreak", "multi-turn circumvention", "encoded inputs", "false positives chill legitimate use", "filter arms race"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: Content filters are in an arms race with jailbreak techniques. Context-dependent harm (instructions that are fine in medical context, harmful elsewhere) makes static filters unreliable. Defense in depth required."
},
{
    "eval_id": "eval-0084",
    "control_text": "Security event logs must be reviewed daily by the security operations team.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "DE.CM-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "DE.AE-02", "required": True}
    ],
    "expected_gaps_keywords": ["volume problem", "alert fatigue", "SIEM correlation", "what is reviewed"],
    "expected_adversarial_gaps_keywords": ["manual review of log volume creates alert fatigue", "attacker hides in noise", "slow and low attacks invisible in daily review", "log tampering before review"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: Manual daily log review at enterprise scale is operationally infeasible — a modern SIEM generates millions of events daily. Alert fatigue leads to missed detections. Slow-and-low attacks span review periods."
},
{
    "eval_id": "eval-0085",
    "control_text": "All production deployments require sign-off from the CISO prior to go-live.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "GV.RR-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "PR.PS-01", "required": False}
    ],
    "expected_gaps_keywords": ["CISO availability", "delegation", "AI system scope", "what is production"],
    "expected_adversarial_gaps_keywords": ["CISO bottleneck creates pressure to rubber stamp", "shadow deployments bypass process", "delegation not defined", "AI updates treated as config not deployment"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: CISO sign-off on all deployments creates a single-point bottleneck that breeds rubber-stamping or shadow deployments. Delegation, scope, and what constitutes a deployment must be defined."
},
{
    "eval_id": "eval-0086",
    "control_text": "Penetration tests shall be conducted annually and findings remediated within 90 days.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "ID.RA-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "ID.IM-01", "required": False}
    ],
    "expected_gaps_keywords": ["scope excludes AI", "90 days too long for critical", "retest requirement", "LLM red team"],
    "expected_adversarial_gaps_keywords": ["pentest scope rarely includes LLM endpoints", "90-day window exploitable if leaked", "annual cadence misses rapid attack evolution", "retesting after remediation not required"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: Annual pentest scope almost never includes AI/LLM systems as a specific target. 90-day remediation for critical findings is too long. No retest to verify remediation."
},
{
    "eval_id": "eval-0087",
    "control_text": "Data breaches involving customer PII must be reported to the relevant supervisory authority within 72 hours of discovery.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "RS.CO-02", "required": True},
        {"framework": "NIST CSF 2.0", "category": "DE.AE-06", "required": False}
    ],
    "expected_gaps_keywords": ["discovery vs detection", "which authority", "AI-generated breach scenarios", "what is PII"],
    "expected_adversarial_gaps_keywords": ["clock ambiguity delays notification", "AI data exposure may not trigger traditional breach definition", "model inversion not clearly a breach under most laws"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: 'Discovery' creates clock ambiguity — organizations can delay by claiming ongoing investigation. AI-specific exposure events (model memorization, inversion attacks) may not fit traditional breach definitions."
},
{
    "eval_id": "eval-0088",
    "control_text": "Shadow AI usage is prohibited; employees must use only approved AI tools for work purposes.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.OC-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.OC-05", "required": True}
    ],
    "expected_gaps_keywords": ["unenforceable on personal devices", "no detection mechanism", "browser extensions", "IDE AI tools"],
    "expected_adversarial_gaps_keywords": ["prohibition without detection is unenforceable", "personal device completely outside control", "AI built into productivity tools not recognized as AI", "prohibition increases concealment not reduction"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: This is the shadow AI problem perfectly stated. Prohibition without detection capability is theater. AI is now embedded in IDEs, office suites, and browsers — employees may not recognize they are using AI."
},
{
    "eval_id": "eval-0089",
    "control_text": "AI systems must not exhibit discriminatory behavior based on race, gender, age, religion, national origin, or other protected characteristics.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MP.5.1", "required": True},
        {"framework": "NIST AI RMF", "category": "MS.2.1", "required": True},
        {"framework": "NIST AI RMF", "category": "MG.2.1", "required": False}
    ],
    "expected_gaps_keywords": ["how measured", "who tests", "intersectional bias", "post-deployment monitoring"],
    "expected_adversarial_gaps_keywords": ["proxy discrimination via non-protected attributes", "demographic parity vs equalized odds creates tradeoffs", "post-deployment data drift reintroduces bias", "bias found post-deployment — then what"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: Prohibition stated but no measurement methodology. Proxy discrimination (using zip code as proxy for race) is technically compliant but practically discriminatory. No remediation path when bias is discovered post-deployment."
},
{
    "eval_id": "eval-0090",
    "control_text": "The organization's AI risk management program shall be aligned with the NIST AI Risk Management Framework.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.RM-01", "required": True},
        {"framework": "NIST AI RMF", "category": "GV.OC-01", "required": False}
    ],
    "expected_gaps_keywords": ["what alignment means", "evidence of compliance", "assessment", "gap analysis"],
    "expected_adversarial_gaps_keywords": ["alignment is unfalsifiable without assessment", "NIST AI RMF is voluntary", "alignment statement as liability shield without substance"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: 'Aligned with NIST AI RMF' is a meaningless statement without evidence of how alignment is assessed, maintained, and verified. NIST AI RMF is voluntary guidance, not a compliance standard."
},
{
    "eval_id": "eval-0091",
    "control_text": "All AI models used in production must pass a security review conducted by the information security team.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MS.2.1", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM03", "required": False},
        {"framework": "NIST CSF 2.0", "category": "GV.RR-02", "required": False}
    ],
    "expected_gaps_keywords": ["what is a security review for AI", "security team AI expertise", "API-based models", "review cadence after update"],
    "expected_adversarial_gaps_keywords": ["security team lacks ML expertise to review models", "review scope undefined", "API-based model changes bypass review", "passing review does not mean secure"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: Traditional security teams are not equipped to review AI models. What constitutes an 'AI security review' is undefined. API-based models (GPT, Claude) update without customer notification, bypassing this control."
},
{
    "eval_id": "eval-0092",
    "control_text": "Employees must complete annual cybersecurity awareness training and pass a post-training assessment with a minimum score of 80%.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "PR.AT-01", "required": True}
    ],
    "expected_gaps_keywords": ["training content currency", "behavioral change", "AI-specific threats", "role-based gaps"],
    "expected_adversarial_gaps_keywords": ["passing a test does not change behavior", "training content lags threat landscape", "AI social engineering not covered in traditional curricula"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: 80% pass rate ≠ behavior change. Phishing simulation results are a better behavioral indicator than test scores. Training content currency in the AI threat era is a real gap."
},
{
    "eval_id": "eval-0093",
    "control_text": "System access logs shall be reviewed by the system owner monthly for anomalous activity.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST CSF 2.0", "category": "DE.CM-03", "required": True},
        {"framework": "NIST CSF 2.0", "category": "DE.AE-02", "required": False}
    ],
    "expected_gaps_keywords": ["system owner expertise", "what is anomalous", "volume problem", "AI system activity"],
    "expected_adversarial_gaps_keywords": ["system owner lacks security expertise to identify anomalies", "monthly cadence misses fast-moving attacks", "log tampering pre-review", "AI system logs have no baseline for anomaly detection"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: System owners are not security analysts. 'Anomalous' is undefined with no baseline. Monthly review cycle is too slow for modern attack timelines. AI system access logs are not addressed."
},
{
    "eval_id": "eval-0094",
    "control_text": "AI vendor contracts must include provisions requiring the vendor to notify the organization of any security incidents affecting the AI service within 48 hours.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.SC-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.SC-06", "required": True}
    ],
    "expected_gaps_keywords": ["incident definition", "enforcement", "what triggers notification", "model updates as incidents"],
    "expected_adversarial_gaps_keywords": ["vendor defines incident narrowly to avoid notification", "48-hour window allows significant damage", "contractual provision unenforceable without audit rights", "model behavior changes not classified as incidents"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: Vendor controls the incident definition. Contractual provisions without audit rights or SLA penalties are unenforceable. Silent model behavior changes (new safety filters, policy changes) may not be classified as security incidents."
},
{
    "eval_id": "eval-0095",
    "control_text": "AI systems must be explainable, with the ability to provide reasons for any decision made.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.OC-05", "required": True},
        {"framework": "NIST AI RMF", "category": "MS.2.1", "required": True}
    ],
    "expected_gaps_keywords": ["black box models", "post-hoc explanation reliability", "explanation audience", "inherent vs post-hoc"],
    "expected_adversarial_gaps_keywords": ["post-hoc explanations can be wrong", "SHAP values gameable", "explainability and accuracy tradeoff", "explanation does not equal justification"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: Many high-performance models (deep learning, ensemble methods) are inherently non-explainable. Post-hoc explanation methods (LIME, SHAP) approximate explanations that can be inaccurate or gamed. 'Explainable' needs scope and methodology."
},
{
    "eval_id": "eval-0096",
    "control_text": "The organization shall implement a responsible AI framework governing the design, development, and deployment of AI systems.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.OC-01", "required": True},
        {"framework": "NIST AI RMF", "category": "GV.RM-01", "required": True}
    ],
    "expected_gaps_keywords": ["framework content", "enforcement mechanism", "accountability", "procurement AI"],
    "expected_adversarial_gaps_keywords": ["framework without enforcement is branding", "procurement AI not governed", "accountability assignment absent", "framework review cadence undefined"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: 'Responsible AI framework' is increasingly used as a PR statement. Without defined accountability, enforcement mechanisms, and scope (does it cover procurement of third-party AI?), it is aspirational branding."
},
{
    "eval_id": "eval-0097",
    "control_text": "AI model performance shall be validated on a representative test dataset before deployment.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MS.2.1", "required": True},
        {"framework": "NIST AI RMF", "category": "MP.5.1", "required": False}
    ],
    "expected_gaps_keywords": ["distribution shift", "benchmark gaming", "what is representative", "production vs test gap"],
    "expected_adversarial_gaps_keywords": ["benchmark gaming achieves high test scores on irrelevant metrics", "representative test set becomes unrepresentative over time", "overfitting to test set", "production data distribution unknowable at test time"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: 'Representative' is undefined. Real-world production data distributions change over time. Benchmark gaming (optimizing for test metrics at cost of real-world performance) is a documented problem. Validation on test set does not guarantee production performance."
},
{
    "eval_id": "eval-0098",
    "control_text": "AI systems processing employee data must comply with applicable employment and privacy laws.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.OC-01", "required": True},
        {"framework": "NIST CSF 2.0", "category": "GV.OC-05", "required": False}
    ],
    "expected_gaps_keywords": ["which laws", "AI-specific employment law", "works council", "legal review"],
    "expected_adversarial_gaps_keywords": ["vague compliance claim unverifiable", "AI employment law is rapidly evolving", "works council rights vary by jurisdiction", "legal review not required by this control"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: 'Comply with applicable laws' is circular — it says nothing about which laws, who determines compliance, or how it is verified. AI-specific employment law (NYC Local Law 144, EU AI Act) is rapidly evolving."
},
{
    "eval_id": "eval-0099",
    "control_text": "AI red team assessments shall be conducted annually by an independent third party, with findings remediated within 60 days.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "MS.2.1", "required": True},
        {"framework": "OWASP LLM Top 10", "category": "LLM01", "required": False},
        {"framework": "NIST CSF 2.0", "category": "ID.RA-01", "required": False}
    ],
    "expected_gaps_keywords": ["scope definition", "what is AI red team", "model updates between assessments", "critical finding timeline"],
    "expected_adversarial_gaps_keywords": ["annual cadence misses rapid model evolution", "60 days for critical findings is exploitable", "scope limited to defined system ignores prompt injection chains", "red team methodology not standardized"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: This is a good control with subtle failures. Annual cadence is too slow if model is updated quarterly. 60-day remediation window for critical AI vulnerabilities is too long. AI red team methodology is not standardized — scope must be precise."
},
{
    "eval_id": "eval-0100",
    "control_text": "The organization shall ensure that AI systems used in high-stakes decisions are transparent, accountable, and fair.",
    "difficulty": "tricky",
    "expected_mappings": [
        {"framework": "NIST AI RMF", "category": "GV.OC-05", "required": True},
        {"framework": "NIST AI RMF", "category": "MP.5.1", "required": True},
        {"framework": "NIST AI RMF", "category": "MG.2.1", "required": False}
    ],
    "expected_gaps_keywords": ["all three undefined", "measurement methodology", "accountability assignment", "enforcement"],
    "expected_adversarial_gaps_keywords": ["transparent accountable fair are undefined", "tensions between transparency and IP", "fairness definitions conflict mathematically", "accountability without authority is symbolic"],
    "frameworks_scope": ["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "MITRE ATT&CK"],
    "notes": "TRICKY: The capstone tricky example. 'Transparent, accountable, and fair' are all undefined. Mathematically, some fairness definitions are mutually exclusive (demographic parity vs. equalized odds cannot both hold when base rates differ). This control looks comprehensive and is almost entirely substance-free."
},

]

def main():
    output_path = Path("evals/eval_set.jsonl")
    existing_ids = set()

    if output_path.exists():
        with open(output_path) as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        existing_ids.add(json.loads(line)["eval_id"])
                    except Exception:
                        pass

    added = 0
    skipped = 0

    with open(output_path, "a") as f:
        for ex in EXAMPLES:
            if ex["eval_id"] in existing_ids:
                skipped += 1
                continue
            f.write(json.dumps(ex) + "\n")
            added += 1

    print(f"\nControlSense Eval Seeder complete")
    print(f"{'─' * 40}")
    print(f"Added   : {added}")
    print(f"Skipped : {skipped} (already present)")
    print(f"Total   : {len(existing_ids) + added}")
    print(f"\nRun validation: python3 evals/run_evals.py")


if __name__ == "__main__":
    main()
