"""
ControlSense — Core Training Batch 007
Category: AI Governance
Examples: cs-0070 through cs-0089
Confidence note: AI RMF examples use 0.65-0.75 range per SME guidance —
  the domain is operationally early-stage and confidence is calibrated accordingly.
Run: python3 training/batch_core_007_ai_governance.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from training.writer import validate_and_write

EXAMPLES = []

# ── cs-0070 ── No AI use policy — fear and ambiguity (nuanced) ────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall establish and maintain a policy "
            "governing the acceptable use of artificial intelligence "
            "tools and systems by employees."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "GOVERN",
                "category": "GOVERN 1.1", "confidence": 0.74,
                "rationale": (
                    "GOVERN 1.1 requires policies, processes, and procedures "
                    "for AI risk management to be established and communicated. "
                    "An acceptable use policy is the foundational governance "
                    "document enabling consistent organizational AI use."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.PO-01", "confidence": 0.83,
                "rationale": (
                    "GV.PO-01 requires organizational cybersecurity policy "
                    "to be established, communicated, and enforced. "
                    "AI acceptable use is a cybersecurity policy domain "
                    "requiring the same governance."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No official guidance on AI tool usage creates two equally "
                "harmful outcomes: employees who assume anything is permitted "
                "(shadow AI, sensitive data in public LLMs) and employees "
                "who assume nothing is permitted (productivity loss, "
                "competitive disadvantage). Without policy, both groups "
                "operate in a governance vacuum — and the organization "
                "cannot hold either accountable."
            ),
            (
                "Employees are afraid to ask about AI use. When organizations "
                "have no official position on AI, employees who want to use "
                "AI tools avoid raising the question — uncertain whether "
                "asking signals non-compliance. This fear-driven silence "
                "means the gap is not surfaced through normal channels, "
                "and shadow AI use continues invisibly."
            ),
            (
                "No approved tool list means all employee AI tool selection "
                "is unsanctioned. Employees individually select, configure, "
                "and use AI tools without security assessment, data "
                "classification review, or procurement approval."
            ),
            (
                "Policy absence prevents enforcement. Without a defined "
                "acceptable use boundary, the organization cannot discipline "
                "misuse — including the sharing of proprietary or "
                "confidential data with external AI services."
            ),
        ],
        "remediation_suggestions": [
            (
                "Establish a tiered AI acceptable use policy: approved tools "
                "(security-assessed, procured), conditionally approved tools "
                "(permitted with data handling restrictions), and prohibited "
                "tools (banned, no exceptions). Each tier specifies permitted "
                "data classifications and required safeguards."
            ),
            (
                "Create a visible AI inquiry channel: employees should be "
                "able to ask 'can I use X AI tool for Y task?' and receive "
                "a prompt answer. Reducing the fear of asking is as important "
                "as having the policy."
            ),
            (
                "Publish and communicate the policy broadly: AI acceptable "
                "use policy is not a buried governance document — it is "
                "communicated through the same channels employees already "
                "use. Annual acknowledgment is required."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Absent AI use policy enables shadow AI use involving "
                "sensitive data, while simultaneously suppressing legitimate "
                "AI adoption through employee uncertainty."
            ),
            "likelihood": "High — shadow AI use without governance is universal in the absence of clear policy.",
            "impact": "High — sensitive data exposure through unsanctioned AI tools; regulatory and IP risk.",
            "risk_owner_role": "CISO with Legal, HR, and AI governance leadership as co-owners.",
            "acceptance_rationale_guidance": (
                "Document: interim guidance communicated while policy is "
                "developed, approved tool list, and inquiry process."
            ),
            "review_period": "Annual policy review. Triggered by major new AI tool deployments or regulatory changes.",
            "compensating_controls_required": [
                "Interim guidance memo communicating basic data handling restrictions for AI tools.",
                "DLP controls on data egress to known AI service endpoints.",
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
        "example_id": "cs-0070", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "SME_interview_20260515",
        "source_section": "AI governance — no policy, fear of asking, shadow AI",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall establish and maintain a policy '
            "governing the acceptable use of artificial intelligence "
            'tools and systems by employees."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0071 ── Shadow AI — no inventory of tools in use (nuanced) ─────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall maintain an inventory of all "
            "artificial intelligence tools and systems used within "
            "the organization, including employee-used external AI services."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "GOVERN",
                "category": "GOVERN 1.5", "confidence": 0.72,
                "rationale": (
                    "GOVERN 1.5 requires organizational risk policies to "
                    "include AI-specific risks. An AI tool inventory is "
                    "the prerequisite for applying those risk policies — "
                    "you cannot govern what you cannot identify."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.AM-02", "confidence": 0.84,
                "rationale": (
                    "ID.AM-02 requires software platforms and applications "
                    "to be inventoried. AI tools and services are software "
                    "platforms requiring the same asset management discipline."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 2.1", "confidence": 0.81,
                "rationale": (
                    "CIS 2.1 requires establishing and maintaining a software "
                    "asset inventory. AI tools are software assets — "
                    "unsanctioned AI tool use creates inventory gaps."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Shadow AI usage means the actual AI tool inventory far "
                "exceeds the sanctioned inventory. Employees use browser "
                "extensions, mobile apps, productivity tools with embedded AI, "
                "and direct API access to LLMs — none of which appear in "
                "procurement or asset management systems. The organization "
                "maintains a list of approved AI tools; it has no visibility "
                "into the much larger set of tools employees actually use."
            ),
            (
                "External AI service use cannot be detected without network "
                "monitoring. An employee pasting proprietary code into ChatGPT "
                "or a customer dataset into an AI analysis tool generates "
                "no internal system record. Shadow AI is invisible to "
                "traditional asset inventory processes."
            ),
            (
                "Embedded AI features in existing approved tools are not "
                "inventoried separately. Microsoft 365 Copilot, Salesforce "
                "Einstein, and similar AI features embedded in approved "
                "platforms may process sensitive data in ways that differ "
                "from the platform's base behavior — often without separate "
                "configuration, procurement, or security review."
            ),
        ],
        "remediation_suggestions": [
            (
                "Implement network-level AI service discovery: monitor egress "
                "traffic for connections to known AI service endpoints "
                "(OpenAI, Anthropic, Google AI, Hugging Face, etc.) to "
                "identify shadow AI usage patterns. Discovery informs policy, "
                "not just enforcement."
            ),
            (
                "Inventory embedded AI features in existing tools: review "
                "existing approved platforms for AI feature availability "
                "and opt-in/opt-out status. Each embedded AI feature is "
                "assessed for data handling and inventoried separately."
            ),
            (
                "Create an AI tool registration process: employees who want "
                "to use an AI tool not on the approved list submit a request. "
                "Lightweight security review with a defined response time "
                "(5 business days) reduces shadow use by making approval accessible."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unknown AI tool usage means sensitive organizational data "
                "is processed by services the security team has not assessed, "
                "creating uncontrolled data exposure and regulatory risk."
            ),
            "likelihood": "High — shadow AI tool use without visibility is universal.",
            "impact": "High — sensitive data in unsanctioned AI tools creates IP, privacy, and regulatory exposure.",
            "risk_owner_role": "CISO with Procurement and AI governance leadership.",
            "acceptance_rationale_guidance": (
                "Document: discovery mechanism status, known shadow AI tools, "
                "and interim data handling restrictions communicated to employees."
            ),
            "review_period": "Quarterly AI tool usage review via network monitoring.",
            "compensating_controls_required": [
                "DLP controls blocking upload of classified data to AI service endpoints.",
                "Employee training on prohibited data types in AI tools.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_14", "NIST_CSF_2.0:chunk_20"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0071", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "SME_interview_20260515",
        "source_section": "Shadow AI — invisible tool use and embedded AI feature gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall maintain an inventory of all '
            "artificial intelligence tools and systems used within "
            'the organization, including employee-used external AI services."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0072 ── AI projects outside change control (nuanced) ───────────────────
EXAMPLES.append((
    {
        "control_text": (
            "AI system development and deployment projects shall be "
            "registered with the organization's change control process "
            "and subject to security review prior to production deployment."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "GOVERN",
                "category": "GOVERN 6.1", "confidence": 0.71,
                "rationale": (
                    "GOVERN 6.1 requires policies and procedures to address "
                    "AI risks across the supply chain and organizational "
                    "deployment processes. Change control integration is "
                    "the primary mechanism for ensuring AI projects receive "
                    "governance review before production exposure."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.PS-01", "confidence": 0.82,
                "rationale": (
                    "PR.PS-01 requires configuration management practices. "
                    "AI system deployments are production changes requiring "
                    "the same configuration management discipline as "
                    "infrastructure or application deployments."
                ),
            },
        ],
        "gaps_identified": [
            (
                "AI projects are built outside change control board visibility. "
                "Teams experiment with, build, and deploy AI-powered features "
                "and tools without registering them with the CCB. "
                "The wild west dynamic is not limited to individual employees — "
                "entire project teams build production AI systems outside "
                "the governance structure. No security review, no data "
                "classification assessment, no vendor risk evaluation."
            ),
            (
                "No trigger for AI project registration. The change management "
                "process is triggered by infrastructure changes, code deployments, "
                "and configuration changes — but AI system deployment is "
                "not a defined change category. Teams interpret this as "
                "AI deployments not requiring change management."
            ),
            (
                "AI integrations are treated as feature additions, not new "
                "systems. Adding an LLM API call to an existing application "
                "is treated as a code change — it is reviewed as a code "
                "change, not as an AI system deployment with distinct risk "
                "characteristics (data handling, model behavior, output validation)."
            ),
            (
                "Decommissioning of AI projects is equally uncontrolled. "
                "Projects that are abandoned may leave API credentials active, "
                "training data in cloud storage, and model artifacts accessible "
                "without the organization knowing the project existed."
            ),
        ],
        "remediation_suggestions": [
            (
                "Add AI system deployment as a defined change category: "
                "change management templates include an AI/ML system deployment "
                "type with AI-specific required fields (model source, data "
                "classification, human oversight provisions, output validation)."
            ),
            (
                "Define AI project registration trigger: any project that "
                "uses a third-party AI API, trains or fine-tunes a model, "
                "or deploys AI-generated output to users requires registration."
            ),
            (
                "Establish AI decommissioning checklist: AI project retirement "
                "requires documented disposition of training data, model "
                "artifacts, and API credentials — included in offboarding "
                "documentation."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unregistered AI projects deploy sensitive data handling, "
                "model behavior, and user-facing AI output without security "
                "review — creating unassessed risk in production environments."
            ),
            "likelihood": "High — AI project governance through change management is rare in current organizational practice.",
            "impact": "High — production AI systems without security review may handle sensitive data improperly or produce harmful outputs.",
            "risk_owner_role": "CISO with AI governance leadership and Change Management process owner.",
            "acceptance_rationale_guidance": (
                "Document: AI system inventory, change management coverage "
                "for AI projects, and registration process status."
            ),
            "review_period": "Quarterly AI project registry audit against known deployed systems.",
            "compensating_controls_required": [
                "AI system discovery scanning (API traffic analysis, cloud cost monitoring for AI services).",
                "Quarterly self-attestation from development teams on active AI projects.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_22", "NIST_CSF_2.0:chunk_43"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0072", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "SME_interview_20260515",
        "source_section": "AI projects outside CCB — unregistered deployments and feature additions",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"AI system development and deployment projects shall be '
            "registered with the organization's change control process "
            'and subject to security review prior to production deployment."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0073 ── AI model inventory and lifecycle (nuanced) ─────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall maintain an inventory of AI models "
            "in use, including their intended purpose, data inputs, "
            "and deployment context."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "MAP",
                "category": "MAP 1.1", "confidence": 0.70,
                "rationale": (
                    "MAP 1.1 requires establishing context for AI risk "
                    "assessment, including intended purpose and deployment "
                    "context. An AI model inventory is the prerequisite for "
                    "applying MAP functions systematically across the "
                    "organization's AI portfolio."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.AM-02", "confidence": 0.83,
                "rationale": (
                    "ID.AM-02 requires software platforms and applications "
                    "to be inventoried. AI models are software assets "
                    "requiring inventory — especially as they may be "
                    "updated independently of the applications that use them."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No AI model inventory exists. Organizations deploy AI "
                "capabilities through a combination of third-party APIs, "
                "open-source models, fine-tuned models, and embedded AI "
                "in commercial tools — without a central record of what "
                "models are in use, what data they process, or who is "
                "responsible for them."
            ),
            (
                "Model provenance is unknown. When a model is updated by "
                "a third-party provider, the organization often doesn't know "
                "the model changed, what changed about it, or how the change "
                "may affect outputs in their specific deployment context."
            ),
            (
                "No lifecycle management for AI models. Models are deployed "
                "without defined review cycles, performance monitoring "
                "requirements, or decommissioning criteria. Models in "
                "production may be months or years behind the provider's "
                "current version without organizational awareness."
            ),
        ],
        "remediation_suggestions": [
            (
                "Establish AI model inventory: for each AI model in use, "
                "document model name/version, provider, intended purpose, "
                "input data classification, output type, deployment context, "
                "and system owner. Inventory is reviewed quarterly."
            ),
            (
                "Track model versions and update notifications: subscribe "
                "to provider model update notifications. Version changes "
                "trigger a lightweight re-evaluation of model behavior "
                "in the organizational deployment context."
            ),
            (
                "Define model lifecycle criteria: each model has defined "
                "review frequency, performance thresholds that trigger review, "
                "and decommissioning criteria. Lifecycle requirements are "
                "documented at model registration."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unknown AI models processing organizational data create "
                "uncontrolled data exposure, unpredictable output behavior, "
                "and inability to respond when model vulnerabilities are disclosed."
            ),
            "likelihood": "High — AI model inventory gaps mirror software asset inventory gaps in the early AI adoption phase.",
            "impact": "High — unknown models processing sensitive data create regulatory and operational risk.",
            "risk_owner_role": "CISO with AI governance leadership.",
            "acceptance_rationale_guidance": (
                "Document: known AI models in use, discovery mechanism, "
                "and inventory development timeline."
            ),
            "review_period": "Quarterly inventory review.",
            "compensating_controls_required": [
                "AI API usage monitoring to detect undocumented model calls.",
                "Model update notification subscriptions for all known providers.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_32", "NIST_CSF_2.0:chunk_20"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0073", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "AI model inventory — lifecycle and provenance gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall maintain an inventory of AI models '
            "in use, including their intended purpose, data inputs, "
            'and deployment context."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0074 ── Human oversight for AI decisions (nuanced) ─────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "AI systems used to support consequential decisions shall "
            "include defined human oversight mechanisms to review, "
            "validate, and override AI-generated outputs."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "MAP",
                "category": "MAP 5.2", "confidence": 0.73,
                "rationale": (
                    "MAP 5.2 requires practices and personnel for supporting "
                    "human oversight to be identified and documented. "
                    "This control directly implements the human oversight "
                    "requirement for AI systems in consequential decisions."
                ),
            },
            {
                "framework": "NIST AI RMF 1.0", "function": "MANAGE",
                "category": "MANAGE 1.1", "confidence": 0.68,
                "rationale": (
                    "MANAGE 1.1 requires determining whether the AI system "
                    "achieves its intended purpose with appropriate human "
                    "oversight. Oversight mechanisms are a required element "
                    "of AI system management."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OC-05", "confidence": 0.75,
                "rationale": (
                    "GV.OC-05 requires outcomes from cybersecurity activities "
                    "to inform and improve organizational policies. "
                    "AI system consequential decision oversight is an "
                    "operational context requirement for responsible AI deployment."
                ),
            },
        ],
        "gaps_identified": [
            (
                "'Consequential decisions' is undefined — each team determines "
                "which AI decisions require human oversight. In practice, "
                "the default is no oversight unless explicitly required. "
                "Credit decisions, hiring screening, medical triage support, "
                "and fraud detection are consequential by most definitions — "
                "and often fully automated."
            ),
            (
                "Human oversight is nominal, not substantive. A process that "
                "requires a human to 'review' AI output before action, "
                "where the human has no context, no ability to independently "
                "assess the AI's reasoning, and approves 99% of AI recommendations "
                "without change, provides no meaningful oversight — "
                "it is automation bias formalized as a process."
            ),
            (
                "Override mechanisms exist but are rarely used. The existence "
                "of an override capability does not produce effective oversight "
                "unless humans are trained and empowered to use it. "
                "Organizations track that an override process exists; "
                "they rarely track whether it is effectively exercised."
            ),
            (
                "No defined escalation when AI output is uncertain. Systems "
                "that express confidence scores or uncertainty measures "
                "have no defined threshold below which human review is "
                "required — confidence is surfaced but not acted upon."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define 'consequential decision' criteria: any AI-assisted "
                "decision with material impact on individuals (employment, "
                "credit, healthcare, legal, financial) requires human oversight. "
                "Classification criteria are documented and reviewed annually."
            ),
            (
                "Design for substantive oversight: human reviewers must have "
                "access to the AI system's inputs, the ability to independently "
                "assess the basis for the output, and genuine authority to "
                "override without process friction. Track override rate as a "
                "health metric — a 0% override rate signals automation bias."
            ),
            (
                "Define uncertainty-triggered escalation: AI systems producing "
                "outputs with confidence below a defined threshold automatically "
                "escalate to human review rather than producing a low-confidence "
                "automated decision."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Nominal human oversight in AI decision-making — humans "
                "approving AI outputs without genuine review — provides "
                "legal and ethical exposure equivalent to fully automated "
                "decisions without the accountability a human reviewer is "
                "assumed to provide."
            ),
            "likelihood": "High — automation bias in AI-assisted decisions is well-documented.",
            "impact": "Critical for regulated decisions — legal liability, regulatory violation, individual harm.",
            "risk_owner_role": "CISO with Legal, Compliance, and AI governance leadership.",
            "acceptance_rationale_guidance": (
                "Document: consequential decision classification, oversight "
                "mechanism design, and override rate metrics."
            ),
            "review_period": "Annual review of AI decision oversight effectiveness. Override rate tracked monthly.",
            "compensating_controls_required": [
                "Override rate monitoring — rates below 1% trigger oversight quality review.",
                "Annual audits of AI-assisted consequential decisions for accuracy and fairness.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_56", "NIST_CSF_2.0:chunk_13"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0074", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "Human oversight — automation bias and nominal review processes",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"AI systems used to support consequential decisions shall '
            "include defined human oversight mechanisms to review, "
            'validate, and override AI-generated outputs."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0075 ── AI risk classification and risk register (nuanced) ─────────────
EXAMPLES.append((
    {
        "control_text": (
            "AI systems shall be assessed for risk prior to deployment "
            "and results documented in the organizational risk register."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "MAP",
                "category": "MAP 5.1", "confidence": 0.71,
                "rationale": (
                    "MAP 5.1 requires likelihood and magnitude of each "
                    "identified AI impact to be estimated. Risk assessment "
                    "prior to deployment is the MAP function applied "
                    "at the AI system level."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-03", "confidence": 0.82,
                "rationale": (
                    "GV.RM-03 requires organizational cybersecurity risk "
                    "tolerance to be determined and communicated. AI system "
                    "risk assessment populates the risk register with AI "
                    "risks for organizational risk management."
                ),
            },
        ],
        "gaps_identified": [
            (
                "AI systems are not included in the organizational risk register. "
                "Enterprise risk registers capture infrastructure, vendor, "
                "and operational risks — AI systems are a new risk category "
                "not yet integrated. AI risks are managed ad hoc by AI "
                "teams without central visibility or organizational risk "
                "management oversight."
            ),
            (
                "No AI risk classification framework. General risk assessment "
                "frameworks applied to AI systems miss AI-specific risk "
                "dimensions: model bias, hallucination, adversarial robustness, "
                "training data quality, and output unpredictability have no "
                "equivalents in traditional risk assessment approaches."
            ),
            (
                "Pre-deployment AI risk assessment is not required. Organizations "
                "assess security risk before deploying new applications — "
                "but AI system deployments are treated as feature additions "
                "rather than new system deployments, bypassing the risk "
                "assessment gate."
            ),
        ],
        "remediation_suggestions": [
            (
                "Integrate AI risks into the enterprise risk register: "
                "each AI system is a risk register entry with AI-specific "
                "risk dimensions (model risk, output risk, data risk, "
                "oversight risk). Risk register is reviewed by the CISO "
                "and risk committee quarterly."
            ),
            (
                "Develop an AI risk classification framework: a tiered "
                "AI risk framework classifying systems by potential impact "
                "(high-risk: consequential decisions; medium-risk: "
                "productivity tools; low-risk: informational tools). "
                "Risk tier determines required governance controls."
            ),
            (
                "Require pre-deployment AI risk assessment: AI system "
                "registration in change management includes a required "
                "risk assessment using the AI risk classification framework."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "AI systems outside the risk register are unmanaged risks — "
                "organizational risk appetite is not applied to AI decisions, "
                "and AI risks are not visible to organizational risk governance."
            ),
            "likelihood": "High — AI risk register integration lags AI deployment velocity.",
            "impact": "High — unmanaged AI risk may accumulate to exceed organizational risk tolerance without awareness.",
            "risk_owner_role": "CISO and Chief Risk Officer as co-owners.",
            "acceptance_rationale_guidance": (
                "Document: AI risk register integration plan, classification "
                "framework development timeline, and interim risk governance approach."
            ),
            "review_period": "Quarterly risk register review including AI risk entries.",
            "compensating_controls_required": [
                "AI system registry reviewed quarterly for risk register inclusion.",
                "Interim AI risk reporting to CISO pending formal framework.",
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
        "example_id": "cs-0075", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "AI risk register — absent integration and no AI-specific classification",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"AI systems shall be assessed for risk prior to deployment '
            'and results documented in the organizational risk register."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0076 ── AI training data documentation (nuanced) ───────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall document the data sources used to "
            "train or fine-tune AI models, including data classification, "
            "provenance, and consent or licensing basis."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "MAP",
                "category": "MAP 2.2", "confidence": 0.69,
                "rationale": (
                    "MAP 2.2 requires scientific findings and engineering "
                    "considerations relevant to the AI system to be identified — "
                    "including training data characteristics that affect "
                    "model behavior, bias, and reliability."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.DS-01", "confidence": 0.77,
                "rationale": (
                    "PR.DS-01 requires data at rest to be protected. "
                    "Training data containing organizational or personal "
                    "information requires the same data protection as "
                    "any other sensitive data at rest."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Training data provenance is undocumented. Organizations "
                "using fine-tuned models often cannot answer: what data "
                "was the model trained on, does that data contain PII or "
                "confidential information, was the data licensed for "
                "training purposes, and is the model capable of reproducing "
                "training data in outputs?"
            ),
            (
                "Personal and sensitive data used in training creates "
                "regulatory exposure. AI models trained on employee data, "
                "customer data, or health information may retain that "
                "data in model weights and reproduce it in outputs — "
                "a form of data processing that may require explicit "
                "regulatory authorization."
            ),
            (
                "No licensing review for training data. Web-scraped data, "
                "licensed datasets, and proprietary data used for AI "
                "training may have copyright or licensing restrictions "
                "on training use — legal review is absent."
            ),
        ],
        "remediation_suggestions": [
            (
                "Require training data documentation at model registration: "
                "data sources, classification, volume, provenance, "
                "consent/licensing basis, and personal data inclusion "
                "are documented for each model."
            ),
            (
                "Require legal review for training data: legal counsel "
                "reviews training data licensing and privacy implications "
                "before fine-tuning or training begins."
            ),
            (
                "Implement training data access controls: training datasets "
                "containing sensitive data are stored with the same access "
                "controls as the underlying data — not as shared project "
                "files accessible to all ML engineers."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undocumented training data creates regulatory exposure "
                "when AI models process or reproduce personal or confidential "
                "information learned during training."
            ),
            "likelihood": "Moderate — training data documentation is absent in most early-stage AI programs.",
            "impact": "High — regulatory liability for personal data in AI training without legal basis.",
            "risk_owner_role": "CISO with Privacy Officer and Legal.",
            "acceptance_rationale_guidance": (
                "Document: training data inventory, licensing review "
                "status, and personal data inclusion for each active model."
            ),
            "review_period": "At each model training or fine-tuning event.",
            "compensating_controls_required": [
                "Personal data anonymization or removal before model training.",
                "Legal review gate for any training data use.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_35", "NIST_CSF_2.0:chunk_38"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0076", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "Training data — provenance, privacy, and licensing gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall document the data sources used to '
            "train or fine-tune AI models, including data classification, "
            'provenance, and consent or licensing basis."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0077 ── AI vendor risk governance (nuanced) ────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Third-party AI service providers shall be assessed for "
            "security and AI-specific risks, including data handling, "
            "model behavior, and training data practices."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "GOVERN",
                "category": "GOVERN 6.2", "confidence": 0.70,
                "rationale": (
                    "GOVERN 6.2 requires contingency processes for failures "
                    "in third-party AI systems. Third-party AI risk assessment "
                    "is the prerequisite for understanding where contingency "
                    "processes are required."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.SC-07", "confidence": 0.83,
                "rationale": (
                    "GV.SC-07 requires risks from suppliers and third parties "
                    "to be understood. AI service providers present unique "
                    "supply chain risks not covered by standard vendor "
                    "assessments — model behavior and training data practices "
                    "require AI-specific assessment dimensions."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Standard vendor questionnaires don't include AI-specific "
                "risk questions. Sending a security questionnaire to an AI "
                "service provider that asks about encryption, access controls, "
                "and incident response — but not about model training data, "
                "data retention for model improvement, output auditing, "
                "or adversarial robustness — produces an incomplete risk picture."
            ),
            (
                "AI providers may use customer data to improve their models. "
                "Many AI service agreements include provisions allowing "
                "customer input data to be used for model training. "
                "Organizations may unknowingly be contributing proprietary "
                "or personal data to the provider's model improvement "
                "without explicit organizational knowledge."
            ),
            (
                "No assessment of AI provider's own AI system security. "
                "AI providers use AI in their platforms — their own AI "
                "systems may have vulnerabilities, biases, or failure modes "
                "that affect the outputs delivered to the organization."
            ),
        ],
        "remediation_suggestions": [
            (
                "Develop AI-specific vendor assessment questions: "
                "training data practices (does the provider train on "
                "customer data?), data retention (how long is input data "
                "retained?), output auditing (can outputs be reviewed?), "
                "model versioning (how are model updates communicated?), "
                "adversarial testing (is the model tested for robustness?)."
            ),
            (
                "Review AI provider data use terms: legal review of AI "
                "service agreements specifically for data use and model "
                "training provisions. Opt out of customer data training "
                "use where available."
            ),
            (
                "Classify AI providers as critical vendors: AI service "
                "providers processing sensitive organizational data receive "
                "the same assessment rigor as other critical vendors — "
                "including annual reassessment."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "AI-specific vendor risks — training data use, output "
                "reliability, model behavior — are not captured by "
                "standard vendor assessments, creating unassessed exposure."
            ),
            "likelihood": "High — standard vendor questionnaires routinely miss AI-specific risk dimensions.",
            "impact": "High — proprietary data in AI provider training creates IP and regulatory exposure.",
            "risk_owner_role": "CISO with Procurement and Legal.",
            "acceptance_rationale_guidance": (
                "Document: AI vendor assessment questionnaire status, "
                "data use term review, and opt-out status."
            ),
            "review_period": "Annual AI vendor assessment with AI-specific questionnaire.",
            "compensating_controls_required": [
                "Data minimization for all inputs to external AI services.",
                "Contractual data use restrictions in AI provider agreements.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_22", "NIST_CSF_2.0:chunk_16"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0077", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "AI vendor risk — standard questionnaire gaps and training data use",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Third-party AI service providers shall be assessed for '
            "security and AI-specific risks, including data handling, "
            'model behavior, and training data practices."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0078 ── AI incident response (nuanced) ─────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall maintain incident response procedures "
            "for AI-specific security events, including model manipulation, "
            "data poisoning, and harmful output generation."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "GOVERN",
                "category": "GOVERN 5.1", "confidence": 0.68,
                "rationale": (
                    "GOVERN 5.1 requires organizational policies and practices "
                    "for responding to and recovering from AI risks. "
                    "AI-specific IR procedures are the operational implementation "
                    "of this governance requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "RESPOND",
                "category": "RS.MA-01", "confidence": 0.82,
                "rationale": (
                    "RS.MA-01 requires the incident response plan to be "
                    "executed. Standard IR plans don't address AI-specific "
                    "incident types — model manipulation and data poisoning "
                    "require different containment and investigation procedures."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Standard IR playbooks don't address AI-specific incident types. "
                "A ransomware playbook, breach notification playbook, and "
                "DDoS playbook exist — but there is no playbook for a "
                "prompt injection attack that caused the AI to produce "
                "harmful outputs, a discovered training data poisoning event, "
                "or an AI system generating discriminatory or legally "
                "problematic outputs at scale."
            ),
            (
                "AI incident detection is undefined. What constitutes an "
                "AI security incident — anomalous output patterns, unexpected "
                "model behavior, evidence of prompt injection — is not "
                "defined, so detection thresholds cannot be set."
            ),
            (
                "Containment procedures for AI systems differ from standard "
                "IR. Containing a compromised AI system may require disabling "
                "the API endpoint, rolling back to a previous model version, "
                "or quarantining training data — procedures that don't exist "
                "in standard IR toolkits."
            ),
        ],
        "remediation_suggestions": [
            (
                "Develop AI-specific incident playbooks: at minimum, playbooks "
                "for harmful output generation at scale, prompt injection "
                "attack, discovered training data poisoning, and AI API "
                "abuse. Each playbook defines detection criteria, "
                "containment, eradication, and recovery."
            ),
            (
                "Define AI incident classification criteria: what output "
                "patterns, model behaviors, or external reports constitute "
                "an AI security incident requiring playbook activation."
            ),
            (
                "Test AI incident response annually: tabletop exercises "
                "include at least one AI-specific scenario. AI team members "
                "are included in IR exercises."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "AI incidents without defined response procedures produce "
                "improvised, uncoordinated responses — extending harmful "
                "output duration, evidence loss, and organizational exposure."
            ),
            "likelihood": "Moderate — AI-specific incidents are increasing in frequency as AI deployment scales.",
            "impact": "High — AI system compromise or harmful output at scale creates legal, reputational, and regulatory exposure.",
            "risk_owner_role": "CISO with AI governance leadership.",
            "acceptance_rationale_guidance": (
                "Document: AI incident classification criteria, playbook "
                "development status, and AI team IR training."
            ),
            "review_period": "Annual playbook review. Post-incident review after any AI security event.",
            "compensating_controls_required": [
                "AI output monitoring for anomalous patterns triggering human review.",
                "AI API circuit breaker enabling rapid disablement during incidents.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_65", "NIST_CSF_2.0:chunk_55"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0078", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "AI incident response — absent AI-specific playbooks",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall maintain incident response procedures '
            "for AI-specific security events, including model manipulation, "
            'data poisoning, and harmful output generation."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0079 ── AI model monitoring and drift (nuanced) ────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Deployed AI systems shall be monitored for performance "
            "degradation, behavioral drift, and outputs that diverge "
            "from intended system behavior."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "MANAGE",
                "category": "MANAGE 4.1", "confidence": 0.71,
                "rationale": (
                    "MANAGE 4.1 requires post-deployment monitoring plans "
                    "for AI systems to be implemented. Continuous monitoring "
                    "for performance drift and behavioral anomalies is the "
                    "primary MANAGE 4.1 mechanism."
                ),
            },
            {
                "framework": "NIST AI RMF 1.0", "function": "MEASURE",
                "category": "MEASURE 2.5", "confidence": 0.67,
                "rationale": (
                    "MEASURE 2.5 requires AI systems to be evaluated for "
                    "trustworthiness characteristics. Post-deployment monitoring "
                    "extends this evaluation from pre-deployment testing to "
                    "ongoing production observation."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "DETECT",
                "category": "DE.CM-09", "confidence": 0.78,
                "rationale": (
                    "DE.CM-09 requires computing hardware and software to "
                    "be monitored for unauthorized activity. AI model "
                    "behavioral monitoring is an extension of this requirement "
                    "to AI system outputs and performance metrics."
                ),
            },
        ],
        "gaps_identified": [
            (
                "AI models deployed without ongoing monitoring accumulate "
                "performance drift silently. Models trained on historical "
                "data degrade as the world changes — the model's training "
                "distribution diverges from production data distribution. "
                "Without monitoring, this drift is discovered through "
                "user complaints or downstream failures, not through "
                "proactive detection."
            ),
            (
                "No defined performance thresholds trigger review. "
                "Monitoring without defined thresholds is observation without "
                "action — performance metrics are available but no one "
                "knows when they indicate a problem requiring intervention."
            ),
            (
                "AI model behavioral anomalies may indicate security events. "
                "Unusual output patterns, unexpected topic responses, and "
                "sudden behavior changes may indicate model tampering, "
                "data poisoning, or adversarial manipulation — not just "
                "performance degradation. Monitoring purely for accuracy "
                "misses security-relevant signals."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define monitoring metrics and thresholds per AI system: "
                "accuracy, confidence distribution, output diversity, "
                "latency, and error rates — with defined thresholds that "
                "trigger review, retraining, or rollback."
            ),
            (
                "Monitor for behavioral anomalies alongside performance: "
                "sudden changes in output distribution, topic drift, or "
                "unusual response patterns trigger security team review, "
                "not just model team review."
            ),
            (
                "Define model refresh and retraining cadence: each deployed "
                "model has a defined retraining schedule based on expected "
                "data drift rate. Ad hoc retraining without governance "
                "is replaced by scheduled model lifecycle events."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unmonitored AI models degrade silently, produce increasingly "
                "unreliable outputs, and may exhibit security-relevant "
                "behavioral changes without detection."
            ),
            "likelihood": "High — AI model monitoring is nascent in most organizations.",
            "impact": "Moderate to High — depending on criticality of AI system use case.",
            "risk_owner_role": "CISO with AI engineering team.",
            "acceptance_rationale_guidance": (
                "Document: monitoring metrics defined, thresholds set, "
                "review trigger process, and security team involvement "
                "in behavioral anomaly detection."
            ),
            "review_period": "Monthly review of AI system performance metrics.",
            "compensating_controls_required": [
                "Human review sampling of AI outputs for quality and safety.",
                "User feedback mechanism for reporting anomalous AI behavior.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_72", "NIST_CSF_2.0:chunk_71"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0079", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "AI model monitoring — drift detection and behavioral anomaly gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Deployed AI systems shall be monitored for performance '
            "degradation, behavioral drift, and outputs that diverge "
            'from intended system behavior."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0080 ── AI output validation (nuanced) ─────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "AI-generated outputs used in organizational processes "
            "shall be validated for accuracy, appropriateness, and "
            "alignment with intended system behavior before use."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "MEASURE",
                "category": "MEASURE 2.1", "confidence": 0.69,
                "rationale": (
                    "MEASURE 2.1 requires test sets, metrics, and details "
                    "to be documented. Output validation extends the "
                    "measurement function into production — testing that "
                    "deployed model outputs meet quality and safety standards."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.DS-10", "confidence": 0.74,
                "rationale": (
                    "PR.DS-10 requires the integrity of data to be protected "
                    "during processing. AI outputs used in organizational "
                    "processes must have integrity validation — hallucinatory "
                    "or manipulated outputs are integrity failures."
                ),
            },
        ],
        "gaps_identified": [
            (
                "AI outputs are used directly in organizational processes "
                "without validation. AI-generated code is deployed, "
                "AI-drafted contracts are sent, AI-produced reports are "
                "distributed, and AI-generated analysis is actioned — "
                "without systematic validation that the output is accurate, "
                "appropriate, or safe."
            ),
            (
                "No validation mechanism for hallucinated content. "
                "Generative AI models produce confident, well-formatted "
                "outputs that may contain factual errors, fabricated citations, "
                "or invented data. Without validation, hallucinated content "
                "enters organizational processes indistinguishably from "
                "accurate content."
            ),
            (
                "Validation requirements are not defined per AI use case. "
                "A generative AI tool used for internal email drafting "
                "has different validation requirements than an AI used "
                "for regulatory filing support. Uniform validation policy "
                "either over-constrains low-risk uses or under-constrains "
                "high-risk uses."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define validation requirements by AI use case risk tier: "
                "high-risk AI outputs (consequential decisions, customer-facing, "
                "regulatory) require independent validation before use. "
                "Medium-risk outputs require spot-check validation. "
                "Low-risk outputs may be used with general awareness of "
                "AI limitations."
            ),
            (
                "Implement factual grounding for generative AI: RAG "
                "(Retrieval-Augmented Generation) architectures ground "
                "AI outputs in verified source documents — reducing "
                "hallucination risk in knowledge-intensive use cases."
            ),
            (
                "Train users to validate AI outputs: employees using AI "
                "tools receive training on AI limitations, hallucination "
                "patterns, and how to verify AI-generated content against "
                "authoritative sources."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unvalidated AI outputs used in organizational processes "
                "introduce factual errors, harmful content, and unreliable "
                "information into decisions, communications, and deliverables."
            ),
            "likelihood": "High — AI output validation processes are absent in most early AI deployments.",
            "impact": "Variable — low for internal drafting, critical for regulatory, legal, or medical applications.",
            "risk_owner_role": "CISO with AI governance and process owners for each AI use case.",
            "acceptance_rationale_guidance": (
                "Document: validation requirements by use case, user "
                "training status, and grounding mechanisms for generative AI."
            ),
            "review_period": "Annual review of validation requirements as AI use cases expand.",
            "compensating_controls_required": [
                "User training on AI output validation before AI tool access.",
                "High-risk AI use case review process before deployment.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_44", "NIST_CSF_2.0:chunk_41"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0080", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "AI output validation — hallucination risk and unvalidated use",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"AI-generated outputs used in organizational processes '
            "shall be validated for accuracy, appropriateness, and "
            'alignment with intended system behavior before use."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0081 ── AI decommissioning (nuanced) ───────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "AI systems shall be formally decommissioned when no longer "
            "in use, including secure disposal of models, training data, "
            "and associated credentials."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "GOVERN",
                "category": "GOVERN 1.7", "confidence": 0.70,
                "rationale": (
                    "GOVERN 1.7 requires processes for decommissioning and "
                    "phasing out AI systems safely. Formal decommissioning "
                    "with credential and data disposal directly implements "
                    "this requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.PS-02", "confidence": 0.79,
                "rationale": (
                    "PR.PS-02 requires software to be maintained, replaced, "
                    "and removed commensurate with risk. AI system removal "
                    "follows the same software lifecycle discipline."
                ),
            },
        ],
        "gaps_identified": [
            (
                "AI projects abandoned without formal decommissioning leave "
                "active API credentials, training data in cloud storage, "
                "and model artifacts accessible indefinitely. The project "
                "may have been 'stopped' operationally — but the underlying "
                "infrastructure remains active, the data persists, and "
                "the credentials still work. Shadow AI decommissioning "
                "mirrors shadow AI deployment: informal and undocumented."
            ),
            (
                "Training data disposal is not addressed. Model artifacts "
                "may be deleted while training datasets — which may contain "
                "sensitive organizational data — persist in project storage "
                "locations accessible to team members who have since moved "
                "to other projects."
            ),
            (
                "No decommissioning trigger. AI project retirement has no "
                "defined trigger — it is initiated when someone notices "
                "the project is inactive, which may be months or years "
                "after actual use ended."
            ),
        ],
        "remediation_suggestions": [
            (
                "Add AI system decommissioning to the AI lifecycle: "
                "each registered AI system has a defined review trigger "
                "(inactivity threshold, project closure, product retirement) "
                "that initiates a decommissioning workflow."
            ),
            (
                "Define AI decommissioning checklist: API credential "
                "revocation, model artifact deletion or archival, training "
                "data disposal per data retention policy, access removal, "
                "and registry update."
            ),
            (
                "Inactivity monitoring for AI systems: AI API endpoints "
                "with no activity for 90 days trigger a review — "
                "active use confirmed or decommissioning initiated."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Informally abandoned AI systems leave active credentials "
                "and sensitive training data as unmanaged attack surfaces "
                "and data exposure risks."
            ),
            "likelihood": "High — AI project abandonment without decommissioning is common given rapid experimentation pace.",
            "impact": "Moderate to High — depends on sensitivity of training data and breadth of credential access.",
            "risk_owner_role": "CISO with AI governance and data management.",
            "acceptance_rationale_guidance": (
                "Document: known inactive AI projects, decommissioning "
                "workflow status, and inactivity monitoring coverage."
            ),
            "review_period": "Quarterly inactivity review for all registered AI systems.",
            "compensating_controls_required": [
                "API credential expiry requiring active renewal.",
                "Cloud storage lifecycle policies on AI project storage.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_18", "NIST_CSF_2.0:chunk_44"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0081", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "AI decommissioning — abandoned projects with active credentials and data",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"AI systems shall be formally decommissioned when no longer '
            "in use, including secure disposal of models, training data, "
            'and associated credentials."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0082 ── Employee AI training and acceptable use awareness (nuanced) ─────
EXAMPLES.append((
    {
        "control_text": (
            "Employees shall receive training on the organization's "
            "AI acceptable use policy, AI limitations, and data handling "
            "requirements when using AI tools."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "GOVERN",
                "category": "GOVERN 2.2", "confidence": 0.73,
                "rationale": (
                    "GOVERN 2.2 requires personnel to receive AI risk "
                    "management training. Employee training on acceptable "
                    "use and limitations directly implements this requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.AT-01", "confidence": 0.82,
                "rationale": (
                    "PR.AT-01 requires personnel to be informed and trained. "
                    "AI acceptable use training is a workforce education "
                    "requirement for the AI tool access employees now have."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 14.2", "confidence": 0.77,
                "rationale": (
                    "CIS 14.2 requires training workforce members on security "
                    "awareness. AI-specific awareness training covers risks "
                    "that general security awareness doesn't address."
                ),
            },
        ],
        "gaps_identified": [
            (
                "General security awareness training doesn't cover AI-specific "
                "risks. Employees know not to click phishing links; they have "
                "not been trained on: which AI tools are approved, what data "
                "can be entered into AI tools, how to evaluate AI output "
                "reliability, and that AI responses can be confidently wrong."
            ),
            (
                "Training is absent because the policy doesn't exist yet. "
                "The training program cannot be built until the acceptable "
                "use policy is defined — creating a chicken-and-egg gap "
                "where both the policy and training are deferred."
            ),
            (
                "Role-specific AI risks are not addressed. A finance employee "
                "using AI to analyze vendor contracts has different data "
                "handling risks than a developer using AI for code generation. "
                "Generic AI awareness training misses role-specific exposure."
            ),
        ],
        "remediation_suggestions": [
            (
                "Add AI awareness module to security awareness program: "
                "approved tool list, prohibited data types, hallucination "
                "awareness, and reporting process for suspected AI misuse. "
                "Deploy before or concurrent with any AI tool rollout."
            ),
            (
                "Develop role-specific AI risk guidance: AI use guidance "
                "tailored to high-risk roles (legal, finance, HR, "
                "engineering) covering the specific data handling risks "
                "for that function."
            ),
            (
                "Include AI training in new employee onboarding: AI acceptable "
                "use training is required before AI tool access is provisioned, "
                "not after."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Employees using AI tools without training are making "
                "unguided data handling decisions — creating shadow AI "
                "risk, sensitive data exposure, and unvalidated AI output "
                "use in organizational processes."
            ),
            "likelihood": "High — AI tool use precedes AI training in most organizations.",
            "impact": "High — untrained employees are the primary vector for sensitive data in external AI services.",
            "risk_owner_role": "CISO with HR and AI governance leadership.",
            "acceptance_rationale_guidance": (
                "Document: training completion status, training content "
                "coverage of AI risks, and role-specific guidance availability."
            ),
            "review_period": "Annual training refresh. Triggered by new AI tool deployments or policy changes.",
            "compensating_controls_required": [
                "DLP controls as technical backstop to untrained employee data handling decisions.",
                "AI tool access contingent on training completion.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_26", "NIST_CSF_2.0:chunk_36"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0082", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "SME_interview_20260515",
        "source_section": "AI training — absent awareness program and role-specific gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Employees shall receive training on the organization\'s '
            "AI acceptable use policy, AI limitations, and data handling "
            'requirements when using AI tools."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0083 ── AI bias and fairness assessment (nuanced) ──────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "AI systems used in decisions affecting individuals shall "
            "be assessed for bias and fairness prior to deployment "
            "and on a defined periodic basis."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "MEASURE",
                "category": "MEASURE 2.5", "confidence": 0.70,
                "rationale": (
                    "MEASURE 2.5 requires AI systems to be evaluated for "
                    "trustworthiness characteristics including fairness. "
                    "Bias assessment prior to deployment and periodically "
                    "is the primary mechanism for meeting this requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OC-03", "confidence": 0.78,
                "rationale": (
                    "GV.OC-03 requires legal and regulatory requirements "
                    "to inform risk management. Anti-discrimination law, "
                    "EEOC guidance for AI hiring tools, and emerging AI "
                    "fairness regulations are legal requirements for "
                    "AI systems affecting individuals."
                ),
            },
        ],
        "gaps_identified": [
            (
                "AI bias assessment is treated as optional. Organizations "
                "deploy AI tools for hiring screening, loan decisions, "
                "and similar individual-affecting applications without "
                "bias testing. The burden of proof is reversed: bias is "
                "assumed absent until complaints surface, rather than "
                "assessed and addressed proactively."
            ),
            (
                "No methodology defined for bias assessment. 'Assess for bias' "
                "without a defined methodology — what metrics, what "
                "demographic groups, what acceptable disparate impact "
                "threshold — cannot be consistently executed or evaluated."
            ),
            (
                "Bias can be introduced by model updates from the provider. "
                "A third-party AI tool that passes initial bias assessment "
                "may introduce bias through a model update. "
                "Continuous monitoring for bias, not just pre-deployment "
                "assessment, is required."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define bias assessment requirements by AI risk tier: "
                "AI systems in consequential individual-affecting decisions "
                "require bias assessment with documented methodology, "
                "demographic group analysis, and acceptable disparate "
                "impact thresholds before deployment."
            ),
            (
                "Engage legal counsel on AI fairness obligations: "
                "EEOC guidance on AI hiring tools, CFPB guidance on "
                "AI credit decisions, and emerging state AI fairness "
                "laws create specific obligations that must inform "
                "assessment methodology."
            ),
            (
                "Monitor for bias on an ongoing basis: model updates "
                "and data distribution shifts can introduce bias after "
                "initial assessment. Ongoing monitoring with defined "
                "re-assessment triggers."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unassessed AI bias in individual-affecting decisions creates "
                "discriminatory outcomes and regulatory liability — compounded "
                "by AI's ability to apply bias at scale without human "
                "judgment intervening."
            ),
            "likelihood": "Moderate — AI bias testing is absent in most early deployments outside highly regulated contexts.",
            "impact": "Critical for regulated use cases — EEOC, CFPB enforcement risk; individual harm at scale.",
            "risk_owner_role": "CISO with Legal, HR, and Compliance.",
            "acceptance_rationale_guidance": (
                "Document: AI systems affecting individuals, bias assessment "
                "methodology, legal counsel review status."
            ),
            "review_period": "Annual bias assessment. Triggered by model updates.",
            "compensating_controls_required": [
                "Legal review before deploying any AI system in individual-affecting decisions.",
                "Human review process for decisions flagged by AI in protected categories.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_46", "NIST_CSF_2.0:chunk_14"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0083", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "AI bias assessment — absent methodology and continuous monitoring",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"AI systems used in decisions affecting individuals shall '
            "be assessed for bias and fairness prior to deployment "
            'and on a defined periodic basis."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0084 ── AI explainability (nuanced) ────────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "AI systems supporting decisions subject to regulatory "
            "explanation requirements shall provide or support "
            "explainable outputs."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "MAP",
                "category": "MAP 1.6", "confidence": 0.67,
                "rationale": (
                    "MAP 1.6 requires AI development and deployment teams "
                    "to be committed to transparency. Explainability is "
                    "the technical implementation of transparency for "
                    "regulated AI decisions."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OC-03", "confidence": 0.79,
                "rationale": (
                    "GV.OC-03 requires legal requirements to inform risk "
                    "management. Adverse action notice requirements (FCRA, "
                    "ECOA), GDPR right to explanation, and EU AI Act "
                    "transparency requirements are legal drivers for "
                    "AI explainability."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Black-box AI models are deployed in regulated decision contexts "
                "without explainability capability. A neural network or "
                "ensemble model that cannot produce a human-readable "
                "explanation for its output cannot meet adverse action "
                "notice requirements, GDPR Article 22 obligations, or "
                "regulatory examiner expectations in financial services."
            ),
            (
                "Explainability requirements are not assessed before model "
                "selection. Model selection is driven by accuracy and "
                "performance — regulatory explainability requirements are "
                "not treated as a model selection constraint. An accurate "
                "black-box model that cannot explain its decisions may be "
                "legally unusable for regulated applications."
            ),
            (
                "Post-hoc explainability tools (LIME, SHAP) are often "
                "insufficient for regulatory compliance. Post-hoc "
                "explanations approximate model behavior — regulators "
                "and courts may not accept approximations as genuine "
                "explanations."
            ),
        ],
        "remediation_suggestions": [
            (
                "Assess explainability requirements at model selection: "
                "the regulatory context for each AI deployment determines "
                "explainability requirements before model architecture is selected. "
                "Black-box models are not selected for regulated applications "
                "without a legal assessment of explainability sufficiency."
            ),
            (
                "Involve legal counsel in explainability assessment: the "
                "sufficiency of explainability methods for specific regulatory "
                "requirements (FCRA, ECOA, GDPR) requires legal interpretation — "
                "technical explainability is a necessary but not sufficient "
                "condition."
            ),
            (
                "Document explainability approach per AI system: each AI "
                "system in a regulated context documents its explainability "
                "method, the regulatory requirement it addresses, and the "
                "legal review confirming sufficiency."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Black-box AI in regulated decision contexts creates "
                "regulatory enforcement risk when the organization cannot "
                "explain adverse decisions to affected individuals or regulators."
            ),
            "likelihood": "Moderate — explainability requirements are well-established in financial services and healthcare; emerging in other sectors.",
            "impact": "Critical for regulated use cases — regulatory enforcement, class action exposure.",
            "risk_owner_role": "CISO with Legal and Compliance.",
            "acceptance_rationale_guidance": (
                "Document: regulated AI applications, explainability "
                "approach, and legal counsel review of regulatory sufficiency."
            ),
            "review_period": "Annual review as regulatory landscape evolves.",
            "compensating_controls_required": [
                "Legal review required before deploying AI in any regulated decision context.",
                "Human reviewer capable of explaining decision basis as backup to AI explanation.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_32", "NIST_CSF_2.0:chunk_14"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0084", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "AI explainability — black-box models in regulated contexts",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"AI systems supporting decisions subject to regulatory '
            "explanation requirements shall provide or support "
            'explainable outputs."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0085 ── AI adversarial testing (nuanced) ───────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "AI systems shall be tested for adversarial robustness "
            "including susceptibility to prompt injection, adversarial "
            "inputs, and output manipulation prior to production deployment."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "MEASURE",
                "category": "MEASURE 2.5", "confidence": 0.71,
                "rationale": (
                    "MEASURE 2.5 requires AI systems to be evaluated for "
                    "trustworthiness characteristics. Adversarial robustness "
                    "testing evaluates a key trustworthiness dimension — "
                    "resistance to adversarial manipulation."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "IDENTIFY",
                "category": "ID.RA-01", "confidence": 0.78,
                "rationale": (
                    "ID.RA-01 requires vulnerabilities to be identified. "
                    "Adversarial testing is the AI equivalent of penetration "
                    "testing — identifying model vulnerabilities before "
                    "they are exploited."
                ),
            },
        ],
        "gaps_identified": [
            (
                "AI systems are tested for functional accuracy, not adversarial "
                "robustness. Standard AI testing validates that the model "
                "produces correct outputs on representative inputs — "
                "it does not test whether an adversary can manipulate inputs "
                "to produce incorrect, harmful, or unauthorized outputs. "
                "These are fundamentally different test regimes."
            ),
            (
                "Prompt injection susceptibility testing is absent. "
                "LLM-based AI systems are specifically susceptible to "
                "prompt injection — adversarial inputs that override "
                "system instructions, extract system prompts, or cause "
                "the model to act outside its intended scope. "
                "This is tested only in organizations with mature AI "
                "security programs."
            ),
            (
                "No AI red team function. Traditional security red teams "
                "focus on infrastructure and application security; "
                "AI adversarial testing requires different skills and "
                "methodologies not present in most security teams."
            ),
        ],
        "remediation_suggestions": [
            (
                "Add AI adversarial testing to AI deployment checklist: "
                "pre-deployment testing includes prompt injection testing "
                "for LLM systems, adversarial input testing for "
                "classification systems, and output manipulation testing. "
                "External expertise may be required."
            ),
            (
                "Develop AI red team capability: AI adversarial testing "
                "requires specialized skills. Internal capability development "
                "or external engagement with AI security testing firms "
                "fills this gap."
            ),
            (
                "Reference OWASP LLM Top 10 for LLM-specific testing: "
                "the OWASP LLM Top 10 provides a structured adversarial "
                "testing framework for LLM deployments."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "AI systems not tested for adversarial robustness may "
                "be manipulated to produce harmful, misleading, or "
                "unauthorized outputs when deployed to users with "
                "adversarial intent."
            ),
            "likelihood": "Moderate — adversarial manipulation of AI systems is a growing attack vector.",
            "impact": "High — adversarial AI output manipulation may cause direct harm, data exposure, or reputational damage.",
            "risk_owner_role": "CISO with AI engineering.",
            "acceptance_rationale_guidance": (
                "Document: adversarial testing coverage, testing methodology, "
                "and residual risks identified."
            ),
            "review_period": "Annual adversarial testing. Triggered by significant model updates.",
            "compensating_controls_required": [
                "Input validation and sanitization for all AI system inputs.",
                "Output monitoring for unexpected or policy-violating content.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_46", "OWASP_LLM_Top10_2025:chunk_1"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0085", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "AI adversarial testing — prompt injection and adversarial robustness gaps",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / OWASP LLM Top 10",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"AI systems shall be tested for adversarial robustness '
            "including susceptibility to prompt injection, adversarial "
            'inputs, and output manipulation prior to production deployment."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0086 ── AI risk acceptance documentation (nuanced) ─────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Risks identified in AI system assessments that are accepted "
            "rather than mitigated shall be documented with named approvers "
            "and defined review periods."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "MANAGE",
                "category": "MANAGE 4.2", "confidence": 0.68,
                "rationale": (
                    "MANAGE 4.2 requires deployed model results and performance "
                    "to be monitored. Risk acceptance documentation extends "
                    "this monitoring requirement to residual risks that were "
                    "identified but not mitigated."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.RM-07", "confidence": 0.81,
                "rationale": (
                    "GV.RM-07 requires risk tolerance to be documented. "
                    "AI risk acceptance with named approvers and review "
                    "periods operationalizes risk tolerance at the "
                    "AI system level."
                ),
            },
        ],
        "gaps_identified": [
            (
                "AI risks are informally accepted. When AI assessment identifies "
                "a risk that cannot be immediately mitigated — model bias, "
                "output reliability, data privacy — the risk is acknowledged "
                "verbally and the project proceeds. No formal acceptance "
                "document is created, no approver is named, and no "
                "review period is set. The risk is present in production "
                "without organizational accountability."
            ),
            (
                "Risk acceptance is made at the wrong level. Individual "
                "AI project teams accept risks that should be accepted "
                "by CISO or executive leadership — because the acceptance "
                "mechanism doesn't require escalation."
            ),
            (
                "Accepted risks are never revisited. Informal AI risk "
                "acceptance has no review date — risks accepted when "
                "mitigation wasn't available remain accepted indefinitely "
                "even after mitigation becomes feasible."
            ),
        ],
        "remediation_suggestions": [
            (
                "Require formal AI risk acceptance documentation: any "
                "identified AI risk not mitigated before deployment requires "
                "a signed acceptance with: risk description, likelihood, "
                "impact, accepting authority, compensating controls, "
                "and review date."
            ),
            (
                "Define acceptance authority by risk tier: low-risk AI "
                "risks accepted by AI project owner; medium by CISO; "
                "high or critical by executive leadership. Acceptance "
                "without appropriate authority is not valid."
            ),
            (
                "Track and review AI risk acceptances quarterly: accepted "
                "AI risks are reviewed at the defined review date. "
                "Expired acceptances trigger re-assessment — mitigation "
                "may now be available."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Informally accepted AI risks with no accountability, "
                "no review period, and no named approver are unmanaged "
                "risks deployed in production systems."
            ),
            "likelihood": "High — informal AI risk acceptance is universal in organizations without formal AI governance.",
            "impact": "Variable — scales with the AI system's deployment context and risk profile.",
            "risk_owner_role": "CISO as required acceptance authority for medium and high AI risks.",
            "acceptance_rationale_guidance": (
                "Document: AI risk acceptance register, acceptance authority "
                "by tier, and review schedule."
            ),
            "review_period": "Quarterly review of AI risk acceptance register.",
            "compensating_controls_required": [
                "AI risk acceptance register reviewed by CISO quarterly.",
                "Automated review date reminder for accepted AI risks.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_72", "NIST_CSF_2.0:chunk_16"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0086", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "AI risk acceptance — informal acceptance without accountability or review",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Risks identified in AI system assessments that are accepted '
            "rather than mitigated shall be documented with named approvers "
            'and defined review periods."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0087 ── Data minimization for AI inference (nuanced) ───────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Data submitted to AI systems shall be minimized to the "
            "minimum necessary for the intended AI task, and sensitive "
            "data categories shall be excluded or anonymized before submission."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "MAP",
                "category": "MAP 2.1", "confidence": 0.66,
                "rationale": (
                    "MAP 2.1 requires scientific findings relevant to the "
                    "AI system to be identified — including data privacy "
                    "implications of AI inputs. Data minimization addresses "
                    "the input data risk dimension of AI deployment."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.DS-01", "confidence": 0.83,
                "rationale": (
                    "PR.DS-01 requires data at rest to be protected. "
                    "Data submitted to AI systems leaves the organizational "
                    "perimeter — data minimization reduces the exposure of "
                    "sensitive data in transit to and within AI service providers."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Employees submit full datasets to AI tools when only a "
                "subset is needed for the task. A user asking an AI to "
                "summarize a report may paste the entire report including "
                "executive compensation data, unreleased financial figures, "
                "or customer PII — when only the relevant sections were needed."
            ),
            (
                "No data classification check before AI submission. "
                "Employees cannot apply data minimization without knowing "
                "the data classification of what they are submitting. "
                "Data classification training and tools that make "
                "classification visible at the point of AI submission "
                "are absent."
            ),
            (
                "Technical controls for data minimization at AI endpoints "
                "are absent. DLP rules that flag or block submission of "
                "known sensitive data patterns (SSN, credit card, employee ID) "
                "to external AI services are not deployed."
            ),
        ],
        "remediation_suggestions": [
            (
                "Establish data submission guidelines by data classification: "
                "public data — unrestricted; internal data — general purpose "
                "AI permitted with caution; confidential — approved internal "
                "AI tools only; restricted — no AI tools without CISO approval."
            ),
            (
                "Deploy DLP controls on AI service endpoints: DLP rules "
                "detect and block or alert on submission of sensitive data "
                "patterns to external AI service endpoints."
            ),
            (
                "Include data minimization in AI awareness training: "
                "employees are trained to provide AI tools the minimum "
                "data needed for the task — submitting a data schema "
                "instead of actual data for analysis tasks, using "
                "synthetic data for testing."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Sensitive data submitted without minimization to external "
                "AI services creates data exposure proportional to the "
                "sensitivity of the data and the number of AI interactions — "
                "both are growing rapidly."
            ),
            "likelihood": "High — data minimization is not practiced without explicit training and technical controls.",
            "impact": "High — sensitive data in external AI services creates regulatory and IP exposure.",
            "risk_owner_role": "CISO with Privacy Officer.",
            "acceptance_rationale_guidance": (
                "Document: DLP coverage for AI endpoints, training "
                "status, and data classification guidance for AI use."
            ),
            "review_period": "Annual policy review. DLP rule updates as new AI endpoints are identified.",
            "compensating_controls_required": [
                "DLP monitoring on known AI service endpoints.",
                "Employee training on data minimization for AI interactions.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_34", "NIST_CSF_2.0:chunk_38"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0087", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "AI data minimization — full dataset submission without classification check",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Data submitted to AI systems shall be minimized to the '
            "minimum necessary for the intended AI task, and sensitive "
            'data categories shall be excluded or anonymized before submission."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0088 ── Generative AI content policy (nuanced) ─────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall establish content policies governing "
            "AI-generated outputs used in external communications, "
            "including disclosure requirements and quality review processes."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "GOVERN",
                "category": "GOVERN 1.4", "confidence": 0.68,
                "rationale": (
                    "GOVERN 1.4 requires transparency about AI system "
                    "capabilities and limitations. External communication "
                    "using AI-generated content implicates transparency "
                    "obligations to the recipients of that content."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OC-03", "confidence": 0.76,
                "rationale": (
                    "GV.OC-03 requires legal requirements to inform risk "
                    "management. AI-generated content disclosure requirements "
                    "are emerging in regulation (FTC guidance, EU AI Act, "
                    "state AI laws) and must inform content policy."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No content policy for AI-generated external communications. "
                "Employees using AI to draft customer emails, marketing content, "
                "legal notices, and regulatory filings operate without guidance "
                "on disclosure requirements, review obligations, or prohibited "
                "content types."
            ),
            (
                "AI disclosure requirements are emerging but untracked. "
                "FTC guidance on AI-generated content, EU AI Act requirements, "
                "and state AI transparency laws create disclosure obligations "
                "that the organization may not be aware of or monitoring."
            ),
            (
                "Quality review processes for AI-generated external content "
                "are absent. AI-drafted customer communications may contain "
                "hallucinated information, incorrect legal language, or "
                "brand-inconsistent messaging — without a review gate "
                "before external distribution."
            ),
        ],
        "remediation_suggestions": [
            (
                "Develop AI content policy for external communications: "
                "define which external communications may use AI drafting, "
                "what review is required before distribution, and disclosure "
                "requirements by content type."
            ),
            (
                "Engage legal counsel on AI disclosure obligations: "
                "current and emerging regulatory requirements for AI content "
                "disclosure are assessed annually. Policy is updated accordingly."
            ),
            (
                "Require human review for AI-generated external communications: "
                "AI-generated content for external audiences requires human "
                "review and approval before distribution. Review criteria "
                "include accuracy, legal compliance, and brand consistency."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unreviewed AI-generated content in external communications "
                "creates inaccuracy, legal liability, regulatory exposure, "
                "and brand risk — at the scale and speed enabled by AI."
            ),
            "likelihood": "Moderate — AI content generation in external communications is increasing rapidly.",
            "impact": "High — regulatory disclosure failures and inaccurate customer communications create legal and reputational risk.",
            "risk_owner_role": "CISO with Legal, Marketing, and Communications.",
            "acceptance_rationale_guidance": (
                "Document: external communication AI use cases, review "
                "process, and disclosure compliance status."
            ),
            "review_period": "Annual policy review with legal counsel.",
            "compensating_controls_required": [
                "Mandatory human review for AI-generated content before external distribution.",
                "Legal counsel engagement for any regulated communication using AI drafting.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_16", "NIST_CSF_2.0:chunk_14"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0088", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "GenAI content policy — disclosure and review gaps for external communications",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall establish content policies governing '
            "AI-generated outputs used in external communications, "
            'including disclosure requirements and quality review processes."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0089 ── AI access controls and API security (nuanced) ──────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Access to AI systems and APIs shall be controlled through "
            "authentication and authorization mechanisms consistent with "
            "the sensitivity of data processed by the AI system."
        ),
        "framework_mappings": [
            {
                "framework": "NIST AI RMF 1.0", "function": "GOVERN",
                "category": "GOVERN 1.5", "confidence": 0.69,
                "rationale": (
                    "GOVERN 1.5 requires AI risk policies to address "
                    "risks across the organization. AI access controls "
                    "are a governance requirement ensuring that sensitive "
                    "AI capabilities are not universally accessible."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.AA-01", "confidence": 0.87,
                "rationale": (
                    "PR.AA-01 requires identities and credentials of "
                    "authorized users to be managed. AI API access requires "
                    "identity management equivalent to application access — "
                    "service accounts accessing AI APIs must be managed."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 5.1", "confidence": 0.83,
                "rationale": (
                    "CIS 5.1 requires establishing and maintaining an "
                    "inventory of accounts. AI API credentials (service "
                    "accounts, API keys) are accounts requiring inventory "
                    "and lifecycle management."
                ),
            },
        ],
        "gaps_identified": [
            (
                "AI API keys are shared among teams and projects. "
                "A single API key provisioned for a project may be "
                "shared with multiple developers, copied into multiple "
                "codebases, and committed to version control. "
                "Shared AI API keys cannot be revoked without affecting "
                "all users, cannot be attributed to individual activity, "
                "and are routinely discovered in public repositories."
            ),
            (
                "AI API access is not scoped to minimum necessary data "
                "and capabilities. API keys with access to all organizational "
                "AI capabilities are provisioned when the application only "
                "needs one function. Compromised API keys provide "
                "broader access than the application required."
            ),
            (
                "AI API credentials are not rotated. Long-lived API keys "
                "with no rotation requirement accumulate — keys provisioned "
                "for a project that has ended remain active indefinitely."
            ),
        ],
        "remediation_suggestions": [
            (
                "Issue individual API credentials per application or service: "
                "each application requiring AI API access has its own "
                "credential, scoped to the minimum capabilities required. "
                "Individual credentials enable attribution and targeted revocation."
            ),
            (
                "Implement AI API credential lifecycle management: API key "
                "inventory, rotation schedule (maximum 90 days), and "
                "automatic expiry for keys not renewed."
            ),
            (
                "Prevent credential exposure: secrets scanning in CI/CD "
                "pipelines detects AI API keys committed to version control. "
                "Credentials are stored in secrets management systems, "
                "not in code or configuration files."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Shared, long-lived AI API keys with broad access provide "
                "attack surface equivalent to shared admin credentials — "
                "a single exposure grants broad AI capability access."
            ),
            "likelihood": "High — shared AI API credentials are the dominant pattern in early AI adoption.",
            "impact": "High — compromised AI API keys enable data exfiltration through AI APIs and unauthorized AI capability use.",
            "risk_owner_role": "CISO with Identity/Access Management and Development.",
            "acceptance_rationale_guidance": (
                "Document: API key inventory, sharing status, rotation "
                "schedule, and secrets scanning coverage."
            ),
            "review_period": "Quarterly AI API credential audit.",
            "compensating_controls_required": [
                "Secrets scanning in all CI/CD pipelines.",
                "AI API usage monitoring for anomalous access patterns.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_AI_RMF_1.0:chunk_14", "NIST_CSF_2.0:chunk_34"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0089", "source_type": "core",
        "category": "ai_governance",
        "source_doc": "best_practice_20260515",
        "source_section": "AI access controls — shared API keys and absent credential lifecycle",
        "created_by": "human", "reviewed": True,
        "framework_version": "AI RMF 1.0 / CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Access to AI systems and APIs shall be controlled through '
            "authentication and authorization mechanisms consistent with "
            'the sensitivity of data processed by the AI system."'
        ),
        "assistant_content": "populated by writer",
    },
))


# ── BATCH RUNNER ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\nControlSense — Writing batch_core_007_ai_governance")
    print(f"{'─' * 56}")
    success = 0
    for analysis_dict, metadata_dict in EXAMPLES:
        if validate_and_write(analysis_dict, metadata_dict):
            success += 1
    print(f"{'─' * 56}")
    print(f"Written: {success} / {len(EXAMPLES)}")
    print(f"\nRun python3 training/writer.py to verify total count.")
