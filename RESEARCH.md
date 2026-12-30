# What the literature already solves

[White paper](beyond-vulnerability-scanning.pdf) · [Case data](case/collections.json) · [Decision record](decision-record.md)

## Research question

What evidence lets a service owner defend a claim about every eligible deployment over a reporting interval, especially when one deployment replaces another without changing the population size?

## Review method

This targeted review compares 24 public sources selected through December 2026. Searches followed six related questions. What does a supplier exclusion mean? What can a scan miss? What causes a conclusion to expire? Which dependencies belong to a bank’s service? Can an earlier decision be reconstructed after late evidence? When do other people learn of a change?

Search terms included “VEX not affected justification”, “VEX reanalysis”, “bitemporal history”, “temporal database concepts valid time”, “continuous cloud certification duration”, “vulnerability risk prioritization white paper”, “reopen vulnerability decision configuration change”, and “bank operational resilience contingency dependency mapping”. Preference went to primary text with an identifiable section, a published method or a concrete example. Product landing pages, duplicated summaries and uncited market statistics were excluded.

Five white papers [6, 9–11, 19] are compared with specifications, technical guidance, a research deliverable, a preprint, legal texts, work on temporal data and sector publications. Vendor publications describe their own methods. The preprint is exploratory. The supervisory examples are jurisdiction-specific. The EU texts have different scopes from the sector examples. These sources carry different weights.

This is a purposive comparison. It does not establish market prevalence, prove novelty or show that a particular commercial tool lacks a feature. The banking case and all numbers in it were constructed to make one failure observable.

## What changes after reading the closest work?

| Existing work | What it already handles | Remaining decision in the case |
|---|---|---|
| VEX and SPDX [1–4, 23] | Reasons, scope, validity, withdrawal and reassessment | Which deployed instance can still inherit that reason? |
| Monitoring and patching [5–8, 17, 20] | Posture, sampling limits, check depth and regression | Did the replacement enter the service before its first observation? |
| Prioritisation and response [9–11, 19] | Work order, continuity, validation and accepted risk | Which positive or unresolved facts must survive an exception? |
| Reopening and aggregation [12–13] | Change triggers, resource roll-up and time in state | How long did the evidence gap last, and how long was it visible to the desk? |
| Banking operations [14–16, 18, 22] | Dependencies, contingency, inventory changes and supplier oversight | Who changes the earlier service statement, under what authority, and who receives the correction? |
| Temporal data [21, 24] | Effective time, recorded time and differences between observers | Did a recipient still have an outdated statement after the desk withdrew it? |

**The strongest challenge to this paper** comes from Brandefense [12], MEDINA [13] and HKMA [14]. Together they already motivate reopening a decision, aggregating evidence over time and including contingency paths. A proposal merely to expire a finding would add little. The time distinction also has a long history [21, 24]. This paper combines those ideas in a reproducible banking exercise. It traces the replacement through a desk and a recipient, then asks whether matching totals can conceal an obsolete statement at the point of use.

**How to challenge the example.** Supply independent, identity-bound evidence valid for R2 starting at minute 20. The reconstructed gap should disappear. Deliver it later and the desk history should still show a hold. Conversely, remove the independently maintained roster and the case cannot support a service-wide conclusion even with three clean observations. Both counterexamples are exercised in [the tests](case/test_replay.py).

## Annotated sources

The numbering matches the PDF. The comparison uses the relevant sections or accessible extracts, including indexed material for [1, 11, 12]. Publisher access to full documents may vary. Each entry separates what the source supports from the use proposed here.

### 01 · VEX working group

[Minimum Requirements for Vulnerability Exploitability eXchange (VEX)](https://www.cisa.gov/sites/default/files/2023-04/minimum-requirements-for-vex-508c.pdf#page=10) · 2023 · §§2.4–2.7, especially p. 10

A product-level not_affected statement needs a justification or an explanatory impact statement. Fixed is a different status.

**Application.** Bind the reason to the exact deployed variant. Keep the supplier statement intact when the local service changes.

### 02 · SPDX

[SPDX 3.0.1 · VexNotAffectedVulnAssessmentRelationship](https://spdx.github.io/spdx-spec/v3.0.1/model/Security/Classes/VexNotAffectedVulnAssessmentRelationship/) · 3.0.1 · Description and All properties

The relationship can carry start and end times as well as publication, modification and withdrawal information.

**Application.** A valid relationship may still describe yesterday’s deployment. Check membership before reusing it.

### 03 · FIRST

[Consolidated SBOM and CSAF/VEX Operational Framework](https://www.first.org/standards/frameworks/psirts/Consolidated-SBOM-VEX-Operational-Framework.pdf#page=24) · 2023 · v1.0, §§3.2.4–3.2.5

A changed assessment can require reanalysis even when a software bill of materials stays the same.

**Application.** The reverse also matters. A service can change while the supplier’s analysis stands.

### 04 · N. B. Narayanan Nair

[Not Affected, Says Who?](https://arxiv.org/abs/2612.06042v2) · 2026 · arXiv 2612.06042v2, abstract and research questions

This preprint examines the explanations, verifiability and stability of supplier VEX claims across three Linux distributions.

**Application.** It studies supplier artefacts. Its population cannot estimate the error rate of decisions at banks.

### 05 · NIST

[Guide to Enterprise Patch Management Planning](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-40r4.pdf#page=14) · 2022 · SP 800-40 Rev. 4, §§2.3.3–2.3.4

Verify that a patch took effect and monitor whether it remains installed. A return to an older version matters.

**Application.** Record a verified fix distinctly. A replacement must establish its own state.

### 06 · NIST

[Transitioning to the Security Content Automation Protocol (SCAP) Version 2](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.09102018.pdf#page=5) · 2018 · Cybersecurity White Paper, §2, p. 2

Periodic endpoint observations can miss intervening changes. The paper discusses stale posture information.

**Application.** Report the part of the service interval for which the necessary evidence is missing.

### 07 · Tenable

[Vulnerability Management Security Best Practices Guide](https://docs.tenable.com/vulnerability-management/best-practices/security/Content/PDF/Tenable_Vulnerability_Management_Security_Best_Practices_Guide.pdf#page=15) · Vulnerability Management KPIs · PDF p. 15

Asset coverage, check coverage and authentication depth are separate measures.

**Application.** Test whether this check covered the right members. A high percentage on each separate measure cannot answer that.

### 08 · Amazon Web Services

[Amazon Inspector · Configuring the Amazon ECR re-scan duration](https://docs.aws.amazon.com/inspector/latest/user/scanning_resources_configure_duration_setting_ecr.html) · User guide · Opening paragraphs on monitoring expiry

When image monitoring expires, Inspector schedules the associated findings for closure.

**Application.** Store a closure reason. This specific lifecycle behaviour gives no evidence that the software was repaired.

### 09 · Balbix

[Essential Guide to Prioritized Patching](https://www.balbix.com/app/uploads/Essential-Guide-to-Prioritized-Patching.pdf#page=7) · 2019 · PDF p. 7

The white paper connects patch rollout, compatibility testing and disruption to high-availability services.

**Application.** An operational delay changes the response plan. Record technical applicability separately.

### 10 · Qualys

[How to Shift from Managing Vulnerabilities to Business-focused Risk Reduction](https://cdn2.qualys.com/docs/mktg/whitepapers/how-to-shift-from-managing-vulnerabilities-to-business-focused-risk-reduction.pdf#page=12) · 2025 · Step 2 and asset criticality, pp. 12–17

This white paper uses inventory, threat context and business impact to prioritise remediation.

**Application.** A ranking helps order work. It cannot establish that a particular standby is covered.

### 11 · Qualys

[TruConfirm · Technical white paper](https://assets.qualys.com/asset/4f023779-b761-47df-89d2-2f59ec4fa400/TruConfirm-Technical-WhitePaper-10-8-26.pdf#page=13) · Risk scoring methodology · p. 13

The published scoring method retains severity after a resisted test and for inconclusive results.

**Application.** A protective control can change. Preserve its assumptions separately from component applicability.

### 12 · Brandefense

[Don’t Wait for the Next Vulnerability to Get a Name](https://brandefense.io/wp-content/uploads/2026/10/brandefense-ciso-decision-guide.pdf#page=13) · CISO Decision Guide · p. 13

The guide explicitly links a scoped justification to reopening when configuration, components or data sources change.

**Application.** An important precedent. Add the identities before and after a replacement, plus the delay before an owner learned of it.

### 13 · MEDINA consortium

[Cloud security certification management and evaluation](https://medina-project.eu/wp-content/uploads/2023/05/MEDINA_D4.3_Tools_and_Techniques_for_the_Management_and_Evaluation_of_Cloud_Security_Certifications-v3_v1.0.pdf#page=48) · 2023 · D4.3 v3, §§5.1.1.2–3, pp. 48–49

The project aggregates resource assessments, treats undefined results as noncompliant and records time in each state.

**Application.** For a specific vulnerability, keep an evidence gap distinct from affirmative evidence of exposure.

### 14 · Hong Kong Monetary Authority

[Good practices for mapping interdependencies and scenario testing](https://brdr.hkma.gov.hk/eng/doc-ldg/docId/getPdf/20250203-3-EN/20250203-3-EN.pdf#page=3) · 2025 · pp. 1–3, especially items 5 and 6

Observed banking practices include triggers to update maps and views of both normal and contingency paths.

**Application.** Use the recovery map to ask which members can serve now. The report describes practices in its own jurisdiction.

### 15 · FS-ISAC

[Fundamentals of Operational Resilience](https://www.fsisac.com/hubfs/Knowledge/FSISAC_FundamentalsOfOperationalResilience.pdf#page=3) · 2023 · pp. 3–4

Critical operations, inventories, dependencies and exercises inform resilience planning.

**Application.** Bring the operations owner into the scope decision before a security team proposes a conclusion.

### 16 · European Union

[Regulation (EU) 2022/2554 · Digital Operational Resilience Act](https://eur-lex.europa.eu/eli/reg/2022/2554/oj/eng) · Article 8 · paragraphs 1, 4 and 6

Article 8 addresses identification, mapping of assets and interdependencies, and inventory updates for entities in scope.

**Application.** The model, cutoffs and labels here are design proposals. Article 8 does not prescribe this calculation.

### 17 · NIST NCCoE

[IT Asset Management for the Financial Services Sector](https://www.nccoe.nist.gov/sites/default/files/library/sp1800/fs-itam-nist-sp1800-5b.pdf#page=9) · 2018 · SP 1800-5B, pp. 1–3

This reference implementation covers asset discovery and monitoring of asset state.

**Application.** Discovery is an input to the roster. Recovery eligibility also needs an authoritative operating record.

### 18 · FS-ISAC

[AI-Enabled Vulnerability Detection & Remediation Perspectives on Third Parties](https://www.fsisac.com/knowledge/ai/ai-enabled-vulnerability-detection-remediation-perspectives-on-third-parties) · Sector risk advisory · Questions and Response Guidance for Third Parties

The advisory proposes questions about third-party readiness, validation and governance.

**Application.** Ask for evidence tied to the tenant and deployment. The advisory does not establish that an AI assistant saves analyst time.

### 19 · P. Donegan, HardenStance

[The Fundamentals of Cyber Risk Management](https://www.cyberthreatalliance.org/wp-content/uploads/2024/02/The-Fundamentals-of-Cyber-Risk-Management-FINAL-13-2-24.pdf#page=5) · 2024 · Sponsored white paper, PDF p. 5, figure 4

The paper separates technical measures from choices about accepting or transferring risk.

**Application.** A risk acceptance can authorise delay. Leave evidence of an affected deployment visible.

### 20 · NCSC Netherlands / TNO

[Software Bill of Materials (SBOM) · What, why and how?](https://www.ncsc.nl/binaries/ncsc/documenten/publicaties/2025/november/03/software-bill-of-materials-sbom-what-why-and-how/123TNOdv_SBOM-EN_V3.pdf#page=24) · Starter guide · part 3, PDF p. 24

Keeping component records current as software changes is a separate task from managing the collection of records.

**Application.** Make a deployment change invalidate a stale component link even if its service name stays the same.

### 21 · M. Fowler

[Bitemporal History](https://martinfowler.com/articles/bitemporal-history.html) · 2021 · The Two Dimensions and Perspectives for Record Time

An event can take effect before it is recorded. Different parties can learn about it at different times.

**Application.** Use one effective history and separate desk and channel histories. The timing distinction is established prior work.

### 22 · European Commission

[Delegated Regulation (EU) 2024/1774](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02024R1774-20240625) · 2024 · Arts. 4(2)(b), 10(2) and 25(2)(b)–(c)

The provisions address asset records, vulnerability management and continuity testing for entities in scope.

**Application.** Use these provisions to pose questions about evidence and switchovers. The replay and its timing assumptions are independent design choices. Check the applicable legal regime for the entity.

### 23 · OpenVEX

[OpenVEX Specification](https://github.com/openvex/spec/blob/main/OPENVEX-SPEC.md#statement-fields) · v0.2.0 · Statement Fields, Timestamps and Inheritance Flow

A statement may inherit the issue time of its document. That time does not establish local receipt.

**Application.** Preserve the source timestamp. Record the local receipt, deployment change, approval and delivery as distinct events.

### 24 · C. S. Jensen and C. E. Dyreson, eds.

[The Consensus Glossary of Temporal Database Concepts](https://homes.cs.aau.dk/~csj/Papers/Files/1998_jensenCGTDC.pdf#page=4) · 1998 · §§3.1–3.2, pp. 370–371

Valid time and transaction time describe different dimensions of a fact’s history.

**Application.** The case adapts the distinction. Availability to the desk is its own event and can differ from a database write.
