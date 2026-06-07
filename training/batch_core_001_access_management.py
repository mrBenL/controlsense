"""
ControlSense — Core Training Batch 001
Category: Access Management
Examples: cs-0002 through cs-0011
Run: python3 training/batch_core_001_access_management.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from training.writer import validate_and_write

EXAMPLES = []

# ── cs-0002 ── MFA for remote access (straightforward) ────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Multi-factor authentication shall be required for all remote "
            "access to organizational systems."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.AA-03",
                "confidence": 0.92,
                "rationale": (
                    "PR.AA-03 requires users and services to be authenticated. "
                    "MFA is the primary mechanism for strengthening remote "
                    "access authentication assurance."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG1",
                "category": "CIS 6.3",
                "confidence": 0.91,
                "rationale": (
                    "CIS 6.3 requires MFA for externally-exposed applications. "
                    "Remote access systems are externally exposed by definition."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG1",
                "category": "CIS 6.4",
                "confidence": 0.94,
                "rationale": (
                    "CIS 6.4 directly requires MFA for remote network access — "
                    "exact alignment with this control's intent."
                ),
            },
        ],
        "gaps_identified": [
            (
                "'Remote access' is undefined — VPN, RDP, cloud console access, "
                "and developer SSH tunnels each present distinct risk profiles "
                "and may be interpreted as excluded without explicit scoping."
            ),
            (
                "No monitoring requirement for MFA bypass attempts. Help desk "
                "social engineering to reset or bypass MFA is a primary attack "
                "vector not addressed by requiring MFA alone."
            ),
            (
                "No fallback authentication process documented for MFA "
                "unavailability scenarios. Undocumented fallback mechanisms "
                "frequently become permanent bypass paths."
            ),
            (
                "Contractors and third parties with remote access not explicitly "
                "included. 'All remote access' is commonly interpreted by vendors "
                "as applying only to employees."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define 'remote access' explicitly: enumerate covered mechanisms "
                "(VPN, RDP gateways, cloud consoles, SSH, and any vendor access "
                "portals) so there is no interpretive gap."
            ),
            (
                "Add MFA bypass monitoring requirement: alert on help desk MFA "
                "resets, repeated failed MFA attempts, and fallback method usage."
            ),
            (
                "Document and restrict fallback authentication: any MFA fallback "
                "mechanism must be formally approved, time-limited, and audited."
            ),
            (
                "Explicitly include contractors, vendors, and service partners "
                "in scope or document their exclusion with a separate control "
                "governing third-party remote access."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undefined remote access scope and unmonitored bypass mechanisms "
                "create uncontrolled authentication gaps exploitable by external "
                "attackers and malicious insiders."
            ),
            "likelihood": (
                "High — MFA bypass via help desk social engineering is a "
                "documented, prevalent attack technique requiring minimal "
                "technical sophistication."
            ),
            "impact": (
                "Critical — successful MFA bypass provides authenticated remote "
                "access equivalent to a valid user session."
            ),
            "risk_owner_role": (
                "CISO or designated risk owner with authority over remote "
                "access policy and third-party access governance."
            ),
            "acceptance_rationale_guidance": (
                "Document: specific remote access mechanisms excluded from scope, "
                "compensating controls for each exclusion, and monitoring "
                "coverage for MFA bypass attempts. Blanket acceptance without "
                "documented scope is not defensible."
            ),
            "review_period": (
                "90-day review required. Reassess immediately following any "
                "MFA bypass incident or social engineering attempt."
            ),
            "compensating_controls_required": [
                "Privileged Access Workstation (PAW) requirement for all remote admin access.",
                "Help desk MFA reset procedure with identity verification requirements.",
                "Remote access session logging for all authenticated sessions.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "cross_domain_inferences": [
            {
                "domain": "Security Awareness",
                "description": (
                    "The control governs the technical MFA requirement but does "
                    "not address social engineering attacks targeting the MFA "
                    "process itself. Help desk procedures for MFA resets are a "
                    "Security Awareness and process control gap, not a technical one."
                ),
                "frameworks": ["NIST CSF 2.0 PR.AT-01", "CIS 18 CIS 14.1"],
                "confidence": 0.67,
                "rationale": (
                    "Control text requires MFA but does not reference the human "
                    "process surrounding MFA administration. Help desk social "
                    "engineering is the documented primary bypass for MFA — "
                    "omitting the human layer leaves the technical control "
                    "partially effective."
                ),
                "label": "moderate_confidence_inference",
            }
        ],
        "supplemental_references": [
            {
                "framework": "NIST 800-53 Rev 5",
                "control_id": "IA-2",
                "control_name": "Identification and Authentication (Organizational Users)",
                "context_note": (
                    "Here is another way to look at this: IA-2(1) specifically "
                    "addresses MFA for network access to privileged accounts, "
                    "and IA-2(2) covers non-privileged accounts — providing "
                    "explicit scoping language this control lacks."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=IA-2"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_31", "CIS_18:chunk_44"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0002",
        "source_type": "core",
        "category": "access_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "MFA remote access — scope definition and bypass monitoring",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Multi-factor authentication shall be required for all remote '
            'access to organizational systems."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0003 ── Least privilege (straightforward) ───────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Users shall be granted the minimum level of access necessary "
            "to perform their job functions."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.AA-05",
                "confidence": 0.92,
                "rationale": (
                    "PR.AA-05 requires access permissions and entitlements to be "
                    "defined in policy, managed, enforced, and reviewed. Least "
                    "privilege is the foundational principle of PR.AA-05."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG2",
                "category": "CIS 6.8",
                "confidence": 0.87,
                "rationale": (
                    "CIS 6.8 requires defining and maintaining role-based access "
                    "control — the primary mechanism for operationalizing least "
                    "privilege at scale."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG1",
                "category": "CIS 6.1",
                "confidence": 0.79,
                "rationale": (
                    "CIS 6.1 requires establishing an access granting process. "
                    "Least privilege requires a defined process for determining "
                    "minimum access — CIS 6.1 is the process anchor."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No defined process for determining 'minimum necessary' access — "
                "without a role matrix or access classification, this determination "
                "is entirely subjective and inconsistently applied across teams."
            ),
            (
                "No access review cadence specified. Minimum access at provisioning "
                "becomes excessive access over time as job functions evolve and "
                "temporary access accumulates."
            ),
            (
                "No process for access modification when job roles change. The "
                "mover scenario — employee changing roles — is not addressed, "
                "resulting in access accumulation across roles."
            ),
            (
                "Scope is limited to 'users' — contractors, service accounts, "
                "and application identities are commonly excluded under this "
                "framing, leaving non-human identities ungoverned."
            ),
        ],
        "remediation_suggestions": [
            (
                "Establish and maintain a role-access matrix defining minimum "
                "access for each job function. Provisioning decisions must "
                "reference the matrix, not individual manager judgment."
            ),
            (
                "Define a periodic access review cadence: quarterly for standard "
                "users, monthly for privileged roles, triggered review on role change."
            ),
            (
                "Add a role change trigger: any position change initiates an "
                "access review and revocation of access no longer required "
                "before new access is provisioned."
            ),
            (
                "Expand scope explicitly to include contractors, service accounts, "
                "and application identities, or document a separate control "
                "governing non-human identity least privilege."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Absence of a defined minimum-access process results in access "
                "accumulation — users holding more access than required, "
                "increasing blast radius of compromised credentials."
            ),
            "likelihood": (
                "High — access accumulation without a review process is "
                "statistically inevitable in organizations with any staff movement."
            ),
            "impact": (
                "High — excessive access enables lateral movement and data "
                "access beyond the scope of a user's legitimate function."
            ),
            "risk_owner_role": (
                "CISO or Identity and Access Management program owner with "
                "authority over access provisioning processes."
            ),
            "acceptance_rationale_guidance": (
                "Document: interim compensating controls (enhanced monitoring "
                "for anomalous access patterns), timeline to role matrix "
                "development, and scope of users covered. Acceptance without "
                "a role matrix development commitment is not sufficient."
            ),
            "review_period": (
                "Annual review minimum. Accelerate to quarterly if access "
                "accumulation incidents or audit findings are identified."
            ),
            "compensating_controls_required": [
                "Anomalous access behavior monitoring via SIEM or UEBA tooling.",
                "Manual review of high-privilege accounts on a defined cadence.",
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
                "control_id": "AC-6",
                "control_name": "Least Privilege",
                "context_note": (
                    "Here is another way to look at this: AC-6 provides "
                    "specific implementation requirements for least privilege "
                    "including explicit enumeration of privileged functions "
                    "and a prohibition on users operating with more privilege "
                    "than necessary for their assigned tasks."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=AC-6"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_29", "CIS_18:chunk_51"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0003",
        "source_type": "core",
        "category": "access_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "Least privilege — role matrix and accumulation gaps",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Users shall be granted the minimum level of access necessary '
            'to perform their job functions."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0004 ── Account termination (nuanced) ───────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "User accounts shall be disabled within 24 hours of employee termination."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.AA-05",
                "confidence": 0.88,
                "rationale": (
                    "PR.AA-05 requires access permissions to be managed and "
                    "revoked. Timely account disablement on termination is a "
                    "core access revocation requirement."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG1",
                "category": "CIS 6.2",
                "confidence": 0.93,
                "rationale": (
                    "CIS 6.2 directly requires establishing an access revoking "
                    "process. Account disablement on termination is the primary "
                    "use case CIS 6.2 addresses."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG1",
                "category": "CIS 5.3",
                "confidence": 0.84,
                "rationale": (
                    "CIS 5.3 requires disabling dormant accounts. Terminated "
                    "employee accounts are dormant from the moment of termination "
                    "and must be disabled promptly."
                ),
            },
        ],
        "gaps_identified": [
            (
                "24-hour window is insufficient for high-risk involuntary "
                "terminations. A disgruntled employee retains authenticated "
                "access for up to 24 hours — sufficient time for data exfiltration, "
                "sabotage, or credential sharing. Immediate disablement should "
                "be required for involuntary separations."
            ),
            (
                "Control covers termination only — the mover scenario (role "
                "change, department transfer) and contractor offboarding are "
                "not addressed. Access accumulation across roles is a common "
                "audit finding not captured here."
            ),
            (
                "No verification mechanism that disablement actually occurred. "
                "'Shall be disabled' without an audit or confirmation requirement "
                "is an unenforceable control — process failure goes undetected."
            ),
            (
                "Shared account credentials known to the terminated employee "
                "are not addressed. Account disablement does not revoke knowledge "
                "of shared passwords, VPN pre-shared keys, or API keys."
            ),
        ],
        "remediation_suggestions": [
            (
                "Differentiate termination types: voluntary separations may "
                "allow 24 hours, involuntary separations require immediate "
                "disablement coordinated with HR notification to IT."
            ),
            (
                "Extend control scope to role changes: any position change "
                "triggers an access review within 5 business days. Access "
                "no longer required for the new role is revoked before "
                "new access is provisioned."
            ),
            (
                "Add verification requirement: IT must confirm account "
                "disablement within 2 hours of disablement action. HR "
                "retains a signed confirmation record."
            ),
            (
                "Add shared credential rotation requirement: any shared "
                "accounts or credentials known to the terminated employee "
                "must be rotated within 24 hours of termination."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Active accounts belonging to terminated employees — particularly "
                "those involuntarily separated — represent a high-probability "
                "insider threat vector for data theft and sabotage."
            ),
            "likelihood": (
                "High — terminated employee account misuse is among the most "
                "common and well-documented insider threat scenarios."
            ),
            "impact": (
                "Critical — a terminated employee with active access retains "
                "full capabilities of their previous role including data access, "
                "system modification, and credential abuse."
            ),
            "risk_owner_role": (
                "CISO in coordination with HR leadership. Both parties must "
                "be named — termination access revocation is a cross-functional "
                "process failure risk."
            ),
            "acceptance_rationale_guidance": (
                "Document: technical constraints preventing immediate revocation, "
                "compensating monitoring controls active during the exposure "
                "window, and a committed timeline to automated provisioning "
                "integration with HR systems."
            ),
            "review_period": (
                "90-day review. Immediate reassessment if a terminated employee "
                "account is found active beyond the permitted window."
            ),
            "compensating_controls_required": [
                "Enhanced monitoring on all accounts in the 24-hour post-termination window.",
                "Immediate revocation of remote access and VPN credentials at termination.",
                "Shared credential rotation checklist completed before exit interview closes.",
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
                "control_id": "AC-2",
                "control_name": "Account Management",
                "context_note": (
                    "Here is another way to look at this: AC-2(3) specifically "
                    "addresses disabling accounts within an organization-defined "
                    "time period for account inactivity — providing a framework "
                    "for formalizing both the 24-hour window and the verification "
                    "requirement."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=AC-2"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_29", "CIS_18:chunk_39"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0004",
        "source_type": "core",
        "category": "access_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "Account termination — 24-hour window and verification gaps",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"User accounts shall be disabled within 24 hours of employee termination."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0005 ── Access recertification (nuanced) ────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Access rights shall be reviewed and certified by managers "
            "on a quarterly basis."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.AA-05",
                "confidence": 0.89,
                "rationale": (
                    "PR.AA-05 requires access permissions and entitlements to "
                    "be reviewed. Quarterly manager certification is a common "
                    "implementation mechanism for this review requirement."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG2",
                "category": "CIS 6.8",
                "confidence": 0.86,
                "rationale": (
                    "CIS 6.8 requires maintaining role-based access control — "
                    "periodic recertification is the primary mechanism for "
                    "ensuring RBAC remains current and accurate."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG1",
                "category": "CIS 6.1",
                "confidence": 0.77,
                "rationale": (
                    "CIS 6.1 establishes the access granting process. "
                    "Recertification is the ongoing validation that the original "
                    "access grant remains appropriate."
                ),
            },
        ],
        "gaps_identified": [
            (
                "'Certified' is undefined — in practice, quarterly certification "
                "commonly becomes a rubber-stamp exercise where managers approve "
                "all access without verification. No validation mechanism ensures "
                "managers understand what they are certifying."
            ),
            (
                "No escalation path when a manager does not complete the review "
                "by the quarterly deadline. Incomplete reviews are commonly "
                "treated as implicit approval rather than a compliance failure."
            ),
            (
                "Quarterly cadence is insufficient for privileged access — "
                "elevated permissions should be reviewed monthly or on a "
                "continuous basis given their higher risk profile."
            ),
            (
                "No remediation timeline for access identified as inappropriate "
                "during review. Without a revocation deadline, findings from "
                "recertification do not result in timely access removal."
            ),
            (
                "No process for managers who have left the organization — "
                "orphaned access reviews create gaps in coverage for teams "
                "with vacant management positions."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define 'certified': managers must attest that they have "
                "individually reviewed each access item and confirmed it "
                "remains necessary for the user's current role. Auto-approval "
                "must be disabled."
            ),
            (
                "Add escalation: reviews not completed within the defined "
                "window escalate to the manager's supervisor with a 5-day "
                "resolution deadline before access is suspended pending review."
            ),
            (
                "Differentiate cadence by privilege level: standard users "
                "quarterly, privileged users monthly, highly privileged accounts "
                "(admins, executives) on a continuous or event-triggered basis."
            ),
            (
                "Define a revocation SLA: access identified as inappropriate "
                "must be revoked within 5 business days of certification completion."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Rubber-stamp recertification allows inappropriate access to "
                "persist indefinitely. Users retain access beyond what their "
                "role requires, creating excess blast radius for compromised "
                "credentials."
            ),
            "likelihood": (
                "High — rubber-stamp certification is the documented norm in "
                "organizations without enforcement mechanisms or manager training."
            ),
            "impact": (
                "High — persistent inappropriate access represents the "
                "accumulated risk of every role change and access grant "
                "that was not properly revoked."
            ),
            "risk_owner_role": (
                "CISO or IAM program owner. HR must be co-owner given the "
                "dependency on manager participation in the review process."
            ),
            "acceptance_rationale_guidance": (
                "Document: what percentage of access items are being reviewed "
                "versus rubber-stamped, what monitoring is in place to detect "
                "anomalous access, and a committed timeline to implementing "
                "enforcement mechanisms."
            ),
            "review_period": (
                "Annual review of the recertification program itself — not just "
                "individual certifications. Assess completion rates and "
                "revocation outcomes."
            ),
            "compensating_controls_required": [
                "Completion rate tracking with management reporting for non-compliance.",
                "Anomalous access behavior monitoring to compensate for rubber-stamping.",
                "Spot audit of a sample of certified access items quarterly.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "cross_domain_inferences": [
            {
                "domain": "Security Awareness",
                "description": (
                    "The rubber-stamp pattern in access certification is "
                    "frequently a Security Awareness failure: managers do not "
                    "understand the risk implications of what they are certifying "
                    "or the consequences of certifying inappropriate access. "
                    "Training managers on access certification responsibility "
                    "is a gap not addressed by this control."
                ),
                "frameworks": ["NIST CSF 2.0 PR.AT-02", "CIS 18 CIS 14.2"],
                "confidence": 0.61,
                "rationale": (
                    "Control text assigns certification responsibility to managers "
                    "without referencing any training or awareness requirement. "
                    "The absence of this reference in a human-dependent control "
                    "is a documented risk factor for certification theater."
                ),
                "label": "moderate_confidence_inference",
            }
        ],
        "supplemental_references": [
            {
                "framework": "NIST 800-53 Rev 5",
                "control_id": "AC-2",
                "control_name": "Account Management",
                "context_note": (
                    "Here is another way to look at this: AC-2 requires "
                    "reviewing accounts for compliance with account management "
                    "requirements on an organization-defined frequency — and "
                    "explicitly requires authorization of access. AC-2(7) "
                    "addresses privileged account review specifically."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=AC-2"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_29", "CIS_18:chunk_51"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0005",
        "source_type": "core",
        "category": "access_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "Access recertification — rubber-stamp pattern and enforcement gaps",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Access rights shall be reviewed and certified by managers '
            'on a quarterly basis."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0006 ── Service account credential rotation (nuanced) ──────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Service account credentials shall be rotated every 90 days and "
            "stored in an approved secrets management solution."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.AA-05",
                "confidence": 0.88,
                "rationale": (
                    "PR.AA-05 requires access permissions and entitlements to be "
                    "managed. Service account credential rotation is a core "
                    "privileged access management practice."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG2",
                "category": "CIS 5.2",
                "confidence": 0.84,
                "rationale": (
                    "CIS 5.2 requires using unique passwords and rotating "
                    "credentials. The 90-day rotation requirement directly "
                    "implements CIS 5.2 for service accounts."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG2",
                "category": "CIS 5.4",
                "confidence": 0.78,
                "rationale": (
                    "CIS 5.4 restricts administrator privileges to dedicated "
                    "accounts. Service accounts with elevated privileges require "
                    "the same rotation governance as administrator accounts."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No service account inventory requirement. A rotation policy "
                "without a complete inventory is unenforceable — unknown "
                "service accounts cannot be rotated, and their existence "
                "may not be discovered until a breach occurs."
            ),
            (
                "No rotation testing requirement before cutover. Failed "
                "credential rotation breaks dependent services and pipelines, "
                "creating pressure to revert to the old credential — effectively "
                "canceling the rotation."
            ),
            (
                "'Approved secrets management solution' is undefined if no "
                "solution has been formally designated. Without a defined "
                "tool, credentials are stored inconsistently across teams."
            ),
            (
                "90-day rotation may be insufficient for highly privileged "
                "service accounts with broad system access. No differentiation "
                "by privilege level is specified."
            ),
            (
                "No monitoring requirement for accounts not meeting the "
                "90-day rotation threshold. Non-compliant accounts are only "
                "discovered during periodic audits rather than continuously."
            ),
        ],
        "remediation_suggestions": [
            (
                "Require a service account inventory as a prerequisite: all "
                "service accounts must be discovered, documented, and registered "
                "before the rotation policy is enforceable."
            ),
            (
                "Add a rotation testing requirement: credentials must be "
                "tested in a non-production environment before production "
                "rotation. A rotation runbook must exist for each service account."
            ),
            (
                "Formally designate the approved secrets management solution "
                "by name in policy. No alternatives are permitted without "
                "documented exception and CISO approval."
            ),
            (
                "Differentiate rotation frequency by privilege: standard "
                "service accounts 90 days, privileged service accounts 30-60 "
                "days, critical infrastructure accounts on event-triggered rotation."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Unrotated service account credentials — particularly for "
                "accounts not captured in inventory — provide persistent "
                "authenticated access if compromised, without expiry or detection."
            ),
            "likelihood": (
                "Moderate — service account compromise is a documented lateral "
                "movement technique. Long-lived credentials increase the exposure "
                "window significantly."
            ),
            "impact": (
                "High to Critical depending on service account privilege level. "
                "Service accounts frequently hold broad system access beyond "
                "what individual user accounts possess."
            ),
            "risk_owner_role": (
                "CISO or IAM program owner in coordination with IT Operations "
                "owning the secrets management platform."
            ),
            "acceptance_rationale_guidance": (
                "Document: which service accounts are excluded from 90-day "
                "rotation and why, what compensating monitoring is in place "
                "for excluded accounts, and a committed inventory completion "
                "timeline."
            ),
            "review_period": (
                "Quarterly review of rotation compliance metrics. "
                "Immediate reassessment if a service account credential "
                "is found to have been compromised."
            ),
            "compensating_controls_required": [
                "Continuous monitoring of service account authentication anomalies.",
                "Privileged session recording for service accounts with admin-level access.",
                "Automated alerting for service accounts exceeding the rotation threshold.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "cross_domain_inferences": [
            {
                "domain": "Secure Development",
                "description": (
                    "Service account credential rotation must coordinate with "
                    "CI/CD pipeline configuration. Credentials embedded in "
                    "pipeline scripts, container images, or deployment configs "
                    "that are not updated during rotation cause pipeline failures "
                    "and create pressure to revert — effectively negating the "
                    "rotation. This is a DevOps process gap, not an IAM gap."
                ),
                "frameworks": ["NIST CSF 2.0 DE.CM-09", "CIS 18 CIS 16.12"],
                "confidence": 0.68,
                "rationale": (
                    "Control text governs service account rotation but makes "
                    "no reference to dependent systems or deployment pipelines. "
                    "Service accounts are by definition used by automated "
                    "processes — rotation without pipeline coordination is "
                    "a documented failure mode in DevOps environments."
                ),
                "label": "moderate_confidence_inference",
            }
        ],
        "supplemental_references": [
            {
                "framework": "NIST 800-53 Rev 5",
                "control_id": "IA-5",
                "control_name": "Authenticator Management",
                "context_note": (
                    "Here is another way to look at this: IA-5(1) addresses "
                    "password-based authentication including rotation frequency, "
                    "minimum password age, and restrictions on reuse — providing "
                    "a complete credential management framework for service "
                    "account governance."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=IA-5"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_29", "CIS_18:chunk_37"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0006",
        "source_type": "core",
        "category": "access_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "Service account rotation — inventory and pipeline coordination gaps",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Service account credentials shall be rotated every 90 days and '
            'stored in an approved secrets management solution."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0007 ── Emergency break-glass accounts (tricky) ────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Emergency access accounts shall be maintained for use when "
            "normal administrative access is unavailable."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.AA-05",
                "confidence": 0.83,
                "rationale": (
                    "PR.AA-05 requires privileged access to be managed and "
                    "protected. Emergency accounts are privileged accounts "
                    "requiring the same governance rigor as standard admin accounts."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG2",
                "category": "CIS 5.4",
                "confidence": 0.78,
                "rationale": (
                    "CIS 5.4 restricts administrator privileges to dedicated "
                    "accounts. Emergency accounts are a specialized class of "
                    "administrator account requiring explicit governance."
                ),
            },
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.AA-01",
                "confidence": 0.72,
                "rationale": (
                    "PR.AA-01 requires identities and credentials to be managed. "
                    "Emergency account credential management — rotation, storage, "
                    "and access — is a core identity management requirement."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No defined criteria for when emergency access can be invoked. "
                "'Normal administrative access is unavailable' is subjective — "
                "without a definition, emergency accounts may be used for "
                "convenience rather than genuine emergencies."
            ),
            (
                "No alerting or monitoring when emergency accounts are used. "
                "Emergency account usage is a high-severity security event "
                "that should trigger immediate notification to the security team "
                "and leadership. This control passes audits while emergency "
                "account usage may go entirely undetected."
            ),
            (
                "No credential rotation requirement after emergency account use. "
                "A credential used in an emergency may have been exposed — "
                "post-use rotation is a fundamental security requirement not "
                "captured here."
            ),
            (
                "No dual-control or two-person integrity requirement. Emergency "
                "accounts with unchecked single-person access represent a high "
                "insider threat and error risk."
            ),
            (
                "No formal invocation approval process. Who can invoke emergency "
                "access, under what authority, and with what documentation "
                "is entirely undefined."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define emergency invocation criteria explicitly: specific "
                "system unavailability conditions, escalation path required "
                "before invocation, and maximum duration of emergency access."
            ),
            (
                "Implement real-time alerting: any emergency account authentication "
                "must trigger immediate notification to the CISO, security "
                "operations, and the account custodian. No exceptions."
            ),
            (
                "Require post-use credential rotation: emergency account passwords "
                "must be changed within 4 hours of session close. Credential "
                "is considered compromised until rotated."
            ),
            (
                "Implement dual-control: emergency account access requires "
                "simultaneous authorization from two named individuals — "
                "one to authenticate, one to witness and log."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Ungoverned emergency account usage — without invocation criteria, "
                "monitoring, or post-use rotation — creates an unmonitored "
                "privileged access path exploitable by insiders or attackers "
                "who have compromised the emergency credential."
            ),
            "likelihood": (
                "Moderate — emergency accounts are often the last hardened "
                "account in an IAM program and the first exploited when "
                "discovered by an attacker with internal access."
            ),
            "impact": (
                "Critical — emergency accounts typically hold the highest "
                "privilege level in the environment by design. Misuse enables "
                "complete system compromise."
            ),
            "risk_owner_role": (
                "CISO. Emergency account governance is a CISO-level "
                "responsibility given the privilege level involved."
            ),
            "acceptance_rationale_guidance": (
                "Document: current emergency account inventory, who holds "
                "credentials, what monitoring is in place, and a committed "
                "timeline to implementing dual-control and post-use rotation. "
                "Acceptance of emergency account risk without monitoring is "
                "not auditably defensible."
            ),
            "review_period": (
                "Semi-annual review. Any emergency account usage triggers "
                "an immediate out-of-cycle review."
            ),
            "compensating_controls_required": [
                "Sealed envelope or vault storage for emergency credentials with access logging.",
                "Manual check-in/check-out log maintained by security operations.",
                "Post-use incident report required for every emergency account invocation.",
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
                "control_id": "AC-2",
                "control_name": "Account Management",
                "context_note": (
                    "Here is another way to look at this: AC-2 includes "
                    "specific provisions for emergency and temporary accounts "
                    "including automatic expiration, usage monitoring, and "
                    "authorization requirements — providing the governance "
                    "framework this control entirely omits."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=AC-2"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_28", "CIS_18:chunk_36"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0007",
        "source_type": "core",
        "category": "access_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "Break-glass accounts — invocation criteria and post-use governance",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Emergency access accounts shall be maintained for use when '
            'normal administrative access is unavailable."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0008 ── VPN-only remote access (nuanced) ────────────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "All remote access to organizational networks shall occur through "
            "the organization's approved VPN solution."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.AA-03",
                "confidence": 0.84,
                "rationale": (
                    "PR.AA-03 requires users and services to be authenticated "
                    "for network access. VPN is the traditional mechanism "
                    "for enforcing authenticated remote network access."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG2",
                "category": "CIS 12.6",
                "confidence": 0.77,
                "rationale": (
                    "CIS 12.6 requires use of secure network management and "
                    "communication protocols. VPN with encryption satisfies "
                    "this requirement for remote access scenarios."
                ),
            },
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.IR-01",
                "confidence": 0.72,
                "rationale": (
                    "PR.IR-01 requires networks to be protected from unauthorized "
                    "logical access. VPN access control is a network protection "
                    "mechanism serving this requirement."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No split tunneling policy specified. Split tunneling routes "
                "only organizational traffic through the VPN while allowing "
                "direct internet access — creating an uncontrolled egress path "
                "that bypasses organizational security controls."
            ),
            (
                "No endpoint health verification before VPN connection is "
                "permitted. A compromised or non-compliant device can authenticate "
                "to the VPN and introduce malware into the organizational network."
            ),
            (
                "Cloud resources accessed directly bypass VPN entirely. "
                "SaaS applications, cloud consoles, and cloud-hosted systems "
                "are commonly accessed without VPN — this control creates "
                "false assurance for cloud-adjacent access paths."
            ),
            (
                "No logging or session monitoring requirement for VPN connections. "
                "Authenticated VPN sessions without logging are unauditable."
            ),
        ],
        "remediation_suggestions": [
            (
                "Explicitly prohibit split tunneling or document an approved "
                "exception process with CISO sign-off for any split tunneling "
                "configuration."
            ),
            (
                "Implement endpoint compliance checks as a VPN authentication "
                "prerequisite: patch level, EDR status, and disk encryption "
                "must be verified before network access is granted."
            ),
            (
                "Address cloud access explicitly: either route cloud access "
                "through VPN, implement a CASB/SSE solution, or document "
                "a separate control governing cloud resource remote access."
            ),
            (
                "Add VPN session logging requirement: all connections must "
                "be logged with user identity, source IP, connection duration, "
                "and accessed resources."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Ungoverned split tunneling and missing endpoint health checks "
                "allow compromised or non-compliant devices to access "
                "organizational networks while maintaining uncontrolled "
                "internet connectivity."
            ),
            "likelihood": (
                "Moderate — split tunneling and unverified endpoints are "
                "common in remote work configurations, particularly where "
                "VPN performance is prioritized over security posture."
            ),
            "impact": (
                "High — a compromised device on the organizational network "
                "via VPN presents as an authenticated insider, enabling "
                "lateral movement and data exfiltration."
            ),
            "risk_owner_role": (
                "CISO or Network Security program owner with authority "
                "over remote access architecture decisions."
            ),
            "acceptance_rationale_guidance": (
                "Document: which remote access scenarios are covered vs. excluded, "
                "what endpoint controls compensate for missing health checks, "
                "and a roadmap for zero trust architecture adoption if VPN "
                "is being maintained as a transitional control."
            ),
            "review_period": (
                "Annual review. Accelerate if cloud-first adoption increases "
                "the proportion of access occurring outside VPN."
            ),
            "compensating_controls_required": [
                "EDR deployed and verified active on all remote access devices.",
                "DNS filtering applied to all VPN-connected devices.",
                "VPN session anomaly monitoring for unusual access patterns.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "cross_domain_inferences": [
            {
                "domain": "Network Architecture",
                "description": (
                    "A VPN-only remote access control may conflict with or "
                    "be superseded by a zero trust network architecture "
                    "initiative. Organizations migrating to zero trust often "
                    "retire VPN as the access model — this control would need "
                    "to be updated or replaced during that transition, and "
                    "a gap exists if the transition is in progress but the "
                    "control has not been updated."
                ),
                "frameworks": ["NIST CSF 2.0 PR.IR-01", "CIS 18 CIS 12.2"],
                "confidence": 0.63,
                "rationale": (
                    "Control text anchors remote access governance to a specific "
                    "technology (VPN) rather than an outcome (authenticated, "
                    "monitored remote access). Technology-anchored controls "
                    "become compliance liabilities during architecture transitions."
                ),
                "label": "moderate_confidence_inference",
            }
        ],
        "supplemental_references": [
            {
                "framework": "NIST 800-53 Rev 5",
                "control_id": "AC-17",
                "control_name": "Remote Access",
                "context_note": (
                    "Here is another way to look at this: AC-17 requires "
                    "authorizing remote access prior to allowing connections, "
                    "monitoring and controlling remote access sessions, and "
                    "implementing cryptographic mechanisms — providing outcome-"
                    "based language that would remain valid across VPN and "
                    "zero trust architectures."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=AC-17"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_33", "CIS_18:chunk_89"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0008",
        "source_type": "core",
        "category": "access_management",
        "source_doc": "best_practice_20260515",
        "source_section": "VPN remote access — split tunneling and endpoint health gaps",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"All remote access to organizational networks shall occur through '
            "the organization's approved VPN solution.\""
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0009 ── Password complexity (tricky — evolving guidance) ───────────────
EXAMPLES.append((
    {
        "control_text": (
            "User passwords must meet minimum complexity requirements including "
            "at least 12 characters, one uppercase letter, one lowercase letter, "
            "one number, and one special character."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.AA-01",
                "confidence": 0.83,
                "rationale": (
                    "PR.AA-01 requires identities and credentials to be managed. "
                    "Password complexity requirements are a credential management "
                    "mechanism under this category."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG1",
                "category": "CIS 5.2",
                "confidence": 0.87,
                "rationale": (
                    "CIS 5.2 requires using unique passwords. Complexity "
                    "requirements are a mechanism for increasing password "
                    "uniqueness and resistance to guessing."
                ),
            },
        ],
        "gaps_identified": [
            (
                "NIST SP 800-63B (updated 2017, reaffirmed 2020) has moved "
                "away from complexity requirements toward length plus breached "
                "password checking. Complexity rules drive users toward "
                "predictable substitutions (P@ssw0rd1!) that meet requirements "
                "while remaining trivially guessable. Confidence: 0.68 — "
                "verify against your organization's compliance anchor before "
                "treating as a gap. If subject to PCI-DSS, note that PCI-DSS "
                "8.3.6 still references complexity requirements."
            ),
            (
                "No requirement to check passwords against known compromised "
                "credential lists. A password meeting all complexity rules "
                "may be in the HaveIBeenPwned database and actively used "
                "in credential stuffing attacks."
            ),
            (
                "No account lockout or throttling policy specified alongside "
                "complexity requirements. Complexity without lockout does not "
                "prevent brute-force or credential stuffing attacks."
            ),
            (
                "No password reuse restriction specified. Without a reuse "
                "prohibition, users cycle through a small set of compliant "
                "passwords, negating the intent of the rotation requirement."
            ),
        ],
        "remediation_suggestions": [
            (
                "Consider modernizing alignment with NIST 800-63B: prioritize "
                "minimum length (15+ characters) and check all passwords against "
                "known compromised credential lists at creation and change. "
                "Verify this aligns with your compliance obligations before "
                "removing complexity requirements."
            ),
            (
                "Add compromised credential screening: integrate with a "
                "breached password service at password creation and reset. "
                "Reject passwords found in known breach databases regardless "
                "of complexity."
            ),
            (
                "Define account lockout policy: maximum failed attempts before "
                "lockout, lockout duration, and unlock procedure must accompany "
                "any password policy."
            ),
            (
                "Add password reuse restriction: prohibit reuse of the previous "
                "10 passwords minimum to prevent cycling through a small "
                "compliant set."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Complexity-only requirements without compromised credential "
                "screening or lockout policy provide weaker protection than "
                "the control implies. Predictable compliant passwords remain "
                "vulnerable to credential stuffing."
            ),
            "likelihood": (
                "Moderate — credential stuffing attacks using breached "
                "password lists are automated and prevalent. Complexity "
                "requirements do not prevent reuse of previously breached passwords."
            ),
            "impact": (
                "High — compromised user credentials provide authenticated "
                "access indistinguishable from legitimate sessions."
            ),
            "risk_owner_role": (
                "CISO or Identity program owner. Compliance team should "
                "be consulted to verify which compliance frameworks govern "
                "the password policy requirements."
            ),
            "acceptance_rationale_guidance": (
                "Document: which compliance frameworks require complexity "
                "(PCI-DSS 8.3.6, organizational policy), what compensating "
                "controls address credential stuffing risk, and a timeline "
                "to evaluate NIST 800-63B alignment. If PCI-DSS is in scope, "
                "complexity requirements may be a compliance obligation "
                "superseding NIST guidance."
            ),
            "review_period": (
                "Annual review. Reassess when compliance framework requirements "
                "are updated — PCI-DSS v4.0 is actively evolving authentication "
                "requirements."
            ),
            "compensating_controls_required": [
                "Account lockout after maximum failed attempts (recommend 10 or fewer).",
                "MFA required for all accounts — reduces reliance on password strength alone.",
                "SIEM alerting for credential stuffing patterns (high-volume failed authentications).",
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
                "control_id": "IA-5",
                "control_name": "Authenticator Management",
                "context_note": (
                    "Here is another way to look at this: IA-5(1) addresses "
                    "password-based authentication requirements including minimum "
                    "length, complexity, and restrictions on reuse — and references "
                    "NIST SP 800-63B for current password guidance. Reviewing "
                    "IA-5(1) alongside 800-63B provides the complete current "
                    "federal guidance picture."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=IA-5"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_28", "CIS_18:chunk_37"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0009",
        "source_type": "core",
        "category": "access_management",
        "source_doc": "best_practice_20260515",
        "source_section": "Password complexity — evolving guidance tension with NIST 800-63B",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"User passwords must meet minimum complexity requirements including '
            "at least 12 characters, one uppercase letter, one lowercase letter, "
            'one number, and one special character."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0010 ── Just-in-time privileged access (nuanced) ───────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Privileged access shall be provisioned using just-in-time principles, "
            "with access granted only for the duration required to complete the task."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.AA-05",
                "confidence": 0.92,
                "rationale": (
                    "PR.AA-05 requires access permissions and entitlements to "
                    "be managed and enforced. Just-in-time access is an advanced "
                    "implementation of PR.AA-05 for privileged account management."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG2",
                "category": "CIS 5.4",
                "confidence": 0.87,
                "rationale": (
                    "CIS 5.4 restricts administrator privileges to dedicated "
                    "administrator accounts. JIT extends this by further "
                    "restricting the duration of privilege elevation."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG2",
                "category": "CIS 6.8",
                "confidence": 0.78,
                "rationale": (
                    "CIS 6.8 requires maintaining role-based access control. "
                    "JIT access is a time-bounded RBAC implementation requiring "
                    "the same governance rigor as persistent role assignments."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No maximum session duration defined. 'Duration required to "
                "complete the task' is subjective and unenforced without a "
                "hard time ceiling. Without a maximum, JIT sessions can persist "
                "indefinitely if not manually terminated."
            ),
            (
                "No approval workflow specified. Who can grant JIT access, "
                "under what authority, and with what documentation is undefined. "
                "Ad hoc JIT grants without approval become indistinguishable "
                "from standing access."
            ),
            (
                "No monitoring for JIT bypass via standing access. If standing "
                "privileged access was not revoked before JIT was implemented, "
                "the JIT control is being bypassed by the existing standing access."
            ),
            (
                "No emergency extension process. Tasks frequently exceed "
                "estimated duration — without a formal extension process, "
                "users work around JIT by requesting new grants or maintaining "
                "the session beyond its intended duration."
            ),
            (
                "No audit trail requirement for JIT session activities. "
                "The value of JIT is partially realized through session "
                "recording and activity logging — omitting this leaves "
                "JIT sessions unauditable."
            ),
        ],
        "remediation_suggestions": [
            (
                "Define maximum session durations by access type: standard "
                "privileged tasks 4 hours maximum, emergency access 8 hours "
                "maximum with mandatory extension approval."
            ),
            (
                "Implement a formal approval workflow: JIT grants require "
                "approval from a named authority, documented justification, "
                "and an estimated task duration before access is provisioned."
            ),
            (
                "Audit for standing access before declaring JIT compliance: "
                "any standing privileged access that was not revoked represents "
                "a bypass of the JIT control."
            ),
            (
                "Define an extension process: extensions require re-approval, "
                "updated justification, and are limited to one extension per "
                "original grant."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Undefined JIT session durations and missing approval workflows "
                "allow JIT to become functionally equivalent to standing access — "
                "eliminating the risk reduction benefit of JIT implementation."
            ),
            "likelihood": (
                "Moderate — JIT implementations without hard duration limits "
                "and approval workflows frequently devolve to informal standing "
                "access within one to two years of deployment."
            ),
            "impact": (
                "High — privileged access without time-bounding enables "
                "extended attacker dwell time if credentials are compromised "
                "during an open JIT session."
            ),
            "risk_owner_role": (
                "CISO or IAM program owner with authority over privileged "
                "access management platform configuration."
            ),
            "acceptance_rationale_guidance": (
                "Document: what maximum session durations are in place, "
                "what standing access was grandfathered and not revoked, "
                "and a committed timeline to full JIT coverage for all "
                "privileged accounts."
            ),
            "review_period": (
                "Quarterly review of JIT session metrics: average session "
                "duration, extension rates, and standing access inventory."
            ),
            "compensating_controls_required": [
                "Privileged session recording active for all JIT sessions.",
                "Automated session termination at maximum duration — no manual termination required.",
                "Monitoring for anomalous JIT grant patterns (high frequency, unusual hours).",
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
                "control_id": "AC-6",
                "control_name": "Least Privilege",
                "context_note": (
                    "Here is another way to look at this: AC-6(9) requires "
                    "logging the use of privileged functions — the audit trail "
                    "requirement that makes JIT implementations auditable. "
                    "AC-6(10) prohibits non-privileged users from executing "
                    "privileged functions — the standing access audit this "
                    "control requires."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=AC-6"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_29", "CIS_18:chunk_36"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0010",
        "source_type": "core",
        "category": "access_management",
        "source_doc": "best_practice_20260515",
        "source_section": "JIT privileged access — duration limits and approval workflow gaps",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Privileged access shall be provisioned using just-in-time principles, '
            'with access granted only for the duration required to complete the task."'
        ),
        "assistant_content": "populated by writer",
    },
))

# ── cs-0011 ── Shared accounts prohibition (nuanced) ──────────────────────────
EXAMPLES.append((
    {
        "control_text": (
            "Shared or generic accounts shall not be used for system access."
        ),
        "framework_mappings": [
            {
                "framework": "NIST CSF 2.0",
                "function": "PROTECT",
                "category": "PR.AA-02",
                "confidence": 0.89,
                "rationale": (
                    "PR.AA-02 requires identities to be proofed and bound to "
                    "credentials based on the context of interactions. Shared "
                    "accounts by definition cannot bind identity to action — "
                    "a direct violation of PR.AA-02 intent."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG1",
                "category": "CIS 5.1",
                "confidence": 0.82,
                "rationale": (
                    "CIS 5.1 requires establishing and maintaining an account "
                    "inventory. Shared accounts are commonly absent from "
                    "inventory and must be discovered before this control "
                    "can be enforced."
                ),
            },
            {
                "framework": "CIS 18",
                "function": "IG2",
                "category": "CIS 5.6",
                "confidence": 0.77,
                "rationale": (
                    "CIS 5.6 requires centralizing account management. "
                    "Shared accounts are frequently unmanaged by centralized "
                    "IAM systems and represent a gap in centralization coverage."
                ),
            },
        ],
        "gaps_identified": [
            (
                "No process for identifying existing shared accounts before "
                "the prohibition is enforced. 'Shall not be used' without a "
                "discovery and remediation process creates paper compliance — "
                "existing shared accounts continue in use undetected."
            ),
            (
                "No migration path or exception process for legacy systems "
                "that technically cannot support individual accounts. Without "
                "an exception process, teams with legacy system dependencies "
                "use shared accounts without documentation or compensating controls."
            ),
            (
                "Third-party and vendor shared accounts are not explicitly "
                "addressed. Vendors commonly receive shared credentials for "
                "system access — a significant audit and attribution gap."
            ),
            (
                "No timeline for remediation of discovered shared accounts. "
                "Discovery without a remediation deadline results in perpetual "
                "interim status."
            ),
            (
                "No monitoring for shared account usage. Without detection, "
                "the prohibition cannot be enforced and violations go undetected."
            ),
        ],
        "remediation_suggestions": [
            (
                "Conduct a shared account discovery scan as a prerequisite "
                "to enforcement. All discovered shared accounts must be "
                "inventoried with owner, system, and remediation plan before "
                "the prohibition is declared effective."
            ),
            (
                "Define an exception process: legacy systems unable to support "
                "individual accounts require CISO-approved documented exceptions "
                "with compensating controls — enhanced logging, session recording, "
                "and annual review."
            ),
            (
                "Explicitly include third-party and vendor accounts. Vendor "
                "shared access must be replaced with named individual accounts "
                "or documented exceptions with vendor-specific compensating controls."
            ),
            (
                "Set remediation SLAs: newly discovered shared accounts are "
                "remediated within 30 days or a documented exception is "
                "approved within the same timeframe."
            ),
        ],
        "risk_acceptance_criteria": {
            "risk_description": (
                "Shared accounts eliminate individual accountability for "
                "system actions. In the event of a security incident, "
                "attribution of specific actions to individuals is impossible, "
                "impeding forensic investigation and non-repudiation."
            ),
            "likelihood": (
                "High — shared accounts persist in most organizations with "
                "any legacy systems or vendor access requirements. Discovery "
                "routinely surfaces more shared accounts than anticipated."
            ),
            "impact": (
                "High — loss of attribution prevents effective incident "
                "response, insider threat investigation, and forensic analysis. "
                "Regulatory and audit consequences are significant."
            ),
            "risk_owner_role": (
                "CISO or IAM program owner. Legal and compliance must be "
                "informed given the non-repudiation implications."
            ),
            "acceptance_rationale_guidance": (
                "Document: each shared account by system and business justification, "
                "compensating controls in place (enhanced logging, session recording), "
                "and remediation timeline. Blanket acceptance of all shared accounts "
                "without individual justification is not auditably defensible."
            ),
            "review_period": (
                "Quarterly review of shared account inventory and remediation "
                "progress. Inventory should decrease each quarter."
            ),
            "compensating_controls_required": [
                "Session recording active on all systems with documented shared account exceptions.",
                "Enhanced logging capturing all actions taken under shared account credentials.",
                "Check-in/check-out process requiring individual identity assertion before shared account use.",
            ],
            "anchoring_standard": "NIST 800-30",
            "standard_reference": (
                "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/"
                "nistspecialpublication800-30r1.pdf"
            ),
        },
        "cross_domain_inferences": [
            {
                "domain": "Technology Infrastructure",
                "description": (
                    "Legacy systems incapable of supporting individual accounts "
                    "represent a Technology Infrastructure gap that blocks "
                    "compliance with this control. The shared account prohibition "
                    "cannot be fully enforced until legacy systems are modernized "
                    "or replaced — creating a dependency on infrastructure "
                    "roadmap decisions outside the IAM program's authority."
                ),
                "frameworks": ["NIST CSF 2.0 ID.AM-02", "CIS 18 CIS 2.1"],
                "confidence": 0.66,
                "rationale": (
                    "Control text prohibits shared accounts without acknowledging "
                    "technical constraints. The absence of an exception process "
                    "in the control language indicates the authors may not have "
                    "accounted for legacy system limitations — a common oversight "
                    "that produces undocumented compliance gaps."
                ),
                "label": "moderate_confidence_inference",
            }
        ],
        "supplemental_references": [
            {
                "framework": "NIST 800-53 Rev 5",
                "control_id": "AC-2",
                "control_name": "Account Management",
                "context_note": (
                    "Here is another way to look at this: AC-2 explicitly "
                    "addresses shared and group account restrictions, requires "
                    "justification for any shared accounts that are permitted, "
                    "and mandates enhanced monitoring for approved exceptions — "
                    "providing the governance framework for managing both "
                    "compliance and legacy system exceptions."
                ),
                "reference_url": (
                    "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/"
                    "version/SP_800_53_5_1_1/home?element=AC-2"
                ),
            }
        ],
        "citations": ["NIST_CSF_2.0:chunk_28", "CIS_18:chunk_35"],
        "analysis_mode": "standard",
    },
    {
        "example_id": "cs-0011",
        "source_type": "core",
        "category": "access_management",
        "source_doc": "SME_interview_20260515",
        "source_section": "Shared accounts — discovery gap and legacy system exception problem",
        "created_by": "human",
        "reviewed": True,
        "framework_version": "CSF 2.0 / CIS 18 v8",
        "created_date": "2026-05-15",
        "user_content": (
            "Analyze this security control statement and return a complete "
            "ControlAnalysis JSON response:\n\n"
            '"Shared or generic accounts shall not be used for system access."'
        ),
        "assistant_content": "populated by writer",
    },
))


# ── BATCH RUNNER ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\nControlSense — Writing batch_core_001_access_management")
    print(f"{'─' * 56}")
    success = 0
    for analysis_dict, metadata_dict in EXAMPLES:
        if validate_and_write(analysis_dict, metadata_dict):
            success += 1
    print(f"{'─' * 56}")
    print(f"Written: {success} / {len(EXAMPLES)}")
    print(f"\nRun python3 training/writer.py to verify total count.")
