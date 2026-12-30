# Beyond vulnerability scanning

**When can a bank say a service is unaffected?**

A decision method for live and recovery systems · @Pavankumarhaveli

## The count stayed at three

A payments service changes its standby. The team still has three clean assessments for three eligible deployments. Only two assessments belong to systems that can now process payments. Should the service owner send the all-clear?

<!-- comparison -->

### The decision

Withhold the service-wide statement. Keep the two supported assessments, identify the replacement and ask the recovery team for evidence tied to its running build. If a statement has already gone out, correct its scope and tell the people who relied on it.

A scan answers a question about the systems and checks it reached. A service owner makes a wider claim when they include every deployment that could take over. That claim depends on an accurate list of members and a reason that applies to each one.

### What the example reveals

In a fictional hour of direct debit processing, the available records support 40 minutes after reconstruction. The operations desk would have counted 43 minutes using information as it arrived. The three-minute difference conceals two errors in opposite directions. The desk continued for five minutes after a change and waited two more minutes for evidence to reach it.

> A supported decision at the end of the hour cannot establish continuous coverage. In this case, 20 minutes remain unresolved. The gap measures missing assurance. It tells us nothing about whether anyone exploited a vulnerability.

## What existing guidance already settles

An expiry field alone would add little. Existing work covers supplier explanations, changes in evidence, continuous evaluation and recovery paths. The problem appears when a bank combines those practices to answer one question about one service.

### A product statement has boundaries

Vulnerability Exploitability eXchange (VEX) distinguishes a justified product exclusion from a fix [1]. SPDX can represent validity dates and withdrawal [2]. FIRST describes reassessment when vulnerability information changes [3]. A supplier study also examines how readily outsiders can verify these explanations [4]. A bank still has to show that the deployed variant matches the one described.

### Monitoring and prioritisation serve different decisions

NIST describes both the limits of periodic sampling and the need to verify fixes [5, 6]. Tenable distinguishes scan depth from coverage [7]. Amazon Inspector provides a concrete warning. Expiry of image monitoring can lead to findings closing [8]. A closure reason matters as much as the status.

Balbix and Qualys connect remediation to service disruption, asset importance and technical validation [9–11]. Those factors help order work. A decision to defer remediation leaves the underlying software state unchanged [19].

### The closest precedents

Brandefense explicitly describes reopening a scoped determination [12]. MEDINA tracks time in aggregated assessment states [13]. Banking guidance brings contingency paths into scope [14, 15]. EU law addresses asset mapping and inventory updates [16].

> This paper combines those ideas in a test anyone can repeat. Swap one eligible member, preserve the count and reconstruct both the evidence gap and the delay in recognising it. The review found no basis for claiming that expiry or reopening is new.

## What earns an exclusion?

Write down the condition first. In this case, the fictional vulnerability F-17 requires an optional parser. The claim concerns the presence of that parser on deployments eligible to process direct debits. It says nothing about other weaknesses, past compromise or the availability of the service.

### Three checks before release

| Check | What the reviewer must establish |
| --- | --- |
| Membership | Operations identifies all eligible live and recovery deployments. Reconcile the list with routing and deployment records. An empty, stale or disputed list cannot support release. |
| Identity | Match each record to the service, vulnerability, deployment identity, immutable build and relevant configuration. A reused hostname or a matching product family is insufficient. |
| Reason and time | Require a verified reason for exclusion, valid for the interval claimed. Check the source, collection method, coverage, expiry and any contradictory observations. |

For a given instant, begin with the eligible population. Remove each member with a valid, uncontradicted exclusion. The decision is supportable only when nothing remains and the population itself is credible. A reviewer still has to authorise the statement.

### How a statement ends

End the affected part of the claim at the earliest relevant change, evidence expiry, loss of the feed or withdrawal of a premise. Recheck any inherited evidence against the new membership. Preserve the old record with its original validity and receipt times.

> To cover a period, repeat the test at every change boundary and account for the intervals between them. Two clean snapshots cannot establish what happened between observations without a trusted history of changes.

## A standby enters the service

The fictional collections service has two live workers, A and B. Recovery operations can promote one warm standby without a further eligibility decision. That makes the standby part of the service today, even when it handles no traffic.

<!-- swap -->

### The evidence that matters

At minute 0, records E1 to E3 tie the deployed images to complete component lists. The optional parser is absent. A sealed loader prevents runtime additions. The case assumes independently verified image identity, loader policy and continuous records of relevant changes. A software bill of materials alone would leave these assumptions open [17, 20].

At minute 20, R2 replaces R1. The asset name shown to the business and the number of systems stay constant. The old result for R1 is accurate for its original subject. It gives the team no basis to clear R2, which runs build 8 under configuration c2.

### The practical intervention

Publish the replacement event when eligibility changes. Include the outgoing and incoming deployment identities and effective time. Hold the service statement pending the new evidence. Keep emergency recovery available under the bank’s continuity procedures.

> Ask the recovery lead which system would receive traffic if both live workers stopped now. Compare that answer with the identities behind the latest assessment.

## One hour, two histories

The first timeline uses all records available after the exercise. The second uses only records the desk had received by each minute. Both use the same decision rule. All intervals include their start and exclude their end.

<!-- timeline -->

| Minute | Event and consequence |
| --- | --- |
| 20 | R2 becomes eligible. The reconstructed record loses support immediately. |
| 25 | Operations receives the change. The desk withdraws the previous statement, corrects it from minute 20 and requests evidence for R2. |
| 40 | Record E4 begins to support exclusion for R2. Its coverage starts here. It contains no evidence about minutes 20 through 39. |
| 42 | E4 reaches the desk. A reviewer can now issue a new statement. The reporting history retains the earlier gap. |

The record supports 20 + 20 = 40 minutes. The desk counted 25 + 18 = 43. Five minutes of overstatement and two minutes of delayed resumption yield a net difference of three. Reporting only the net difference hides both control problems.

> Keep the correction separate from the original decision. Evidence received at minute 42 may establish a fact at minute 40. It cannot give an approver at minute 40 knowledge they did not have.

## What would change the answer?

A conclusion should move when the evidence changes. The table varies one assumption at a time. The examples test the boundaries of the decision and identify the person who should act.

| Changed fact | Decision and next action |
| --- | --- |
| R2 is unassessed | Hold the service-wide claim. Operations obtains an identity-bound record for R2. Preserve valid evidence for A and B. |
| A is affected and R2 is unknown | Report the confirmed affected member and the unresolved member together. The vulnerability lead starts response on A without waiting for R2. |
| Two sources disagree on R2 | Escalate the conflict. Retain the positive observation until an analyst resolves the identity, timing and source quality. Duplicate clean results cannot outvote it. |
| R2 received a fix | Verify the fix and record the time it took effect. Report a combination of fixed and excluded members. Never rewrite the earlier history as unaffected. |
| The roster feed fails | Suspend the service statement even if all visible members have evidence. Operations reconciles the missing period before extending the claim. |
| Evidence arrives late | A verified record spanning minutes 20 to 60 can close the historical gap. It cannot change when the desk received that record. |

### A test that can disprove the example

Change the effective start of E4 from minute 40 to minute 20, while keeping receipt at 42. If independent evidence genuinely spans that period, reconstructed support rises from 40 to 60 minutes. The desk still counts 43. The replay includes this counterexample.

> “Unknown” is a reason to seek evidence. “Affected” is a reason to act on positive evidence. A single service label should never hide the outstanding work behind either one.

## How to correct an issued decision

A service statement may already have reached an incident lead, risk committee or customer support team. Changing the dashboard alone leaves those readers with an obsolete conclusion. Give each decision an identifier and record who received it.

### Worked decision record  /  DD-017

| Field | Entry at minute 25 |
| --- | --- |
| Scope | F-17 on direct debit collections. Eligible members A, B and R2. Recovery change CH-02 took effect at minute 20. |
| Decision | Suspend DD-017. E1 and E2 still support A and B. E3 covers retired R1. R2 has no matching assessment. |
| Action owner | Recovery lead to obtain the image identity, component record and loader policy for R2 by minute 45. Escalate unresolved evidence to the duty manager then. |
| Authority | Exposure analyst checks the evidence. Service owner authorises revised wording and informs the original recipients. The deadline is illustrative. |

### Correction to send at minute 25

> “Please withdraw the earlier F-17 conclusion for collections from minute 20. We have verified the two live workers. The replacement standby is under review. We will update you by minute 45, or sooner if evidence arrives.”

### Replacement at minute 42

Issue DD-018 referencing DD-017. Name the eligible set and E4. State that the current evidence supports all three members from minute 40, subject to change or expiry at minute 60. Preserve the gap from 20 to 40. Log the actual approval time and delivery to each recipient.

## When a supplier runs the service

Consider a second, fictional case. A bank uses a managed document service. The provider says its standard release excludes F-17. The bank knows its tenant and region, but the provider can move processing to a recovery region on a different release.

### Decide at the boundary the bank can verify

Ask the provider for a dated statement that covers the tenant, both processing paths, the condition, relevant configurations and the treatment of emergency moves. Ask what triggers a correction and who will receive it [18]. The bank may accept evidence about a managed service under its supplier assurance policy without obtaining individual host identities.

If the response covers only the primary region, record that narrower assurance. Keep recovery unresolved and assign a supplier relationship owner to obtain the missing scope. A decision to continue service under an exception belongs in a separate risk record.

### Where an AI assistant could help

| Task | Evidence and control |
| --- | --- |
| Extract | Propose tenant, release, region, dates and quoted source locations from an approved supplier document. Leave absent fields empty. |
| Compare | Highlight that the recovery region in the service map is missing from the statement. A reviewer verifies the original passage and the map. |
| Decide | A named person accepts or rejects the source. Deterministic checks apply the scope and validity rules. Only the authorised owner releases the claim. |

> Evaluate the assistant on missing qualifiers, incorrect citations and reviewer time against manual review. Use approved data handling and treat supplier text as untrusted input. This paper reports no measured AI benefit.

## A pilot with a stopping rule

Begin with one service, one condition and a recovery exercise the bank already plans to run. Keep the proposed decisions separate from production approvals. The first question is whether the bank can reconstruct who was eligible at each change.

### Run a controlled exercise

1. Operations exports the eligible population and a change history. A second reviewer reconstructs it independently using deployment, routing and recovery records.
2. The service owner records the current decision process before seeing the proposed result. Exercise a one-for-one replacement, a delayed update and a missing feed.
3. Compare the two decisions with the independent reconstruction. Investigate every interval of disagreement, including any delay introduced by the new checks.

| Measure | How to report it |
| --- | --- |
| Unsupported minutes | Time the desk supported a claim that the reconstruction could not substantiate. Five minutes in the example. |
| Delayed resumption | Time evidence covered the service while the desk still held the decision. Two minutes in the example. |
| Unknown scope | Time without a credible population. Show separately and exclude from any claim of verified coverage. |
| Operating cost | Reviewer minutes, evidence requests and corrections per decision. Compare like-for-like cases and record false holds. |

### When to stop

Do not automate release if an unobserved path can enter service, a correction cannot reach the original audience or the independent history is incomplete. Fix the missing control first. If a change is absent from both sources, even a perfect replay can give the wrong answer.

> The case demonstrates a failure that can occur. It cannot estimate how often it occurs in banks, what losses it causes or the return on implementing this method.

---

[All 20 sources and review method](RESEARCH.md) · [Decision record](decision-record.md) · [Reproduce the example](case/replay.py)

Independent analysis using fictional examples. This paper proposes a method for evaluation. No institution has endorsed it. It provides no legal or regulatory assurance.
