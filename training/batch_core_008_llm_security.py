"""
ControlSense — Core Training Batch 008
Category: LLM Security
Examples: cs-0090 through cs-0101
Framework note: OWASP LLM Top 10 (2025) as primary alongside NIST AI RMF.
Focus: provable, practitioner-relevant risks per SME guidance.
Run: python3 training/batch_core_008_llm_security.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from training.writer import validate_and_write

EXAMPLES = []

# ── cs-0090 ── Prompt injection controls (nuanced, high priority) ─────────────
EXAMPLES.append((
    {
        "control_text": (
            "LLM-based systems shall implement controls to detect and "
            "mitigate prompt injection attacks, including input validation "
            "and system prompt protection."
        ),
        "framework_mappings": [
            {
                "framework": "OWASP LLM Top 10 2025", "function": "INPUT SECURITY",
                "category": "LLM01 Prompt Injection", "confidence": 0.91,
                "rationale": (
                    "LLM01 directly addresses prompt injection — the attack "
                    "where adversarial inputs override system instructions, "
                    "manipulate model behavior, or cause the LLM to perform "
                    "actions outside its intended scope. This is the most "
                    "documented and practitioner-confirmed LLM attack class."
                ),
            },
            {
                "framework": "NIST AI RMF 1.0", "function": "MEASURE",
                "category": "MEASURE 2.5", "confidence": 0.70,
                "rationale": (
                    "MEASURE 2.5 requires evaluation for trustworthiness "
                    "characteristics including adversarial robustness. "
                    "Prompt injection resistance is a trustworthiness "
                    "dimension requiring active measurement and mitigation."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.DS-10", "confidence": 0.76,
                "rationale": (
                    "PR.DS-10 requires integrity of data in processing. "
                    "Prompt injection attacks compromise the integrity of "
                    "the processing context — the attacker's instructions "
                    "replace or augment the intended system prompt."
                ),
            },
        ],
        "gaps_identified": [
            (
                "LLM applications are deployed without prompt injection "
                "testing. Development teams test functional correctness — "
                "does the LLM produce useful outputs for normal inputs? "
                "They do not test adversarial inputs: can a user's input "
                "override the system prompt, extract confidential instructions, "
                "or cause the LLM to act outside its intended scope? "
                "The attack surface is untested before deployment."
            ),
            (
                "No input validation layer before LLM processing. "
                "User inputs are passed directly to the LLM context "
                "without sanitization, content policy enforcement, "
                "or injection pattern detection. This is the equivalent "
                "of passing unsanitized user input directly to a SQL query."
            ),
            (
                "System prompt confidentiality is not protected. "
                "System prompts may contain proprietary instructions, "
                "business logic, and organizational context. Prompt injection "
                "techniques that extract system prompts via indirect "
                "methods (jailbreaks, role-playing, hypothetical framing) "
                "expose this content. No controls prevent extraction."
            ),
            (
                "Indirect prompt injection from external content is not "
                "addressed. LLM agents that retrieve content from external "
                "sources (web pages, documents, emails) are vulnerable to "
                "injection attacks embedded in that content — malicious "
                "instructions in a web page retrieved by the LLM agent."
            ),
        ],
        "remediation_suggestions": [
            (
                "Implement input content policy: user inputs are validated "
                "against a content policy before LLM processing. Common "
                "injection patterns, role-play override attempts, and "
                "policy bypass instructions are detected and blocked."
            ),
            (
                "Protect system prompt confidentiality: design LLM applications "
                "to not reproduce system prompt content in outputs. "
                "Test for system prompt extraction vulnerabilities before "
                "deployment. Treat system prompts as secrets."
            ),
            (
                "Isolate retrieved content from instruction context: "
                "in RAG and agent architectures, clearly separate retrieved "
                "content from instructions. LLM receives content as data, "
                "not as instructions. Use structured prompting patterns "
                "that minimize injection attack surface."
            ),
            (
                "Include prompt injection in pre-deployment testing: "
                "a structured set of prompt injection test cases is "
                "executed before every LLM application deployment. "
                "Reference OWASP LLM Top 10 test cases."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Prompt injection is a proven, actively exploited attack "
                "class for LLM applications — not a theoretical risk. "
                "Successful injection can override application controls, "
                "extract confidential content, and cause unauthorized actions."
            ),
            "likelihood": "High — prompt injection is the most commonly reported LLM application vulnerability.",
            "impact": "High — depends on LLM capabilities; ranges from content policy bypass to data exfiltration.",
            "risk_owner_role": "CISO with AI engineering.",
            "acceptance_rationale_guidance": (
                "Document: testing coverage for injection vulnerabilities, "
                "input validation controls, and system prompt protection."
            ),
            "review_period": "Annual testing. Triggered by model updates or new deployment contexts.",
            "compensating_controls_required": [
                "Output monitoring for policy-violating content.",
                "Rate limiting on LLM endpoints to limit attack iteration speed.",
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
                "control_id": "SI-10",
                "control_name": "Information Input Validation",
                "context_note": (
                    "Here is another way to look at this: SI-10 requires "
                    "information systems to check the validity of inputs — "
                    "providing the input validation framework that applies "
                    "to LLM prompt inputs as much as to traditional application inputs."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=SI-10"
                ),
            }
        ],
        "citations": ["OWASP_LLM_Top10_2025:chunk_1", "NIST_AI_RMF_1.0:chunk_46"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0090", "source_type": "core",
        "category": "llm_security",
        "source_doc": "OWASP_LLM_Top10_2025",
        "source_section": "LLM01 Prompt Injection — input validation and system prompt protection",
        "created_by": "human", "reviewed": True,
        "framework_version": "OWASP LLM Top 10 2025 / AI RMF 1.0 / CSF 2.0",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"LLM-based systems shall implement controls to detect and '
            "mitigate prompt injection attacks, including input validation "
            'and system prompt protection."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0091 ── Sensitive data in LLM prompts (nuanced) ───────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Sensitive and personal data shall not be included in "
            "prompts submitted to external LLM services without "
            "appropriate data handling controls."
        ),
        "framework_mappings": [
            {
                "framework": "OWASP LLM Top 10 2025", "function": "DATA SECURITY",
                "category": "LLM02 Sensitive Information Disclosure", "confidence": 0.89,
                "rationale": (
                    "LLM02 addresses sensitive information disclosure — "
                    "both through model outputs that reveal training data "
                    "and through user inputs that expose sensitive data "
                    "to LLM providers. Prompt data handling directly "
                    "addresses the input exposure dimension of LLM02."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.DS-01", "confidence": 0.84,
                "rationale": (
                    "PR.DS-01 requires data at rest to be protected. "
                    "Data submitted in LLM prompts is processed and may "
                    "be retained by the LLM provider — data protection "
                    "obligations apply to prompt data as much as stored data."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Employees submit proprietary business data, customer PII, "
                "employee information, and financial data to external LLMs "
                "without organizational visibility or controls. "
                "The convenience of AI tools drives employees to paste "
                "whatever data they are working with — without considering "
                "whether the data should leave the organizational perimeter."
            ),
            (
                "LLM provider data retention practices are unknown. "
                "External LLM services may retain prompt data for model "
                "improvement, logging, or legal compliance purposes. "
                "Data submitted in prompts may persist at the provider "
                "long after the session ends — without organizational knowledge."
            ),
            (
                "No technical controls prevent sensitive data submission. "
                "Acceptable use policies prohibit sensitive data in LLM prompts; "
                "technical controls that enforce the prohibition are absent. "
                "Policy without technical enforcement is aspirational."
            ),
            (
                "Re-identification risk from aggregated prompt data. "
                "Individual prompt submissions may contain anonymized data — "
                "but patterns across multiple prompt submissions from the "
                "same organization may enable re-identification at the "
                "LLM provider level."
            ),
        ],
        "remediation_suggestions": [
            (
                "Deploy DLP controls on LLM endpoints: data loss prevention "
                "rules detect sensitive data patterns (PII, financial data, "
                "proprietary identifiers) in content destined for external "
                "LLM services. High-sensitivity patterns are blocked; "
                "moderate-sensitivity patterns generate alerts."
            ),
            (
                "Review and enforce LLM provider data retention settings: "
                "for approved LLM services, configure data retention opt-outs "
                "where available. Include data retention requirements in LLM "
                "service agreements."
            ),
            (
                "Train employees on prompt data handling: what data can and "
                "cannot be included in prompts by data classification tier. "
                "Practical examples for common work roles."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Sensitive data submitted to external LLM services leaves "
                "the organizational perimeter with uncertain retention, "
                "processing, and use — creating ongoing regulatory, "
                "IP, and privacy exposure."
            ),
            "likelihood": "High — sensitive data submission to external LLMs is confirmed in every organization without controls.",
            "impact": "High — PII, proprietary data, and financial data exposure creates regulatory and IP risk.",
            "risk_owner_role": "CISO with Privacy Officer.",
            "acceptance_rationale_guidance": (
                "Document: DLP coverage, provider retention controls, "
                "and training completion."
            ),
            "review_period": "Quarterly DLP rule review as new LLM services emerge.",
            "compensating_controls_required": [
                "DLP monitoring on all known external LLM service endpoints.",
                "LLM provider data retention opt-out configuration.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["OWASP_LLM_Top10_2025:chunk_2", "NIST_CSF_2.0:chunk_38"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0091", "source_type": "core",
        "category": "llm_security",
        "source_doc": "OWASP_LLM_Top10_2025",
        "source_section": "LLM02 Sensitive Information Disclosure — prompt data exposure",
        "created_by": "human", "reviewed": True,
        "framework_version": "OWASP LLM Top 10 2025 / AI RMF 1.0 / CSF 2.0",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Sensitive and personal data shall not be included in '
            "prompts submitted to external LLM services without "
            'appropriate data handling controls."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0092 ── LLM output handling (nuanced) ──────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "LLM-generated outputs used in downstream systems shall be "
            "validated and sanitized before use, particularly when outputs "
            "are rendered in web interfaces or executed as code."
        ),
        "framework_mappings": [
            {
                "framework": "OWASP LLM Top 10 2025", "function": "OUTPUT SECURITY",
                "category": "LLM05 Improper Output Handling", "confidence": 0.88,
                "rationale": (
                    "LLM05 directly addresses improper output handling — "
                    "insufficient validation of LLM outputs before downstream "
                    "use, enabling XSS, SSRF, and code execution vulnerabilities "
                    "when LLM outputs are used in web rendering or code execution."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.DS-10", "confidence": 0.79,
                "rationale": (
                    "PR.DS-10 requires integrity of data in processing. "
                    "LLM outputs used in downstream systems must be treated "
                    "as untrusted input — the same integrity controls applied "
                    "to user-provided data apply to LLM-generated content."
                ),
            },
        ],
        "gaps_identified": [
            (
                "LLM outputs are trusted as safe by applications that use them. "
                "Application developers who understand the risk of injecting "
                "user input unsanitized into HTML or SQL often fail to apply "
                "the same principle to LLM outputs. LLM outputs are treated "
                "as trusted system content — they are not. They are generated "
                "from user-influenced inputs and can contain adversarially "
                "crafted content."
            ),
            (
                "LLM-generated code executed without review. Applications "
                "that use LLMs to generate code snippets, shell commands, "
                "or SQL queries and execute them directly create a code "
                "execution vulnerability — a user can craft prompts that "
                "cause the LLM to generate malicious code the application "
                "then executes."
            ),
            (
                "LLM outputs rendered in web interfaces without escaping. "
                "Applications that render LLM-generated content as HTML "
                "without escaping enable stored or reflected XSS attacks "
                "through adversarially crafted LLM outputs."
            ),
        ],
        "remediation_suggestions": [
            (
                "Treat LLM outputs as untrusted input: apply the same "
                "output encoding, sanitization, and validation to LLM "
                "outputs as to user-provided inputs. Encode before rendering, "
                "validate before executing."
            ),
            (
                "Never execute LLM-generated code directly: LLM-generated "
                "code requires human review or sandboxed execution with "
                "capability restrictions before production use."
            ),
            (
                "Use a content security policy and output encoding: "
                "web interfaces rendering LLM content use CSP headers "
                "and HTML encoding to prevent script execution from "
                "LLM-generated content."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Improper LLM output handling introduces the same vulnerability "
                "classes as improper input handling — XSS, command injection, "
                "SQL injection — through the LLM as a processing intermediary."
            ),
            "likelihood": "Moderate — LLM output handling vulnerabilities are identified in deployed applications.",
            "impact": "High — code execution or XSS through LLM output creates critical application security vulnerabilities.",
            "risk_owner_role": "CISO with Application Security.",
            "acceptance_rationale_guidance": (
                "Document: output handling approach for each LLM integration, "
                "testing coverage, and code execution restrictions."
            ),
            "review_period": "Annual security review. Triggered by new LLM integration deployments.",
            "compensating_controls_required": [
                "Static analysis scanning for LLM output injection vulnerabilities.",
                "WAF rules targeting LLM output exploitation patterns.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["OWASP_LLM_Top10_2025:chunk_5", "NIST_CSF_2.0:chunk_41"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0092", "source_type": "core",
        "category": "llm_security",
        "source_doc": "OWASP_LLM_Top10_2025",
        "source_section": "LLM05 Improper Output Handling — untrusted output used in rendering and execution",
        "created_by": "human", "reviewed": True,
        "framework_version": "OWASP LLM Top 10 2025 / CSF 2.0",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"LLM-generated outputs used in downstream systems shall be '
            "validated and sanitized before use, particularly when outputs "
            'are rendered in web interfaces or executed as code."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0093 ── Excessive LLM agent agency (nuanced) ───────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "LLM agents with access to external tools, APIs, or systems "
            "shall be granted only the minimum capabilities necessary "
            "for their intended function."
        ),
        "framework_mappings": [
            {
                "framework": "OWASP LLM Top 10 2025", "function": "AGENT SECURITY",
                "category": "LLM06 Excessive Agency", "confidence": 0.87,
                "rationale": (
                    "LLM06 directly addresses excessive agency — LLM agents "
                    "granted more permissions, capabilities, or autonomy than "
                    "required, enabling greater impact when manipulated or "
                    "when the model makes errors. Minimum capability scoping "
                    "is the primary mitigation."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.AA-05", "confidence": 0.85,
                "rationale": (
                    "PR.AA-05 requires access permissions and authorizations "
                    "to be defined based on least privilege. LLM agent "
                    "capabilities are permissions that must be scoped to "
                    "minimum necessary — the same principle as human access."
                ),
            },
        ],
        "gaps_identified": [
            (
                "LLM agents are provisioned with broad capabilities for "
                "convenience. An LLM agent given read/write access to a "
                "file system, broad database permissions, or unrestricted "
                "API access can take far-reaching actions if manipulated "
                "through prompt injection or if the model produces incorrect "
                "outputs. Capability scoping is treated as an implementation "
                "detail, not a security requirement."
            ),
            (
                "No human confirmation requirement for irreversible agent "
                "actions. LLM agents that can delete data, send emails, "
                "make purchases, or modify production systems operate "
                "autonomously without a confirmation step for irreversible "
                "actions. A prompt injection attack that causes an agent "
                "to delete records has already succeeded before any review."
            ),
            (
                "Agent capabilities are not reviewed after initial deployment. "
                "Agent permissions provisioned during development — often "
                "broadly scoped for ease of testing — remain in production "
                "without a minimum-privilege review."
            ),
        ],
        "remediation_suggestions": [
            (
                "Scope agent capabilities to minimum necessary: each agent "
                "function maps to the minimum permissions required. "
                "An agent that reads documents should not have write permissions. "
                "An agent that queries a database should not have delete permissions."
            ),
            (
                "Require human confirmation for irreversible actions: "
                "agent actions with irreversible consequences (deletion, "
                "financial transactions, external communications) require "
                "explicit human confirmation — not just agent confidence."
            ),
            (
                "Conduct agent privilege review before production deployment: "
                "agent capability scope is reviewed against intended function "
                "as part of the pre-deployment security review. Overly broad "
                "permissions are reduced before production access."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Overly capable LLM agents amplify the impact of prompt "
                "injection attacks and model errors — the agent's capabilities "
                "become the attack's blast radius."
            ),
            "likelihood": "Moderate — excessive agency is a design pattern commonly introduced for development convenience.",
            "impact": "High to Critical — data deletion, unauthorized transactions, or system modifications executed autonomously.",
            "risk_owner_role": "CISO with AI engineering.",
            "acceptance_rationale_guidance": (
                "Document: agent capability inventory, minimum privilege "
                "review status, and irreversible action confirmation requirements."
            ),
            "review_period": "Annual agent capability review. Triggered by agent scope expansion.",
            "compensating_controls_required": [
                "Agent action logging for all tool and API calls.",
                "Reversibility classification for all agent-accessible capabilities.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["OWASP_LLM_Top10_2025:chunk_6", "NIST_CSF_2.0:chunk_35"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0093", "source_type": "core",
        "category": "llm_security",
        "source_doc": "OWASP_LLM_Top10_2025",
        "source_section": "LLM06 Excessive Agency — agent privilege scoping and irreversible action controls",
        "created_by": "human", "reviewed": True,
        "framework_version": "OWASP LLM Top 10 2025 / CSF 2.0",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"LLM agents with access to external tools, APIs, or systems '
            "shall be granted only the minimum capabilities necessary "
            'for their intended function."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0094 ── Shadow LLM projects outside change control (nuanced) ───────────
EXAMPLES.append((
    {
        "control_text": (
            "LLM-powered applications and integrations shall be registered "
            "with the organizational change management process and security "
            "team before production deployment."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "GOVERN",
                "category": "GOVERN 6.1", "confidence": 0.71,
                "rationale": (
                    "GOVERN 6.1 requires policies and procedures to address "
                    "AI risks across deployment processes. Change management "
                    "registration ensures LLM deployments receive governance "
                    "review."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.PS-01", "confidence": 0.83,
                "rationale": (
                    "PR.PS-01 requires configuration management practices. "
                    "LLM application deployments are production configuration "
                    "changes requiring the same governance as other deployments."
                ),
            },
            {
                "framework": "OWASP LLM Top 10 2025", "function": "SUPPLY CHAIN",
                "category": "LLM03 Supply Chain Vulnerabilities", "confidence": 0.76,
                "rationale": (
                    "LLM03 addresses supply chain risks in LLM deployments — "
                    "including unvetted models, APIs, and plugins introduced "
                    "through shadow LLM projects outside the governance process. "
                    "Registration and security review addresses the supply chain "
                    "risk introduced by unsanctioned LLM tool integration."
                ),
            },
        ],
        "gaps_identified": [
            (
                "LLM projects are built and deployed outside the change control "
                "board. Development teams integrate LLM APIs into production "
                "applications — adding AI-powered features without security "
                "review, vendor risk assessment, data classification review, "
                "or organizational awareness. Projects built outside the CCB "
                "light introduce LLM-specific risks that no one in the "
                "security program knows about."
            ),
            (
                "LLM integration adds new data flows the security team "
                "hasn't assessed. An LLM API integration changes what "
                "data leaves the organization, what capabilities are "
                "available to users, and what the application can do — "
                "none of which is reviewed in a standard code deployment."
            ),
            (
                "LLM plugins and tools introduced by agents are not vetted. "
                "LLM agent frameworks allow runtime tool registration. "
                "Agents deployed outside the governance process may load "
                "unvetted plugins or tools that access external services "
                "or process organizational data."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define LLM integration as a registerable change type: "
                "any addition of LLM API calls, agent frameworks, or "
                "LLM-powered features to production systems requires "
                "a change ticket with LLM-specific required fields: "
                "model provider, data classification of inputs, tool/plugin "
                "list, and output handling approach."
            ),
            (
                "Require security review before LLM deployment: a lightweight "
                "security review covering data handling, access controls, "
                "prompt injection susceptibility, and output validation "
                "is required before production deployment."
            ),
            (
                "Inventory and assess existing shadow LLM integrations: "
                "a discovery exercise identifies LLM integrations already "
                "in production. Each is assessed retrospectively and "
                "either formally registered or decommissioned."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unregistered LLM deployments introduce unassessed data "
                "handling risks, vendor risks, and LLM-specific security "
                "vulnerabilities into production environments without "
                "organizational awareness."
            ),
            "likelihood": "High — shadow LLM development is confirmed across industries.",
            "impact": "High — unassessed LLM integrations create data exposure and security vulnerabilities at scale.",
            "risk_owner_role": "CISO with Change Management and AI governance.",
            "acceptance_rationale_guidance": (
                "Document: LLM discovery exercise results, registration "
                "process status, and known shadow LLM integrations."
            ),
            "review_period": "Quarterly LLM integration discovery audit.",
            "compensating_controls_required": [
                "AI API traffic monitoring to detect undisclosed LLM integrations.",
                "Developer awareness training on LLM registration requirements.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["OWASP_LLM_Top10_2025:chunk_3", "NIST_AI_RMF_1.0:chunk_22"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0094", "source_type": "core",
        "category": "llm_security",
        "source_doc": "SME_interview_20260515",
        "source_section": "Shadow LLM projects — unregistered deployments outside CCB",
        "created_by": "human", "reviewed": True,
        "framework_version": "OWASP LLM Top 10 2025 / AI RMF 1.0 / CSF 2.0",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"LLM-powered applications and integrations shall be registered '
            "with the organizational change management process and security "
            'team before production deployment."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0095 ── LLM supply chain risk (nuanced) ────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "LLM models, plugins, and libraries used in organizational "
            "deployments shall be sourced from vetted providers and "
            "assessed for supply chain risks prior to use."
        ),
        "framework_mappings": [
            {
                "framework": "OWASP LLM Top 10 2025", "function": "SUPPLY CHAIN",
                "category": "LLM03 Supply Chain Vulnerabilities", "confidence": 0.89,
                "rationale": (
                    "LLM03 directly addresses supply chain vulnerabilities — "
                    "risks from pre-trained models with backdoors, poisoned "
                    "training data, malicious plugins, and vulnerable LLM "
                    "framework dependencies."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-07", "confidence": 0.82,
                "rationale": (
                    "GV.SC-07 requires risks from suppliers and third parties "
                    "to be understood. LLM model providers, open-source "
                    "model repositories, and plugin authors are suppliers "
                    "requiring risk assessment."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Open-source LLM models from public repositories are used "
                "without security assessment. Models downloaded from Hugging "
                "Face, GitHub, or other repositories may contain backdoors, "
                "poisoned training data, or embedded malicious behaviors "
                "that are not detectable through standard testing. "
                "The same supply chain risk that applies to open-source "
                "software applies to open-source models — and is less "
                "well understood."
            ),
            (
                "LLM framework libraries are not included in software "
                "composition analysis. LangChain, LlamaIndex, Ollama, and "
                "similar LLM framework libraries have their own vulnerability "
                "histories. They are often excluded from SCA scanning "
                "because they are treated as AI tooling, not application "
                "dependencies."
            ),
            (
                "LLM plugins and tools loaded by agents are not vetted. "
                "Agent frameworks that support dynamic tool loading can "
                "introduce unvetted code at runtime — the plugin supply "
                "chain is not managed."
            ),
        ],
        "remediation_suggestions": [
            (
                "Establish an approved model registry: only models from the "
                "approved registry may be used in production. Models are "
                "assessed before registry inclusion: provenance, training "
                "data documentation, security testing, and provider reputation."
            ),
            (
                "Include LLM frameworks in SCA: LangChain, Ollama, and similar "
                "frameworks are included in software composition analysis "
                "scanning with the same SLA requirements as other application "
                "dependencies."
            ),
            (
                "Control plugin and tool loading: production LLM agents use "
                "a fixed, reviewed tool list. Dynamic plugin loading from "
                "external sources is disabled in production deployments."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unvetted LLM models and plugins introduce supply chain "
                "risks analogous to malicious open-source packages — "
                "embedded backdoors, poisoned behaviors, or malicious "
                "tools that execute within the organizational environment."
            ),
            "likelihood": "Moderate — LLM supply chain attacks are documented and increasing.",
            "impact": "Critical — model backdoors or malicious plugins can execute arbitrary actions within agent capabilities.",
            "risk_owner_role": "CISO with AI engineering and Application Security.",
            "acceptance_rationale_guidance": (
                "Document: approved model registry status, SCA coverage "
                "for LLM frameworks, and plugin vetting process."
            ),
            "review_period": "At each new model or plugin adoption.",
            "compensating_controls_required": [
                "Model integrity verification (checksum/signature) at deployment.",
                "Sandboxed model evaluation environment for new model assessment.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["OWASP_LLM_Top10_2025:chunk_3", "NIST_CSF_2.0:chunk_15"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0095", "source_type": "core",
        "category": "llm_security",
        "source_doc": "OWASP_LLM_Top10_2025",
        "source_section": "LLM03 Supply Chain Vulnerabilities — unvetted models and plugins",
        "created_by": "human", "reviewed": True,
        "framework_version": "OWASP LLM Top 10 2025 / CSF 2.0",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"LLM models, plugins, and libraries used in organizational '
            "deployments shall be sourced from vetted providers and "
            'assessed for supply chain risks prior to use."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0096 ── LLM logging and monitoring (nuanced) ───────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "LLM application interactions shall be logged to support "
            "security monitoring, incident investigation, and policy "
            "compliance verification."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "DETECT",
                "category": "DE.AE-03", "confidence": 0.83,
                "rationale": (
                    "DE.AE-03 requires event data to be collected and "
                    "correlated. LLM interaction logs are event data "
                    "required for detecting anomalous behavior, policy "
                    "violations, and potential security incidents."
                ),
            },
            {
                "framework": "OWASP LLM Top 10 2025", "function": "MONITORING",
                "category": "LLM06 Excessive Agency", "confidence": 0.74,
                "rationale": (
                    "Effective detection of LLM agent excessive agency and "
                    "manipulation requires logging of agent actions and "
                    "LLM outputs. Without logging, agent misuse is "
                    "undetectable."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 8.2", "confidence": 0.78,
                "rationale": (
                    "CIS 8.2 requires collecting audit logs. LLM interactions "
                    "are audit-relevant events — especially for deployed "
                    "LLM systems handling sensitive information or supporting "
                    "consequential decisions."
                ),
            },
        ],
        "gaps_identified": [
            (
                "LLM application interactions are not logged. Developers "
                "implement LLM integrations without logging requirements — "
                "API calls are made, outputs are used, and no record is kept. "
                "When a security incident involves an LLM-powered application, "
                "there is no log to investigate."
            ),
            (
                "Logging may conflict with data minimization. LLM interaction "
                "logs may capture sensitive data submitted in prompts — "
                "creating tension between security logging requirements "
                "and data minimization/retention requirements. This conflict "
                "is not resolved before deployment, resulting in either "
                "no logging or logging that violates privacy requirements."
            ),
            (
                "No alerting rules for LLM security events. Even where "
                "logging exists, alert rules for security-relevant LLM "
                "events — policy-violating outputs, unusual prompt patterns, "
                "excessive API consumption — are absent."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define LLM logging requirements: at minimum, log timestamp, "
                "user identifier, session ID, prompt hash (not full prompt "
                "for privacy), output category, and any policy flags triggered. "
                "Full prompt logging for high-security applications with "
                "appropriate retention controls."
            ),
            (
                "Resolve logging-privacy tension before deployment: define "
                "logging scope that satisfies security requirements while "
                "honoring data minimization. Prompt hashing, sensitive "
                "data redaction, and retention limits are design decisions "
                "made before deployment."
            ),
            (
                "Implement LLM security alert rules: alert on output policy "
                "violations, unusual consumption patterns, repeated injection "
                "attempt patterns, and errors suggesting probing activity."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "LLM applications without logging are security blind spots — "
                "incidents cannot be detected, investigated, or confirmed "
                "without interaction records."
            ),
            "likelihood": "High — LLM application logging is absent in most early deployments.",
            "impact": "High — inability to detect or investigate LLM security incidents.",
            "risk_owner_role": "CISO with AI engineering.",
            "acceptance_rationale_guidance": (
                "Document: logging approach, privacy-logging balance decision, "
                "and alert rule coverage."
            ),
            "review_period": "Annual logging adequacy review. Triggered by security incidents involving LLM systems.",
            "compensating_controls_required": [
                "Output content moderation API as a compensating detection control.",
                "Rate limiting as a compensating control for probe detection.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_71", "CIS_18:chunk_61"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0096", "source_type": "core",
        "category": "llm_security",
        "source_doc": "best_practice_20260515",
        "source_section": "LLM logging — absent interaction logs and privacy-logging tension",
        "created_by": "human", "reviewed": True,
        "framework_version": "OWASP LLM Top 10 2025 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"LLM application interactions shall be logged to support '
            "security monitoring, incident investigation, and policy "
            'compliance verification."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0097 ── System prompt leakage (nuanced) ────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "System prompts for LLM applications shall be treated as "
            "confidential and protected against extraction or disclosure "
            "through user interaction."
        ),
        "framework_mappings": [
            {
                "framework": "OWASP LLM Top 10 2025", "function": "CONFIDENTIALITY",
                "category": "LLM07 System Prompt Leakage", "confidence": 0.88,
                "rationale": (
                    "LLM07 directly addresses system prompt leakage — "
                    "techniques that extract system prompt content through "
                    "crafted user inputs. System prompts often contain "
                    "proprietary business logic, security instructions, "
                    "and organizational context that should remain confidential."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.DS-01", "confidence": 0.80,
                "rationale": (
                    "PR.DS-01 requires data at rest to be protected. "
                    "System prompts are data assets containing confidential "
                    "organizational information requiring protection equivalent "
                    "to other confidential data."
                ),
            },
        ],
        "gaps_identified": [
            (
                "System prompts contain sensitive business logic treated "
                "as non-sensitive. Organizations invest significant effort "
                "in crafting system prompts that define their AI product's "
                "behavior — then deploy them without confidentiality controls. "
                "System prompts extracted by competitors, researchers, or "
                "attackers reveal proprietary product differentiation and "
                "security controls."
            ),
            (
                "LLM applications are not tested for system prompt extraction "
                "vulnerabilities. Common techniques — ask the model to repeat "
                "its instructions, use role-play framing, ask for a summary "
                "of how it was configured — are not included in pre-deployment "
                "testing. Extraction vulnerabilities are discovered by users "
                "after deployment."
            ),
            (
                "Security instructions in system prompts provide false assurance. "
                "Organizations include security rules in system prompts "
                "(do not discuss competitors; do not reveal internal pricing) "
                "without testing whether those instructions can be bypassed. "
                "Prompt injection and jailbreak techniques commonly bypass "
                "system prompt security instructions."
            ),
        ],
        "remediation_suggestions": [
            (
                "Test for system prompt extraction before deployment: "
                "a structured set of extraction test cases (including "
                "indirect methods) is executed before production deployment. "
                "Models and application architectures that resist extraction "
                "are preferred."
            ),
            (
                "Minimize confidential content in system prompts: design "
                "LLM applications to store sensitive business logic outside "
                "the system prompt — in application code or retrieval systems — "
                "rather than in the prompt itself. Reduce what can be extracted."
            ),
            (
                "Do not rely on system prompt instructions as security controls: "
                "security controls implemented only in system prompts (do not "
                "discuss X, do not reveal Y) must be backed by application-layer "
                "controls. Treat system prompt security instructions as "
                "defense-in-depth, not as primary controls."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Extracted system prompts reveal proprietary business logic, "
                "security bypass techniques, and organizational context — "
                "enabling more effective attacks and competitive intelligence."
            ),
            "likelihood": "Moderate — system prompt extraction is a documented and actively practiced technique.",
            "impact": "Moderate to High — depends on system prompt content sensitivity.",
            "risk_owner_role": "CISO with AI engineering.",
            "acceptance_rationale_guidance": (
                "Document: system prompt content classification, extraction "
                "testing coverage, and application-layer backup for "
                "prompt-level security instructions."
            ),
            "review_period": "Annual testing. Triggered by security incidents or model updates.",
            "compensating_controls_required": [
                "Application-layer enforcement of security rules that duplicate system prompt instructions.",
                "Rate limiting on interactions that resemble extraction attempts.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["OWASP_LLM_Top10_2025:chunk_7", "NIST_CSF_2.0:chunk_38"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0097", "source_type": "core",
        "category": "llm_security",
        "source_doc": "OWASP_LLM_Top10_2025",
        "source_section": "LLM07 System Prompt Leakage — extraction techniques and false assurance",
        "created_by": "human", "reviewed": True,
        "framework_version": "OWASP LLM Top 10 2025 / CSF 2.0",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"System prompts for LLM applications shall be treated as '
            "confidential and protected against extraction or disclosure "
            'through user interaction."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0098 ── RAG data integrity (nuanced) ───────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Data sources used in Retrieval-Augmented Generation (RAG) "
            "pipelines shall be validated for integrity and protected "
            "against unauthorized modification."
        ),
        "framework_mappings": [
            {
                "framework": "OWASP LLM Top 10 2025", "function": "DATA INTEGRITY",
                "category": "LLM08 Vector and Embedding Weaknesses", "confidence": 0.84,
                "rationale": (
                    "LLM08 addresses vector and embedding weaknesses — including "
                    "attacks on RAG pipeline data sources and vector stores "
                    "that manipulate retrieved context to influence LLM outputs."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.DS-10", "confidence": 0.83,
                "rationale": (
                    "PR.DS-10 requires integrity of data during processing. "
                    "RAG data sources are inputs to the LLM processing pipeline — "
                    "their integrity directly determines the reliability and "
                    "safety of LLM outputs."
                ),
            },
        ],
        "gaps_identified": [
            (
                "RAG data sources receive less access control than the LLM "
                "application itself. Organizations implement authentication "
                "and authorization on the LLM application frontend while "
                "the underlying knowledge base, document store, or vector "
                "database has weaker or no access controls. Unauthorized "
                "modification of RAG data sources manipulates LLM outputs "
                "without touching the LLM itself."
            ),
            (
                "No integrity validation for retrieved content. RAG pipelines "
                "retrieve content from data sources without verifying that "
                "the content hasn't been modified. Documents poisoned with "
                "malicious instructions are retrieved and included in the "
                "LLM context — enabling indirect prompt injection through "
                "the RAG data source."
            ),
            (
                "Data source update authorization is undefined. Who is "
                "authorized to add, modify, or remove documents from the "
                "RAG knowledge base? Without defined authorization, any "
                "team member with data source access can modify the "
                "information the LLM uses to respond."
            ),
        ],
        "remediation_suggestions": [
            (
                "Apply access controls to RAG data sources equivalent to "
                "the LLM application: write access to RAG knowledge bases "
                "is restricted to authorized content managers. "
                "Read access is limited to the RAG retrieval service."
            ),
            (
                "Implement content integrity validation: content added to "
                "RAG data sources is validated before ingestion. "
                "Automated content scanning for injection patterns, "
                "policy violations, and anomalous content."
            ),
            (
                "Define RAG content authorization: a defined approval process "
                "for adding or modifying RAG knowledge base content, "
                "with audit logging of all content changes."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Compromised RAG data sources enable attackers to manipulate "
                "LLM outputs at scale without exploiting the LLM directly — "
                "the data the LLM retrieves becomes the attack vector."
            ),
            "likelihood": "Moderate — RAG pipeline security is an emerging area with known attack patterns.",
            "impact": "High — RAG data poisoning manipulates LLM outputs for all users who retrieve the affected content.",
            "risk_owner_role": "CISO with AI engineering.",
            "acceptance_rationale_guidance": (
                "Document: RAG data source access controls, content validation "
                "process, and authorization model for content updates."
            ),
            "review_period": "Annual security review of RAG pipeline. Triggered by data source architecture changes.",
            "compensating_controls_required": [
                "Content audit logging for all RAG data source modifications.",
                "Output monitoring for anomalous LLM responses suggesting data source manipulation.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["OWASP_LLM_Top10_2025:chunk_8", "NIST_CSF_2.0:chunk_41"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0098", "source_type": "core",
        "category": "llm_security",
        "source_doc": "OWASP_LLM_Top10_2025",
        "source_section": "LLM08 Vector and Embedding Weaknesses — RAG data source integrity",
        "created_by": "human", "reviewed": True,
        "framework_version": "OWASP LLM Top 10 2025 / CSF 2.0",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Data sources used in Retrieval-Augmented Generation (RAG) '
            "pipelines shall be validated for integrity and protected "
            'against unauthorized modification."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0099 ── LLM resource consumption controls (nuanced) ────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "LLM API usage shall be subject to rate limiting, consumption "
            "monitoring, and cost controls to prevent resource exhaustion "
            "and unauthorized usage."
        ),
        "framework_mappings": [
            {
                "framework": "OWASP LLM Top 10 2025", "function": "AVAILABILITY",
                "category": "LLM10 Unbounded Consumption", "confidence": 0.86,
                "rationale": (
                    "LLM10 directly addresses unbounded consumption — "
                    "the risk of excessive resource usage, denial of service, "
                    "and financial harm from uncontrolled LLM API usage. "
                    "Rate limiting and cost controls are the primary mitigations."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.AA-05", "confidence": 0.78,
                "rationale": (
                    "PR.AA-05 requires access permissions to be managed. "
                    "LLM API usage limits are access permission constraints — "
                    "defining how much resource a user or application can "
                    "consume through LLM API access."
                ),
            },
        ],
        "gaps_identified": [
            (
                "LLM API usage is uncapped at the application level. "
                "Organizations provision LLM API access without implementing "
                "per-user or per-application usage limits. A single user's "
                "automated script or a single API endpoint under attack "
                "can exhaust the organization's LLM API quota — generating "
                "significant unexpected costs and potentially denying "
                "LLM access to all other users."
            ),
            (
                "No anomalous consumption alerts. LLM usage patterns that "
                "deviate significantly from baseline — suggesting automated "
                "abuse, denial of service, or data exfiltration through "
                "repeated queries — generate no alerts. "
                "Discovery occurs through cost invoices, not monitoring."
            ),
            (
                "LLM cost attribution is absent. Without per-user or "
                "per-application cost attribution, the organization cannot "
                "identify which applications or users are driving "
                "consumption — making both cost management and security "
                "investigation difficult."
            ),
        ],
        "remediation_suggestions": [
            (
                "Implement per-user and per-application rate limits: "
                "LLM API access is mediated through an API gateway or "
                "access control layer that enforces per-entity rate limits. "
                "Limits are set based on expected usage patterns with "
                "headroom for legitimate peaks."
            ),
            (
                "Set cost alerts and hard caps: LLM API spending alerts "
                "at defined thresholds (50%, 80%, 95% of budget) and "
                "hard caps that disable access before runaway costs. "
                "Hard caps are reviewed and approved by the CISO."
            ),
            (
                "Implement usage attribution: LLM API calls are attributed "
                "to users and applications through API key and session "
                "tracking. Cost and usage reports are generated monthly "
                "per cost center."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unbounded LLM API consumption creates financial, availability, "
                "and operational risks — a single compromised API key or "
                "abused endpoint can exhaust organizational LLM access."
            ),
            "likelihood": "Moderate — LLM cost overruns from unauthorized use are a reported operational issue.",
            "impact": "High — financial and availability impact from unbounded API consumption.",
            "risk_owner_role": "CISO with AI engineering and Finance.",
            "acceptance_rationale_guidance": (
                "Document: rate limiting coverage, cost alert thresholds, "
                "and usage attribution mechanism."
            ),
            "review_period": "Monthly cost and usage review.",
            "compensating_controls_required": [
                "Hard spending caps at LLM API provider level.",
                "Monthly usage anomaly review.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["OWASP_LLM_Top10_2025:chunk_10", "NIST_CSF_2.0:chunk_35"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0099", "source_type": "core",
        "category": "llm_security",
        "source_doc": "OWASP_LLM_Top10_2025",
        "source_section": "LLM10 Unbounded Consumption — rate limiting and cost control gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "OWASP LLM Top 10 2025 / CSF 2.0",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"LLM API usage shall be subject to rate limiting, consumption '
            "monitoring, and cost controls to prevent resource exhaustion "
            'and unauthorized usage."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0100 ── LLM misinformation and hallucination controls (nuanced) ─────────
EXAMPLES.append((
    {
        "control_text": (
            "LLM applications producing factual outputs used in "
            "organizational decisions shall implement controls to "
            "reduce and detect misinformation and hallucinated content."
        ),
        "framework_mappings": [
            {
                "framework": "OWASP LLM Top 10 2025", "function": "RELIABILITY",
                "category": "LLM09 Misinformation", "confidence": 0.83,
                "rationale": (
                    "LLM09 addresses misinformation — LLMs generating "
                    "plausible but incorrect content that is treated as "
                    "accurate. This is a confirmed, real-world operational "
                    "risk across all generative AI deployments."
                ),
            },
            {
                "framework": "NIST AI RMF 1.0", "function": "MEASURE",
                "category": "MEASURE 2.1", "confidence": 0.68,
                "rationale": (
                    "MEASURE 2.1 requires test sets and metrics to be "
                    "documented. Hallucination rate testing and factual "
                    "accuracy metrics are measurement requirements for "
                    "LLM applications producing factual outputs."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Hallucination rate for deployed LLM applications is unknown. "
                "Organizations deploy LLM applications for research assistance, "
                "policy interpretation, and decision support without measuring "
                "the hallucination rate in their specific deployment context. "
                "The model's general accuracy is known; its accuracy for "
                "the organization's specific use case is not."
            ),
            (
                "No controls distinguish reliable from unreliable LLM outputs. "
                "LLM applications present all outputs with equivalent confidence — "
                "a correct answer and a hallucinated answer are presented "
                "identically. Users cannot distinguish them without independent verification."
            ),
            (
                "Downstream decisions based on hallucinated LLM content "
                "create organizational liability. When LLM-generated legal "
                "research cites non-existent cases, LLM-generated financial "
                "analysis references incorrect data, or LLM-generated policy "
                "interpretation misrepresents regulatory requirements — "
                "the organization is exposed regardless of whether the LLM "
                "was the cause."
            ),
        ],
        "remediation_suggestions": [
            (
                "Measure application-specific hallucination rate: before "
                "production deployment, evaluate the LLM's factual accuracy "
                "on a representative sample of the intended use case. "
                "Accuracy below an acceptable threshold requires mitigation "
                "before deployment."
            ),
            (
                "Implement RAG grounding for factual use cases: RAG architectures "
                "ground LLM outputs in verified source documents and can "
                "cite the source — enabling user verification and "
                "reducing hallucination for in-domain queries."
            ),
            (
                "Display uncertainty signals to users: where the LLM "
                "produces low-confidence outputs or lacks grounding sources, "
                "surface this to users. 'I'm not certain — please verify "
                "with authoritative sources' is a valid LLM response "
                "that should be enabled, not suppressed."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Hallucinated LLM content used in organizational decisions "
                "without detection creates factual errors in outputs, "
                "decisions, and communications — with organizational "
                "accountability for the errors regardless of the AI cause."
            ),
            "likelihood": "High — LLM hallucination in factual use cases is a confirmed risk at deployment.",
            "impact": "High for regulated or legal applications; Moderate for internal productivity use cases.",
            "risk_owner_role": "CISO with AI governance and process owners for each use case.",
            "acceptance_rationale_guidance": (
                "Document: use case accuracy measurement, grounding approach, "
                "and uncertainty signaling to users."
            ),
            "review_period": "Annual accuracy evaluation per use case.",
            "compensating_controls_required": [
                "Source citation requirements for all factual LLM outputs.",
                "Human expert review for high-stakes LLM-generated factual content.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["OWASP_LLM_Top10_2025:chunk_9", "NIST_AI_RMF_1.0:chunk_44"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0100", "source_type": "core",
        "category": "llm_security",
        "source_doc": "OWASP_LLM_Top10_2025",
        "source_section": "LLM09 Misinformation — hallucination detection and grounding controls",
        "created_by": "human", "reviewed": True,
        "framework_version": "OWASP LLM Top 10 2025 / AI RMF 1.0",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"LLM applications producing factual outputs used in '
            "organizational decisions shall implement controls to "
            'reduce and detect misinformation and hallucinated content."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0101 ── LLM data poisoning in fine-tuning (nuanced) ────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Training and fine-tuning data for organizational LLM deployments "
            "shall be validated for integrity and screened for malicious "
            "content prior to use."
        ),
        "framework_mappings": [
            {
                "framework": "OWASP LLM Top 10 2025", "function": "TRAINING SECURITY",
                "category": "LLM04 Data and Model Poisoning", "confidence": 0.85,
                "rationale": (
                    "LLM04 directly addresses data and model poisoning — "
                    "attacks where malicious content in training data introduces "
                    "backdoors, biases, or manipulated behaviors into the "
                    "fine-tuned model."
                ),
            },
            {
                "framework": "NIST AI RMF 1.0", "function": "MAP",
                "category": "MAP 2.2", "confidence": 0.69,
                "rationale": (
                    "MAP 2.2 requires identifying scientific findings relevant "
                    "to the AI system — including training data quality and "
                    "integrity characteristics that affect model reliability "
                    "and safety."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Fine-tuning data is not screened for malicious content. "
                "Organizations assembling fine-tuning datasets from multiple "
                "sources — web scrapes, internal documents, third-party datasets — "
                "do not systematically screen for adversarially crafted content "
                "designed to introduce backdoors or manipulate model behavior. "
                "Data poisoning requires only a small percentage of "
                "malicious training examples to be effective."
            ),
            (
                "No integrity validation for fine-tuning datasets. "
                "Dataset files used for fine-tuning are treated as "
                "trusted data without checksum verification or access "
                "audit trails. A compromised data pipeline that modifies "
                "training data is not detectable without integrity controls."
            ),
            (
                "Third-party fine-tuning datasets are used without provenance "
                "assessment. Pre-assembled fine-tuning datasets from public "
                "repositories may contain poisoned examples — the same "
                "supply chain risk that applies to pre-trained models "
                "applies to the data used to fine-tune them."
            ),
        ],
        "remediation_suggestions": [
            (
                "Implement training data validation pipeline: before fine-tuning, "
                "training data is screened for anomalous patterns, policy "
                "violations, and content designed to manipulate model behavior. "
                "Automated screening is supplemented by sampling-based "
                "human review."
            ),
            (
                "Maintain training data integrity: fine-tuning datasets are "
                "stored in access-controlled repositories with checksums. "
                "Any modification to training data is logged and reviewed."
            ),
            (
                "Assess provenance of third-party datasets: training datasets "
                "from external sources are reviewed for provenance, known "
                "contamination, and license compatibility before use."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Poisoned fine-tuning data introduces persistent behavioral "
                "manipulation into the model — backdoors and biases embedded "
                "in model weights that persist through deployment."
            ),
            "likelihood": "Low to Moderate — fine-tuning is less common than API use; risk is real when it occurs.",
            "impact": "Critical — model-level backdoors are persistent and difficult to detect after deployment.",
            "risk_owner_role": "CISO with AI engineering.",
            "acceptance_rationale_guidance": (
                "Document: training data validation process, integrity "
                "controls, and third-party dataset assessment."
            ),
            "review_period": "At each fine-tuning event.",
            "compensating_controls_required": [
                "Post-training adversarial testing to detect poisoning-induced behaviors.",
                "Model behavior baseline testing after fine-tuning to detect drift.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["OWASP_LLM_Top10_2025:chunk_4", "NIST_AI_RMF_1.0:chunk_35"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0101", "source_type": "core",
        "category": "llm_security",
        "source_doc": "OWASP_LLM_Top10_2025",
        "source_section": "LLM04 Data and Model Poisoning — fine-tuning dataset integrity",
        "created_by": "human", "reviewed": True,
        "framework_version": "OWASP LLM Top 10 2025 / AI RMF 1.0",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Training and fine-tuning data for organizational LLM deployments '
            "shall be validated for integrity and screened for malicious "
            'content prior to use."'
        ),
        "assistant_content": "populated by writer",
    },
))


# ── BATCH RUNNER ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\nControlSense — Writing batch_core_008_llm_security")
    print(f"{'─' * 56}")
    success = 0
    for analysis_dict, metadata_dict in EXAMPLES:
        if validate_and_write(analysis_dict, metadata_dict):
            success += 1
    print(f"{'─' * 56}")
    print(f"Written: {success} / {len(EXAMPLES)}")
    print(f"\nRun python3 training/writer.py to verify total count.")
