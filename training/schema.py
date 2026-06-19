from __future__ import annotations
from typing import List, Optional, Literal
from pydantic import BaseModel, Field, model_validator
from datetime import datetime


# ─────────────────────────────────────────────
# FRAMEWORK MAPPING
# ─────────────────────────────────────────────

class FrameworkMapping(BaseModel):
    """
    A single control mapped to one framework category.
    Confidence floor: 0.40 — anything below is not surfaced in v1.
    Infrastructure for sub-0.40 surfacing built via show_speculative_mappings
    in pipeline config (Phase 4).
    """
    framework: str = Field(
        description="Framework name: 'NIST CSF 2.0', 'NIST AI RMF', "
                    "'OWASP LLM Top 10', 'CIS 18'"
    )
    function: str = Field(
        description="Top-level function or pillar, e.g. 'PROTECT', 'GOVERN', 'LLM06', 'IG1'"
    )
    category: str = Field(
        description="Specific subcategory ID, e.g. 'PR.AA-05', 'GV.RM-06', 'CIS 5.1'"
    )
    confidence: float = Field(
        ge=0.40, le=1.0,
        description=(
            "Model confidence in this mapping. "
            "0.90-1.00: Confirmed. "
            "0.75-0.89: Strong. "
            "0.60-0.74: Probable — verify against source. "
            "0.40-0.59: Speculative — manual validation required."
        )
    )
    rationale: str = Field(
        description="One to two sentences explaining why this mapping applies."
    )


# ─────────────────────────────────────────────
# RISK ACCEPTANCE
# ─────────────────────────────────────────────

class RiskAcceptanceCriteria(BaseModel):
    """
    Universal 7-element risk acceptance template.
    Anchored to NIST 800-30 by default; configurable per org at deployment.
    Populated whenever gaps_identified is non-empty.
    """
    risk_description: str = Field(
        description="Specific risk introduced by the identified gap."
    )
    likelihood: str = Field(
        description="Likelihood of exploitation or failure with rationale. "
                    "e.g. 'Moderate — exploitation requires privileged position.'"
    )
    impact: str = Field(
        description="Consequence if risk materializes with rationale. "
                    "e.g. 'High — unauthorized access to sensitive data.'"
    )
    risk_owner_role: str = Field(
        description="Role with authority to formally accept this risk. "
                    "e.g. 'CISO or designated risk owner with documented authority.'"
    )
    acceptance_rationale_guidance: str = Field(
        description="Guidance on what constitutes a defensible acceptance rationale."
    )
    review_period: str = Field(
        description="When acceptance expires and must be re-evaluated. "
                    "e.g. 'Annual review required; reassess if environment changes.'"
    )
    compensating_controls_required: List[str] = Field(
        description="Controls that must be in place to mitigate risk during acceptance period."
    )
    anchoring_standard: Literal["NIST 800-30", "ISO 31000", "FAIR", "Custom"] = Field(
        default="NIST 800-30",
        description="Standard this acceptance criteria is anchored to. "
                    "Set at org level; analyst override logged in OverrideRecord."
    )
    standard_reference: str = Field(
        default="https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-30r1.pdf",
        description="Citation URL for the anchoring standard."
    )


# ─────────────────────────────────────────────
# CROSS-DOMAIN INFERENCE
# ─────────────────────────────────────────────

class CrossDomainGap(BaseModel):
    """
    An inferred gap spanning beyond the primary control domain.
    Hard confidence ceiling: 0.79 — cross-domain inferences require analyst validation
    by definition. Hard floor: 0.55 — below this is too speculative to surface.
    Label must match confidence band. Validated at model level.
    """
    domain: str = Field(
        description="The secondary domain this gap belongs to. "
                    "e.g. 'Secure Development', 'Supply Chain', 'Third-Party Risk'"
    )
    description: str = Field(
        description="Clear description of the inferred cross-domain gap."
    )
    frameworks: List[str] = Field(
        description="Framework categories this inference maps to."
    )
    confidence: float = Field(
        ge=0.55, le=0.79,
        description=(
            "Inference confidence. Hard ceiling 0.79, hard floor 0.55. "
            "0.70-0.79: High confidence inference. "
            "0.60-0.69: Moderate confidence inference. "
            "0.55-0.59: Low confidence inference."
        )
    )
    rationale: str = Field(
        description="Must cite specific evidence from the control text that "
                    "supports this cross-domain inference. No evidence, no inference."
    )
    label: Literal[
        "high_confidence_inference",
        "moderate_confidence_inference",
        "low_confidence_inference"
    ] = Field(
        description="Must match the confidence band."
    )

    @model_validator(mode='after')
    def label_must_match_confidence_band(self) -> 'CrossDomainGap':
        if self.confidence >= 0.70 and self.label != 'high_confidence_inference':
            raise ValueError(
                f'Confidence {self.confidence} (0.70-0.79) requires '
                f'label high_confidence_inference, got {self.label}'
            )
        elif 0.60 <= self.confidence < 0.70 and self.label != 'moderate_confidence_inference':
            raise ValueError(
                f'Confidence {self.confidence} (0.60-0.69) requires '
                f'label moderate_confidence_inference, got {self.label}'
            )
        elif self.confidence < 0.60 and self.label != 'low_confidence_inference':
            raise ValueError(
                f'Confidence {self.confidence} (0.55-0.59) requires '
                f'label low_confidence_inference, got {self.label}'
            )
        return self


# ─────────────────────────────────────────────
# SUPPLEMENTAL REFERENCE
# ─────────────────────────────────────────────

class SupplementalReference(BaseModel):
    """
    800-53 and other supplemental framework references.
    Presented as 'here is another way to look at this' — never the primary mapping.
    Gives 800-53-fluent practitioners additional context without overwhelming
    organizations that find 800-53 too daunting.
    """
    framework: str = Field(
        description="e.g. 'NIST 800-53 Rev 5'"
    )
    control_id: str = Field(
        description="e.g. 'AC-2'"
    )
    control_name: str = Field(
        description="e.g. 'Account Management'"
    )
    context_note: str = Field(
        description="Brief note explaining the relevance. "
                    "Always framed as additional context, not a compliance requirement."
    )
    reference_url: str = Field(
        description="Direct link to the control definition."
    )


# ─────────────────────────────────────────────
# OVERRIDE RECORD
# ─────────────────────────────────────────────

class OverrideRecord(BaseModel):
    """
    Logged whenever an analyst overrides an org-level configuration setting.
    Appears in the final report for audit integrity.
    An override is not a problem — an undocumented override is.
    """
    override_type: str = Field(
        description="What was overridden. e.g. 'anchoring_standard'"
    )
    original_value: str = Field(
        description="The org-level default that was overridden."
    )
    override_value: str = Field(
        description="The value the analyst substituted."
    )
    override_rationale: str = Field(
        description="Why the analyst made this override."
    )
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    report_notation: str = Field(
        default=(
            "ANALYST OVERRIDE: This analysis deviates from organizational "
            "default settings. Override details are logged above for audit purposes."
        ),
        description="Standard notation that appears in the final report."
    )


# ─────────────────────────────────────────────
# CONTROL ANALYSIS — PRIMARY OUTPUT MODEL
# ─────────────────────────────────────────────

class ControlAnalysis(BaseModel):
    """
    Full structured output for a single control analysis.
    Every response from ControlSense must validate against this schema.
    """
    control_text: str = Field(
        description="The original control statement submitted for analysis."
    )
    framework_mappings: List[FrameworkMapping] = Field(
        description="Primary framework mappings: NIST CSF 2.0, NIST AI RMF, "
                    "OWASP LLM Top 10, CIS 18. Minimum confidence 0.40."
    )
    gaps_identified: List[str] = Field(
        description="Specific gaps or weaknesses in the control as written. "
                    "Partial implementation is always flagged — never accepted as full compliance."
    )
    remediation_suggestions: List[str] = Field(
        description="Concrete suggestions to close identified gaps."
    )
    risk_acceptance_criteria: Optional[RiskAcceptanceCriteria] = Field(
        default=None,
        description="Populated whenever gaps_identified is non-empty. "
                    "Always present when gaps exist."
    )
    cross_domain_inferences: Optional[List[CrossDomainGap]] = Field(
        default=None,
        description="Inferred gaps spanning beyond the primary control domain. "
                    "Requires analyst validation. Confidence ceiling 0.79."
    )
    supplemental_references: Optional[List[SupplementalReference]] = Field(
        default=None,
        description="800-53 and other supplemental references. "
                    "Additional context only — not primary compliance mappings."
    )
    adversarial_gaps: Optional[List[str]] = Field(
        default=None,
        description="Red Team Mode only: gaps an attacker would exploit. "
                    "None in standard mode."
    )
    citations: List[str] = Field(
        description="Source chunk references from RAG retrieval, "
                    "e.g. 'NIST_CSF_2.0:chunk_42'."
    )
    analysis_mode: Literal["standard", "red_team"] = Field(
        default="standard",
        description="Whether this analysis was run in standard or adversarial mode."
    )
    override_record: Optional[OverrideRecord] = Field(
        default=None,
        description="Populated when analyst overrides org-level configuration. "
                    "Appears in final report for audit integrity."
    )
    analyzed_at: datetime = Field(default_factory=datetime.utcnow)

    @model_validator(mode='after')
    def risk_acceptance_required_when_gaps_exist(self) -> 'ControlAnalysis':
        if self.gaps_identified and not self.risk_acceptance_criteria:
            raise ValueError(
                'risk_acceptance_criteria must be populated when gaps_identified '
                'is non-empty. Every gap requires a risk acceptance framework.'
            )
        return self


# ─────────────────────────────────────────────
# TRAINING DATA PROVENANCE
# ─────────────────────────────────────────────

class TrainingExample(BaseModel):
    """
    Provenance wrapper for a single training data example.
    Every example in the dataset must have this metadata.
    source_type: 'core' = best practice baseline shipped with ControlSense.
                 'org'  = organization-specific custom example.
    """
    example_id: str = Field(description="Unique ID, e.g. 'cs-0001'")
    source_type: Literal["core", "org"] = Field(
        description=(
            "'core' — best practice baseline, ships with ControlSense. "
            "'org'  — organization-specific custom example."
        )
    )
    category: str = Field(
        description=(
            "Control domain category. e.g. 'access_management', "
            "'data_protection', 'ai_governance'."
        )
    )
    source_doc: str = Field(description="Source document or reference.")
    source_section: str = Field(description="Section or subcategory from source.")
    created_by: Literal["human", "synthetic"] = Field(
        description="Whether example was hand-written or synthetically generated."
    )
    reviewed: bool = Field(
        description="Whether a human has reviewed and approved this example."
    )
    framework_version: str = Field(description="e.g. 'CSF 2.0', 'AI RMF 1.0'")
    created_date: str = Field(description="ISO date string, e.g. '2026-05-15'")
    user_content: str = Field(description="The user-side prompt in this example.")
    assistant_content: str = Field(description="The expected structured JSON response.")

# ─────────────────────────────────────────────
# EVAL FRAMEWORK
# ─────────────────────────────────────────────

class ExpectedMapping(BaseModel):
    """A known-correct mapping used in eval scoring."""
    framework: str
    category: str
    required: bool = Field(
        description="If True, model must produce this mapping to pass. "
                    "If False, it's a bonus."
    )
    alternates: List[str] = Field(
        default_factory=list,
        description="Equivalent categories accepted as a hit for this "
                    "mapping, per expert adjudication."
    )


class EvalExample(BaseModel):
    """
    A hand-curated eval example with known-correct answers.
    These are NEVER used in training — eval set only.
    """
    eval_id: str
    control_text: str
    difficulty: Literal["straightforward", "nuanced", "tricky"] = Field(
        default="straightforward",
        description="Difficulty tier."
    )
    expected_mappings: List[ExpectedMapping]
    expected_gaps_keywords: List[str] = Field(
        description="Keywords that should appear in gap analysis. Loose match."
    )
    expected_adversarial_gaps_keywords: Optional[List[str]] = Field(
        default=None,
        description="Red Team Mode: keywords expected in adversarial gap analysis."
    )
    frameworks_scope: List[str] = Field(
        default=["NIST CSF 2.0", "NIST AI RMF", "OWASP LLM Top 10", "CIS 18"],
        description="Frameworks active for this example. "
                    "Add 'NIST 800-53' here when that module is ready."
    )
    notes: str = Field(
        description="Reviewer notes — why included, edge cases, "
                    "what a junior analyst would miss."
    )
