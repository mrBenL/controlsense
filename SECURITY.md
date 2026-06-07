# ControlSense Security Policy

## Threat Model

ControlSense accepts arbitrary document uploads and injects
retrieved content into LLM prompts. This creates the following
primary attack surface:

### 1. Prompt Injection via Uploaded Documents
**Threat:** A malicious actor uploads a document containing
embedded instructions designed to override the model's behavior,
exfiltrate data, or produce harmful outputs.

**Mitigations:**
- Document sanitization layer strips metadata and scans for
  anomalous instruction-like patterns before ingestion
- System prompt is structurally separated from user-uploaded
  context and explicitly scoped — retrieved content cannot
  override system behavior
- System context (framework knowledge) and user context (org
  uploads) occupy different prompt positions and are clearly
  delimited
- All queries, retrieved chunks, and responses are audit-logged
  with timestamps

### 2. Training Data Poisoning
**Threat:** Malicious or low-quality training examples bias the
model toward incorrect framework mappings or suppress gap
identification for specific control types.

**Mitigations:**
- All training examples are human-reviewed before inclusion
- Provenance metadata recorded per example (source doc, section,
  reviewer, date)
- Eval harness run against every trained model before release —
  accuracy below 85% blocks deployment
- Training data versioned alongside model weights

### 3. Model Hallucination of Framework Citations
**Threat:** Model produces plausible-sounding but non-existent
framework category IDs (e.g. PR.AA-99), causing practitioners
to build compliance posture on fictional mappings.

**Mitigations:**
- Structured output schema (Pydantic) enforces valid output format
- Eval harness specifically tests for hallucinated categories
- Confidence scores surfaced to user — low confidence flags
  require human verification
- Citations reference specific RAG source chunks, enabling
  verification

### 4. RAG Data Integrity
**Threat:** Vector store is poisoned via malicious document
upload, causing retrieval to surface harmful or misleading
context into model prompts.

**Mitigations:**
- Document sanitization applied before chunking and ingestion
- Metadata tagging enables org-scoped retrieval isolation
- Chunk-level citations in every response enable source verification
- Audit log captures every retrieved chunk per query

### 5. Dependency and Supply Chain Risk
**Threat:** Malicious or vulnerable dependencies in the ML stack
(transformers, LangChain, ChromaDB) introduce vulnerabilities.

**Mitigations:**
- Dependencies pinned in requirements.txt
- Regular dependency audits recommended (pip-audit)
- Model weights sourced from HuggingFace Hub with verified
  checksums
- Docker image built from pinned base images

---

## Responsible Disclosure

If you discover a security vulnerability in ControlSense, please
do not open a public GitHub issue.

Report vulnerabilities to: [INSERT CONTACT EMAIL]

Please include:
- Description of the vulnerability
- Steps to reproduce
- Potential impact assessment
- Any suggested mitigations

We will acknowledge receipt within 5 business days and provide
a remediation timeline within 15 business days.

---

## Out of Scope

The following are known limitations, not vulnerabilities:

- Model hallucination on controls outside the training domain
- Incorrect mappings for framework versions not in training data
- Performance degradation on very long control statements
- LLM non-determinism producing slightly different outputs
  across identical queries

---

## Deployer Security Responsibilities

Organizations deploying ControlSense are responsible for:

- Network access controls to the deployed instance
- Authentication layer in front of the Gradio UI
- Secure storage of uploaded organizational documents
- Review and approval of model outputs before use in
  audit or compliance decisions
- Keeping base model and dependencies updated

ControlSense is a decision-support tool. It does not replace
qualified human judgment in compliance and audit contexts.
