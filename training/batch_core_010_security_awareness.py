"""
ControlSense — Core Training Batch 010
Category: Security Awareness
Examples: cs-0122 through cs-0133
Run: python3 training/batch_core_010_security_awareness.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from training.writer import validate_and_write

EXAMPLES = []

# ── cs-0122 ── Annual training without meaningful content (nuanced) ────────────
EXAMPLES.append((
    {
        "control_text": (
            "All employees shall complete annual cybersecurity awareness "
            "training."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.AT-01", "confidence": 0.89,
                "rationale": (
                    "PR.AT-01 requires personnel to be informed and trained "
                    "so they possess the knowledge to perform tasks with "
                    "cybersecurity risks in mind. Annual awareness training "
                    "is the primary mechanism for meeting this requirement."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 14.1", "confidence": 0.91,
                "rationale": (
                    "CIS 14.1 directly requires establishing and maintaining "
                    "a security awareness program — exact alignment with "
                    "this control's annual training requirement."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Annual completion is measured; comprehension is not. "
                "The most common security awareness gap: training is tracked "
                "to completion — who clicked through, who finished by the "
                "deadline — but never tested for comprehension. "
                "An employee who clicked through 30 slides without reading "
                "receives the same completion credit as one who engaged "
                "with the content. Completion metrics satisfy the audit; "
                "they don't indicate a workforce that can recognize "
                "and respond to security threats."
            ),
            (
                "Training content is outdated. Annual training programs "
                "deployed on a set-and-forget cycle describe phishing "
                "techniques, password guidance, and threat scenarios that "
                "are years old. Employees trained on 2021-era threats "
                "are not prepared for AI-generated phishing, QR code "
                "attacks, or MFA bypass techniques current in 2025."
            ),
            (
                "Lack of documented training process. The training exists; "
                "the process governing content review, update frequency, "
                "stakeholder approval, and exception management does not. "
                "Training that exists without a governing process is not "
                "a program — it is a recurring task."
            ),
        ],
        "remediation_suggestions": [
            (
                "Add knowledge assessments to training: training modules "
                "include post-module knowledge checks with defined passing "
                "scores. Employees who don't pass are required to retake "
                "the relevant module. Comprehension, not just completion, "
                "is tracked."
            ),
            (
                "Define content review and update cadence: training content "
                "is reviewed annually at minimum, and updated when significant "
                "new threat patterns emerge. Review includes the security "
                "team, HR, and a sample of recent training completers."
            ),
            (
                "Document the training process: a documented training "
                "program includes scope, content review process, update "
                "triggers, completion requirements, exception handling, "
                "and non-completion consequences."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Completion-only training with outdated content and no "
                "comprehension measurement produces a compliance artifact "
                "rather than a security-aware workforce."
            ),
            "likelihood": "High — completion-only tracking with stale content is the dominant awareness program pattern.",
            "impact": "High — untrained employees remain the primary vector for phishing, social engineering, and data handling failures.",
            "risk_owner_role": "CISO with HR as co-owner.",
            "acceptance_rationale_guidance": (
                "Document: comprehension measurement approach, content "
                "review cadence, and process documentation status."
            ),
            "review_period": "Annual training program review. Content reviewed and updated annually.",
            "compensating_controls_required": [
                "Phishing simulation to test training effectiveness in practice.",
                "Technical controls (MFA, DLP) as backstop to awareness gaps.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_36", "CIS_18:chunk_104"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0122", "source_type": "core",
        "category": "security_awareness",
        "source_doc": "SME_interview_20260515",
        "source_section": "Annual training — completion tracked, comprehension and content currency absent",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"All employees shall complete annual cybersecurity awareness training."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0123 ── Phishing simulation without purpose or benchmarks (nuanced) ─────
EXAMPLES.append((
    {
        "control_text": (
            "The organization shall conduct periodic phishing simulation "
            "exercises to test employee susceptibility to social "
            "engineering attacks."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.AT-01", "confidence": 0.84,
                "rationale": (
                    "PR.AT-01 requires personnel training for cybersecurity "
                    "risk awareness. Phishing simulations are an active "
                    "testing component of awareness training — not just "
                    "passive content delivery."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 14.2", "confidence": 0.88,
                "rationale": (
                    "CIS 14.2 requires training workforce members to recognize "
                    "social engineering attacks. Phishing simulations test "
                    "that recognition capability in realistic conditions."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Phishing simulations are conducted without defined objectives "
                "or benchmarks. The most common program gap: simulations are "
                "run quarterly because 'we're supposed to do them' without "
                "defining what a successful simulation looks like, what "
                "click rate is acceptable, what the target improvement "
                "trajectory is, or what action follows the results. "
                "Simulations produce data that no one acts on — "
                "they are performed, not used."
            ),
            (
                "Simulation results are not analyzed or communicated. "
                "Click rates are collected; trending analysis, departmental "
                "breakdowns, and comparison against benchmarks are absent. "
                "Results are available but not reviewed in a way that "
                "produces actionable insights."
            ),
            (
                "Repeat clickers don't receive targeted intervention. "
                "Employees who click phishing simulations repeatedly "
                "receive the same general awareness training as everyone "
                "else. The simulation identified high-risk employees; "
                "the program doesn't act on that identification."
            ),
            (
                "Simulation scenarios don't evolve with threat landscape. "
                "Phishing simulation scenarios replicate the same email "
                "templates year after year — missing AI-generated spear "
                "phishing, executive impersonation, and supply chain "
                "compromise scenarios current in the threat landscape."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define simulation objectives before each campaign: "
                "what is this simulation testing? What click rate constitutes "
                "a program success or failure? What is the improvement "
                "target over the prior campaign? Results are evaluated "
                "against objectives, not just reported as data."
            ),
            (
                "Implement targeted intervention for repeat clickers: "
                "employees who click in two or more simulations within "
                "12 months receive targeted training beyond the standard "
                "annual program. Intervention is proportional to risk."
            ),
            (
                "Evolve simulation scenarios with current threat techniques: "
                "quarterly scenario refresh incorporates current phishing "
                "techniques. AI-generated content, QR codes, voice phishing "
                "references, and current impersonation targets are included."
            ),
            (
                "Report simulation results with context: click rate by "
                "department, trend over time, comparison to industry "
                "benchmarks, and specific scenarios with highest click rates. "
                "Reported to CISO and HR monthly; to leadership quarterly."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Phishing simulations without defined objectives, benchmarks, "
                "or follow-on action produce compliance data rather than "
                "security outcomes — the organization knows its click rate "
                "but hasn't reduced it."
            ),
            "likelihood": "High — purposeless simulation programs without intervention are extremely common.",
            "impact": "High — high-risk employees unidentified and untargeted remain primary phishing entry points.",
            "risk_owner_role": "CISO with HR for intervention program.",
            "acceptance_rationale_guidance": (
                "Document: simulation objectives, benchmarks, intervention "
                "process, and scenario refresh cadence."
            ),
            "review_period": "Quarterly simulation review with objective-based evaluation.",
            "compensating_controls_required": [
                "Email filtering and anti-phishing technical controls as backstop.",
                "Mandatory targeted training for employees who click in multiple simulations.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_36", "CIS_18:chunk_105"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0123", "source_type": "core",
        "category": "security_awareness",
        "source_doc": "SME_interview_20260515",
        "source_section": "Phishing simulations — undefined objectives, unacted results, repeat clickers",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The organization shall conduct periodic phishing simulation '
            "exercises to test employee susceptibility to social "
            'engineering attacks."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0124 ── Role-based training gaps (nuanced) ─────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Employees in roles with elevated cybersecurity responsibilities "
            "or risk exposure shall receive role-specific security training "
            "in addition to general awareness training."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.AT-02", "confidence": 0.88,
                "rationale": (
                    "PR.AT-02 directly requires individuals in specialized "
                    "roles to receive awareness and training so they can "
                    "perform relevant tasks with cybersecurity risks in mind — "
                    "exact alignment with this control's role-specific requirement."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 14.9", "confidence": 0.91,
                "rationale": (
                    "CIS 14.9 directly requires role-specific security "
                    "awareness and skills training — exact match to this "
                    "control's requirement."
                ),
            },
        ],
        "gaps_identified": [
            (
                "General awareness training is the only training for all "
                "roles. A database administrator, a finance employee with "
                "wire transfer authority, an HR professional with sensitive "
                "employee data, and a developer with production access "
                "all complete the same phishing awareness and password "
                "training. Role-specific risks — developer security, "
                "privileged access hygiene, data handling for sensitive "
                "functions — are not addressed."
            ),
            (
                "Roles with elevated risk are not identified. Without a "
                "formal process to identify which roles have elevated "
                "cybersecurity risk exposure, role-specific training "
                "requirements cannot be defined. The identification step "
                "is absent before the training requirement can be applied."
            ),
            (
                "Developers do not receive secure development training. "
                "Development teams are among the highest-risk roles — "
                "their code is deployed to production, they have access "
                "to source code and credentials, and they introduce "
                "the vulnerabilities that security teams spend resources "
                "detecting and remediating. Secure development training "
                "is commonly absent or entirely voluntary."
            ),
        ],
        "remediation_suggestions": [
            (
                "Identify elevated-risk roles: a formal process identifies "
                "roles with elevated cybersecurity risk exposure — "
                "developers, privileged access holders, data custodians, "
                "finance wire-transfer approvers, HR PII handlers. "
                "Each role type has defined training requirements."
            ),
            (
                "Develop role-specific training tracks: at minimum — "
                "developer security (OWASP Top 10, secure coding, credential "
                "management); privileged account holders (PAM, access hygiene, "
                "social engineering targeting); data handlers (data classification, "
                "handling requirements, breach reporting)."
            ),
            (
                "Require role-specific training before role access: new "
                "hires and role changes require completion of role-specific "
                "training before access associated with the elevated-risk "
                "role is provisioned."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "High-risk roles without role-specific training are the "
                "most likely source of significant security incidents — "
                "developers introducing vulnerabilities, privileged account "
                "holders targeted by spear phishing, and data handlers "
                "causing data breaches."
            ),
            "likelihood": "High — role-specific training beyond general awareness is absent in most programs.",
            "impact": "High — elevated-risk roles without targeted training are disproportionate contributors to incidents.",
            "risk_owner_role": "CISO with HR and role managers.",
            "acceptance_rationale_guidance": (
                "Document: elevated-risk role identification, training "
                "tracks available, and completion tracking by role."
            ),
            "review_period": "Annual role inventory and training curriculum review.",
            "compensating_controls_required": [
                "Technical controls (access gates, code review) as backstop to untrained elevated-risk roles.",
                "Targeted security onboarding for elevated-risk roles within 30 days of hire.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_37", "CIS_18:chunk_107"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0124", "source_type": "core",
        "category": "security_awareness",
        "source_doc": "SME_interview_20260515",
        "source_section": "Role-based training — general awareness only for high-risk roles",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Employees in roles with elevated cybersecurity responsibilities '
            "or risk exposure shall receive role-specific security training "
            'in addition to general awareness training."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0125 ── Undocumented security procedures (nuanced) ─────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Security procedures relevant to employee responsibilities "
            "shall be documented, maintained, and made accessible to "
            "employees who are required to follow them."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.AT-01", "confidence": 0.82,
                "rationale": (
                    "PR.AT-01 requires personnel to possess knowledge to "
                    "perform tasks with cybersecurity risks in mind. "
                    "Accessible, documented procedures are required for "
                    "employees to know what they are expected to do."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 14.1", "confidence": 0.83,
                "rationale": (
                    "CIS 14.1 requires maintaining a security awareness "
                    "program. Documented procedures are a required program "
                    "element — employees cannot follow undocumented "
                    "or inaccessible procedures."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Security procedures are undocumented or exist only in "
                "long-tenured employees' institutional knowledge. "
                "When those employees leave or change roles, the procedures "
                "go with them. Organizations discover procedural knowledge "
                "gaps when incidents require following procedures "
                "that were never written down."
            ),
            (
                "Documented procedures are outdated and don't reflect "
                "current systems or requirements. Procedures written for "
                "on-premises environments reference systems that were "
                "migrated to cloud years ago. Procedures for decommissioned "
                "tools remain while procedures for current tools are absent."
            ),
            (
                "Employees don't know procedures exist or where to find them. "
                "Procedures published in SharePoint, intranet, or policy "
                "portals that employees have never been directed to "
                "might as well not exist. Accessibility requires active "
                "direction, not just publication."
            ),
        ],
        "remediation_suggestions": [
            (
                "Inventory required procedures: identify all security-relevant "
                "operational tasks that require documented procedures — "
                "data handling, incident reporting, access request, "
                "password reset, and device security. Each is documented "
                "or flagged as a documentation gap."
            ),
            (
                "Define procedure review cadence: security procedures are "
                "reviewed annually and when the underlying systems or "
                "requirements change. Outdated procedures are updated "
                "or retired, not left in place."
            ),
            (
                "Actively communicate procedure locations: annual awareness "
                "training includes specific direction to procedure locations. "
                "New employee onboarding includes procedure access as "
                "a structured component."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undocumented and inaccessible security procedures mean "
                "employees cannot consistently execute required security "
                "tasks — especially during high-pressure situations "
                "where documented procedures are most needed."
            ),
            "likelihood": "High — procedural documentation gaps and currency issues are universal.",
            "impact": "Moderate to High — inconsistent security procedure execution creates gaps exploited in incidents.",
            "risk_owner_role": "CISO with procedure process owners.",
            "acceptance_rationale_guidance": (
                "Document: procedure inventory, currency status, and "
                "employee accessibility confirmation."
            ),
            "review_period": "Annual procedure inventory and currency review.",
            "compensating_controls_required": [
                "Procedure location communicated in annual training.",
                "Critical procedure review in tabletop exercises.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_36", "CIS_18:chunk_104"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0125", "source_type": "core",
        "category": "security_awareness",
        "source_doc": "SME_interview_20260515",
        "source_section": "Security procedures — undocumented, outdated, and inaccessible",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Security procedures relevant to employee responsibilities '
            "shall be documented, maintained, and made accessible to "
            'employees who are required to follow them."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0126 ── New employee training timing gap (nuanced) ─────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "New employees shall complete cybersecurity awareness training "
            "within 30 days of hire."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.AT-01", "confidence": 0.86,
                "rationale": (
                    "PR.AT-01 requires personnel to be trained for cybersecurity "
                    "risk awareness. New employee training within a defined "
                    "window ensures awareness precedes full system access."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 14.1", "confidence": 0.85,
                "rationale": (
                    "CIS 14.1 requires a security awareness program. "
                    "New employee training timing is a program element "
                    "ensuring coverage of employees from day of hire."
                ),
            },
        ],
        "gaps_identified": [
            (
                "New employees receive system access before completing "
                "security training. Onboarding processes provision access "
                "on day one; training is assigned in the learning management "
                "system but completed at the employee's convenience — "
                "which may be weeks after access is granted. "
                "The highest-risk period for new employee security missteps "
                "is before training is complete."
            ),
            (
                "30-day requirement has no enforcement. The training is "
                "assigned; completion is not gated against access. "
                "Employees who don't complete training within 30 days "
                "receive no consequence and retain full access."
            ),
            (
                "New employee training content is identical to annual "
                "refresh training. New employees need context-setting "
                "training covering organizational security culture, "
                "specific policies and procedures, reporting obligations, "
                "and role-specific requirements — not just the generic "
                "annual refresher."
            ),
        ],
        "remediation_suggestions": [
            (
                "Gate access on training completion: privileged access "
                "or access to sensitive data systems requires completion "
                "of security awareness training. Basic access provisioned "
                "on day one; elevated access requires training completion."
            ),
            (
                "Enforce the 30-day requirement: at day 30, uncompleted "
                "training generates an automated escalation to the employee's "
                "manager. At day 45, access may be suspended pending completion."
            ),
            (
                "Develop new employee-specific training content: an "
                "onboarding security module covers organizational security "
                "culture, key policies, reporting obligations, and "
                "role-specific requirements — distinct from the annual refresher."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "New employees with system access and incomplete training "
                "are the highest-risk group for security missteps — "
                "they lack the organizational context and awareness to "
                "recognize security risks specific to their environment."
            ),
            "likelihood": "High — access before training completion is the default onboarding pattern.",
            "impact": "High — new employee security incidents (accidental and targeted) are disproportionate to tenure.",
            "risk_owner_role": "CISO with HR.",
            "acceptance_rationale_guidance": (
                "Document: training-access gate implementation, enforcement "
                "mechanism, and new employee training content differentiation."
            ),
            "review_period": "Monthly new employee training completion audit.",
            "compensating_controls_required": [
                "Buddy system pairing new employees with experienced employees during first 90 days.",
                "Temporary access restrictions on sensitive systems during first 30 days.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_36", "CIS_18:chunk_104"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0126", "source_type": "core",
        "category": "security_awareness",
        "source_doc": "best_practice_20260515",
        "source_section": "New employee training timing — access before training and unenforced deadline",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"New employees shall complete cybersecurity awareness training '
            'within 30 days of hire."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0127 ── Social engineering beyond phishing (nuanced) ───────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Security awareness training shall include recognition and "
            "response training for social engineering attack techniques "
            "relevant to the organization's threat landscape."
        ),
        "framework_mappings": [
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 14.2", "confidence": 0.91,
                "rationale": (
                    "CIS 14.2 directly requires training workforce members "
                    "to recognize social engineering attacks — not just "
                    "phishing, but the full range of social engineering "
                    "techniques."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.AT-01", "confidence": 0.84,
                "rationale": (
                    "PR.AT-01 requires personnel training for cybersecurity "
                    "risk awareness. Social engineering recognition is a "
                    "required component of that awareness for the human "
                    "attack surface."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Training covers phishing exclusively, not the full social "
                "engineering attack surface. Email phishing is one vector — "
                "and the one organizations simulate and train most. "
                "Vishing (voice phishing), smishing (SMS phishing), "
                "business email compromise, pretexting, and physical "
                "social engineering (tailgating, badge cloning pretexts) "
                "receive little or no training coverage."
            ),
            (
                "Training scenarios are generic, not organization-specific. "
                "Generic social engineering training describes techniques "
                "in the abstract — it doesn't simulate calls that impersonate "
                "the company's real help desk, emails that use the company's "
                "real vendor names, or pretexts specific to the organization's "
                "industry and role types."
            ),
            (
                "AI-generated social engineering attacks are not addressed. "
                "AI-generated spear phishing, voice cloning attacks "
                "impersonating executives, and deepfake video impersonation "
                "represent current threat techniques that generic social "
                "engineering training doesn't address."
            ),
        ],
        "remediation_suggestions": [
            (
                "Expand training to full social engineering coverage: "
                "modules for each significant attack vector — phishing, "
                "vishing, smishing, BEC, pretexting, and physical "
                "social engineering. Not all employees need all modules, "
                "but each module addresses a real attack type."
            ),
            (
                "Make scenarios organization-specific: training uses "
                "company-specific context — real vendor names, plausible "
                "role-specific pretexts, organizational context. "
                "Employees recognize attacks targeting their specific "
                "environment."
            ),
            (
                "Update for AI-enhanced attacks: annual training refresh "
                "includes current techniques. AI-generated spear phishing "
                "and voice impersonation scenarios are added as they "
                "become operationally relevant."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Training focused exclusively on email phishing leaves "
                "employees unprepared for vishing, smishing, BEC, and "
                "AI-enhanced attacks — which are increasingly used as "
                "primary enterprise attack vectors."
            ),
            "likelihood": "High — phishing-only training programs are near-universal.",
            "impact": "High — vishing and BEC attacks are high-success, high-impact enterprise threats.",
            "risk_owner_role": "CISO with HR.",
            "acceptance_rationale_guidance": (
                "Document: attack vector coverage in training, scenario "
                "specificity, and AI-enhanced attack coverage."
            ),
            "review_period": "Annual training content review including current attack technique coverage.",
            "compensating_controls_required": [
                "Callback verification procedures for high-risk phone requests.",
                "BEC detection email filtering.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_36", "CIS_18:chunk_105"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0127", "source_type": "core",
        "category": "security_awareness",
        "source_doc": "best_practice_20260515",
        "source_section": "Social engineering training — phishing-only coverage, absent vishing and BEC",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Security awareness training shall include recognition and '
            "response training for social engineering attack techniques "
            'relevant to the organization\'s threat landscape."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0128 ── Contractor and vendor awareness (nuanced) ──────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Contractors, consultants, and temporary workers with access "
            "to organizational systems shall complete security awareness "
            "training commensurate with their access level."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.AT-02", "confidence": 0.85,
                "rationale": (
                    "PR.AT-02 requires individuals in specialized roles "
                    "to receive training for cybersecurity risk awareness. "
                    "Contractors with system access are specialized in "
                    "the sense that they have access without long-term "
                    "organizational socialization — targeted awareness "
                    "is specifically required."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 14.9", "confidence": 0.81,
                "rationale": (
                    "CIS 14.9 requires role-specific security training. "
                    "Contractors are a workforce role with distinct security "
                    "awareness requirements — external parties with "
                    "organizational access and no organizational culture context."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Contractors receive no security awareness training. "
                "Employee onboarding includes training; contractor onboarding "
                "focuses on project access provisioning. Contractors with "
                "broad system access, handling sensitive data, and working "
                "remotely receive no organizational security orientation. "
                "They are treated as users of organizational systems "
                "without the security obligations that come with that access."
            ),
            (
                "Contractor training requirements are not in contracts. "
                "Security awareness training for contractors is an "
                "organizational obligation that must be contractual — "
                "but most contractor agreements don't specify training "
                "requirements, completion timelines, or consequences "
                "for non-completion."
            ),
            (
                "Long-term contractors are subject to the same training "
                "gap as new employees — permanently. A contractor who "
                "has worked for the organization for three years without "
                "training has accumulated the same risk as a new employee "
                "on day one, repeated every day."
            ),
        ],
        "remediation_suggestions": [
            (
                "Include contractor security training in onboarding: "
                "contractor access provisioning is gated on completion "
                "of a security awareness module covering organizational "
                "policies, data handling requirements, incident reporting, "
                "and acceptable use."
            ),
            (
                "Include training requirements in contractor agreements: "
                "security training completion within 30 days of engagement "
                "start, and annual refresh, are contractual requirements."
            ),
            (
                "Apply annual training requirements to long-term contractors: "
                "contractors engaged for more than 12 months complete "
                "annual security awareness refresh on the same cycle "
                "as employees."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Contractors with organizational access and no security "
                "training are higher-risk than employees — external parties "
                "without organizational culture, potentially targeted "
                "specifically because of known access, and without "
                "the awareness that limits employee-side risk."
            ),
            "likelihood": "High — contractor training exclusion from employee awareness programs is near-universal.",
            "impact": "High — contractors are a confirmed high-risk group for credential theft, insider threat, and data exposure.",
            "risk_owner_role": "CISO with Procurement and HR.",
            "acceptance_rationale_guidance": (
                "Document: contractor training requirements, contract "
                "inclusion status, and completion tracking."
            ),
            "review_period": "Annual contractor training compliance audit.",
            "compensating_controls_required": [
                "Contractor access restricted to minimum necessary systems.",
                "Enhanced monitoring on contractor accounts.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_37", "CIS_18:chunk_107"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0128", "source_type": "core",
        "category": "security_awareness",
        "source_doc": "best_practice_20260515",
        "source_section": "Contractor training — system access without awareness requirements",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Contractors, consultants, and temporary workers with access '
            "to organizational systems shall complete security awareness "
            'training commensurate with their access level."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0129 ── Training program governance (straightforward) ───────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The security awareness training program shall be formally "
            "documented with defined scope, content, delivery schedule, "
            "and governance responsibilities."
        ),
        "framework_mappings": [
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 14.1", "confidence": 0.90,
                "rationale": (
                    "CIS 14.1 requires establishing and maintaining a security "
                    "awareness program. A documented program with defined "
                    "governance is the establishment and maintenance requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.AT-01", "confidence": 0.82,
                "rationale": (
                    "PR.AT-01 requires personnel to be informed and trained. "
                    "A documented program with defined governance ensures "
                    "training is consistently delivered and maintained."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Training exists as a recurring task, not a managed program. "
                "Annual training is scheduled and completed — but no document "
                "defines: what the program is intended to achieve, "
                "who is responsible for content, who approves content changes, "
                "what the exception process is, how effectiveness is measured, "
                "or how the program is updated. The training runs; "
                "the program doesn't exist."
            ),
            (
                "No named program owner. Training is administered by an LMS "
                "administrator, assigned by HR, and overseen by no one "
                "specifically. Content decisions, update decisions, and "
                "exception decisions are made ad hoc by whoever is "
                "available — not by a designated program owner with "
                "defined authority."
            ),
        ],
        "remediation_suggestions": [
            (
                "Document the program charter: scope (who is covered), "
                "required training types and frequencies by role, "
                "content review process, exception handling, "
                "effectiveness measurement, and escalation paths. "
                "The charter is reviewed and approved by the CISO annually."
            ),
            (
                "Designate a program owner: a named individual responsible "
                "for program currency, effectiveness, and governance. "
                "Not the LMS administrator — the person accountable "
                "for whether the program achieves its security objectives."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "A training task without a program produces inconsistent "
                "coverage, stale content, and no accountability for "
                "effectiveness — training occurs but the security "
                "objective may not be met."
            ),
            "likelihood": "High — documented security awareness program charters are absent in most organizations.",
            "impact": "Moderate — governance gap affecting program consistency, accountability, and improvement.",
            "risk_owner_role": "CISO as program owner.",
            "acceptance_rationale_guidance": (
                "Document: charter development timeline, designated owner, "
                "and governance review process."
            ),
            "review_period": "Annual program charter review.",
            "compensating_controls_required": [
                "Annual effectiveness review even without formal charter.",
                "CISO approval required for content changes.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_36", "CIS_18:chunk_104"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0129", "source_type": "core",
        "category": "security_awareness",
        "source_doc": "SME_interview_20260515",
        "source_section": "Training program governance — recurring task without documented program",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The security awareness training program shall be formally '
            "documented with defined scope, content, delivery schedule, "
            'and governance responsibilities."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0130 ── Incident reporting culture (nuanced) ───────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Employees shall be trained to recognize and report potential "
            "security incidents, suspicious activity, and policy violations "
            "through defined reporting channels."
        ),
        "framework_mappings": [
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 14.6", "confidence": 0.90,
                "rationale": (
                    "CIS 14.6 directly requires training workforce members "
                    "on recognizing and reporting security incidents — "
                    "exact alignment with this control's training requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "DETECT",
                "category": "DE.AE-08", "confidence": 0.81,
                "rationale": (
                    "DE.AE-08 requires incidents to be declared based on "
                    "defined criteria. Employee reporting is a detection "
                    "mechanism — trained employees who report suspicious "
                    "activity contribute to incident identification."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Employees don't know what to report or how. Training "
                "covers recognizing threats — phishing, suspicious emails — "
                "but doesn't specify what the employee should do: "
                "report to whom, through what channel, with what information, "
                "and by when. Employees who recognize a potential incident "
                "but don't know the reporting process don't report — "
                "or report to the wrong person."
            ),
            (
                "Fear of reporting deters incident disclosure. Employees "
                "who accidentally click a phishing email, lose a device, "
                "or make a security mistake may not report because they "
                "fear punishment. Organizations without an explicit "
                "no-retaliation reporting culture suppress security reports — "
                "discovering incidents later, after damage has extended."
            ),
            (
                "Reporting channels are not widely known. A security reporting "
                "email address or ticketing system exists but is not "
                "communicated in training — employees use help desk channels "
                "or informal conversations rather than the security reporting path."
            ),
        ],
        "remediation_suggestions": [
            (
                "Include specific reporting instructions in training: "
                "what to report (phishing attempts, suspicious activity, "
                "accidental data disclosure, lost devices), how to report "
                "(specific channel, required information), and the response "
                "timeline. Reporting instructions are practical, not aspirational."
            ),
            (
                "Establish and communicate a no-retaliation policy: explicit "
                "organizational commitment to no-retaliation for good-faith "
                "security reports, communicated in training and from "
                "executive leadership. Security reporting is rewarded, "
                "not penalized."
            ),
            (
                "Publicize reporting channels: security reporting channel "
                "(email, app, phone) is in training materials, on intranet "
                "home page, and reinforced in phishing simulation debrief "
                "pages."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Employees who can't or won't report security incidents "
                "extend incident dwell time — incidents detected by employees "
                "who report early are contained faster and cheaper."
            ),
            "likelihood": "High — reporting channel knowledge and no-retaliation culture are absent in most programs.",
            "impact": "High — delayed reporting extends incident dwell time and damage scope.",
            "risk_owner_role": "CISO with HR and senior leadership for culture component.",
            "acceptance_rationale_guidance": (
                "Document: reporting channel communication, no-retaliation "
                "policy, and employee reporting rate as a culture metric."
            ),
            "review_period": "Annual training review including reporting instructions currency.",
            "compensating_controls_required": [
                "Anonymous security reporting option for employees who fear retaliation.",
                "CISO acknowledgment of employee-reported incidents to reinforce reporting culture.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_36", "CIS_18:chunk_108"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0130", "source_type": "core",
        "category": "security_awareness",
        "source_doc": "best_practice_20260515",
        "source_section": "Incident reporting culture — unknown channels and fear of retaliation",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Employees shall be trained to recognize and report potential '
            "security incidents, suspicious activity, and policy violations "
            'through defined reporting channels."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0131 ── Security culture metrics (nuanced) ─────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "The effectiveness of the security awareness program shall "
            "be measured through defined metrics that assess behavioral "
            "outcomes, not only training completion."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0", "function": "GOVERN",
                "category": "GV.OV-02", "confidence": 0.79,
                "rationale": (
                    "GV.OV-02 requires cybersecurity program results to inform "
                    "and improve strategy. Behavioral outcome metrics provide "
                    "meaningful program results that completion metrics do not."
                ),
            },
            {
                "framework": "CIS 18", "function": "IG2",
                "category": "CIS 14.1", "confidence": 0.82,
                "rationale": (
                    "CIS 14.1 requires maintaining a security awareness program. "
                    "Effectiveness measurement is a required element of "
                    "'maintaining' — a program that can't demonstrate "
                    "effectiveness is not maintained, it is administered."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Completion rate is the only program metric. 95% training "
                "completion is reported as program success — but completion "
                "rate doesn't measure whether employees are more security-aware "
                "after training. An organization with 95% completion and a "
                "35% phishing click rate has a training program that isn't "
                "working. Completion satisfies the audit; click rate "
                "reveals reality."
            ),
            (
                "Behavioral metrics are not collected or reported. Phishing "
                "click rate trend, incident reporting rate, policy violation "
                "rate, and help desk security-related call volume are "
                "behavioral outcome metrics — they measure whether awareness "
                "training is changing behavior. These are available but "
                "not connected to the training program evaluation."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define behavioral outcome metrics for the program: phishing "
                "click rate (from simulations), incident report rate per "
                "employee, policy violation rate, and repeat security "
                "incident rate by employee. These metrics are tracked "
                "quarterly alongside completion rates."
            ),
            (
                "Report behavioral metrics to leadership: awareness program "
                "effectiveness reporting to leadership includes both completion "
                "rate and behavioral outcome metrics. Programs with high "
                "completion and poor behavioral outcomes trigger program review."
            ),
            (
                "Use behavioral metrics to improve content: high click rates "
                "on specific phishing scenarios indicate training gaps in "
                "those areas. Behavioral data drives content improvement."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Completion-only program measurement produces confidence "
                "in training effectiveness that behavioral data may not "
                "support — the organization believes training is working "
                "without evidence that it is."
            ),
            "likelihood": "High — behavioral outcome measurement is absent in most awareness programs.",
            "impact": "Moderate — false confidence in program effectiveness from misleading metrics.",
            "risk_owner_role": "CISO as program owner.",
            "acceptance_rationale_guidance": (
                "Document: behavioral metrics collected, reporting cadence, "
                "and metric-to-improvement linkage."
            ),
            "review_period": "Quarterly behavioral metrics review.",
            "compensating_controls_required": [
                "Annual independent assessment of program effectiveness.",
                "Phishing simulation as minimum behavioral outcome measure.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_12", "CIS_18:chunk_104"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0131", "source_type": "core",
        "category": "security_awareness",
        "source_doc": "SME_interview_20260515",
        "source_section": "Security program metrics — completion-only measurement without behavioral outcomes",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"The effectiveness of the security awareness program shall '
            "be measured through defined metrics that assess behavioral "
            'outcomes, not only training completion."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0133 ── Data handling training (straightforward) ───────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Employees who handle sensitive or regulated data shall "
            "receive training on data classification, handling requirements, "
            "and reporting obligations specific to the data they access."
        ),
        "framework_mappings": [
            {
                "framework": "CIS 18", "function": "IG1",
                "category": "CIS 14.4", "confidence": 0.90,
                "rationale": (
                    "CIS 14.4 directly requires training workforce members "
                    "on data handling best practices — exact alignment with "
                    "this control's data handling training requirement."
                ),
            },
            {
                "framework": "NIST CSF 2.0", "function": "PROTECT",
                "category": "PR.AT-02", "confidence": 0.84,
                "rationale": (
                    "PR.AT-02 requires specialized role training. Employees "
                    "handling sensitive or regulated data are a specialized "
                    "role requiring data-specific training beyond general awareness."
                ),
            },
        ],
        "gaps_identified": [
            (
                "Employees handling PII, PHI, or financial data receive "
                "no data-specific training. General awareness training "
                "covers 'don't share passwords' — it does not cover "
                "how to classify data, when data may be shared and with "
                "whom, how to securely transmit sensitive data, or "
                "what to do when a data handling error occurs. "
                "Employees in data-handling roles make compliance "
                "decisions daily without the training to make them correctly."
            ),
            (
                "Regulatory-specific training is absent. Employees handling "
                "PHI haven't been trained on HIPAA minimum necessary "
                "standards. Employees with PCI data haven't been trained "
                "on cardholder data handling restrictions. General data "
                "privacy awareness is treated as equivalent to regulatory "
                "compliance training — it is not."
            ),
            (
                "Training doesn't cover breach reporting obligations. "
                "An employee who accidentally emails a spreadsheet of "
                "customer PII to the wrong recipient may not recognize "
                "this as a reportable breach or know the reporting "
                "obligation and timeline."
            ),
        ],
        "remediation_suggestions": [
            (
                "Develop data handling training by data type: HIPAA training "
                "for PHI handlers; PCI training for cardholder data handlers; "
                "general PII training for all employees with customer data "
                "access. Each covers classification, handling rules, "
                "transmission requirements, and breach reporting."
            ),
            (
                "Require training before data access: access to sensitive "
                "or regulated data is gated on completion of the relevant "
                "data handling training module."
            ),
            (
                "Include breach reporting in training: employees are trained "
                "on what constitutes a reportable incident for the data "
                "they handle, the internal reporting channel, and the "
                "organizational response timeline."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Employees handling regulated data without regulatory-specific "
                "training make compliance decisions without the knowledge "
                "to make them correctly — producing preventable regulatory "
                "violations."
            ),
            "likelihood": "High — data-specific training is absent in most awareness programs.",
            "impact": "High for regulated data — HIPAA and PCI violations from employee data handling errors.",
            "risk_owner_role": "CISO with Privacy Officer and Compliance.",
            "acceptance_rationale_guidance": (
                "Document: data type training coverage, access gate "
                "implementation, and breach reporting training status."
            ),
            "review_period": "Annual data handling training review. Triggered by regulatory changes.",
            "compensating_controls_required": [
                "DLP controls as technical backstop to untrained data handling decisions.",
                "Data handling incident tracking to measure training effectiveness.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "citations": ["NIST_CSF_2.0:chunk_37", "CIS_18:chunk_106"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0133", "source_type": "core",
        "category": "security_awareness",
        "source_doc": "SME_interview_20260515",
        "source_section": "Data handling training — absent regulatory-specific training for data handlers",
        "created_by": "human", "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8", "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Employees who handle sensitive or regulated data shall '
            "receive training on data classification, handling requirements, "
            'and reporting obligations specific to the data they access."'
        ),
        "assistant_content": "populated by writer",
    },
))


# ── BATCH RUNNER ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\nControlSense — Writing batch_core_010_security_awareness")
    print(f"{'─' * 56}")
    success = 0
    for analysis_dict, metadata_dict in EXAMPLES:
        if validate_and_write(analysis_dict, metadata_dict):
            success += 1
    print(f"{'─' * 56}")
    print(f"Written: {success} / {len(EXAMPLES)}")
    print(f"\nRun python3 training/writer.py to verify total count.")
