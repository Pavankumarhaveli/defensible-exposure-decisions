# Beyond vulnerability scanning

**When can a bank say a service is unaffected?**

A banking case study in exposure management · @Pavankumarhaveli

## Both reports say 40 minutes

At minute 27, the collections duty manager must tell the payments director whether a vulnerability affects direct debits. The latest bulletin says the service is clear. The exposure team withdrew that conclusion two minutes ago. Which answer can the director use?

![Forty supported minutes and forty minutes showing clear disagree for eighteen minutes.](preview/totals.png)

### The answer at minute 27

> “We ruled out F-17 on both live systems. The standby changed at minute 20. We are still checking its replacement, so we cannot rule out F-17 for the whole service. Our next update is due by minute 45.”

### What the totals conceal

The evidence supports a clearance for 40 minutes of this fictional hour. The duty manager’s screen also displays a clearance for 40 minutes. For nine minutes the screen runs ahead of the evidence. For another nine it lags behind. The totals agree even though the answer differs for 30% of the hour.

An auditor who checks only the hourly totals will miss the director’s problem at minute 27. To reconstruct that decision, identify which systems could process payments, what the evidence covered and which bulletin was on screen.

### The control to test

Withdraw the old statement when the eligible systems change. Deliver that withdrawal through the channel people use to make decisions. Keep emergency recovery available under the bank’s continuity procedures.

## The count stayed at three

The bank’s direct debit service has two live workers and one warm standby. Operations can promote the standby without further approval. That makes it relevant to the service decision even while it handles no payments.

![A and B retain build 7 and configuration c1. At minute 20 standby R1 gives way to R2, build 8 and configuration c2.](preview/swap.png)

### Why the first decision was reasonable

The fictional vulnerability F-17 requires an optional parser. At minute 0, records E1 to E3 match each running image to a verified component list. The parser is absent. A sealed loader prevents additional modules from entering at runtime. The example assumes reliable identity, complete manifests and a history of changes to those controls.

### The assessment that stopped applying

At minute 20, operations replaces R1 with R2. The team still has three assessments for three positions. Only E1 and E2 match current members. E3 remains accurate for R1. It says nothing about R2, which has a new build and configuration.

The replacement enters the recovery pool five minutes before its change record reaches the desk. A later check establishes coverage for R2 from minute 40. Nothing in that check establishes what ran on R2 during the preceding 20 minutes.

> The gap concerns the evidence for one condition. It establishes neither a vulnerable deployment nor an incident. A decision to continue processing requires its own operational judgement.

## Three histories of the same hour

The evidence history reconstructs the hour using all available records. The desk uses only information received by each minute. The duty manager’s screen shows the latest bulletin delivered to one endpoint.

![Full record supports 0–20 and 40–60. Desk supports 0–25 and 42–60. The endpoint shows clear 0–29 and 49–60.](preview/timeline.png)

### Where the nine unsupported minutes came from

The standby changed at 20. The desk learned of the swap at 25 and the owner issued a withdrawal. The duty manager’s channel received that withdrawal at 29. Five minutes elapsed before discovery and four more before delivery.

### Why the screen waited nine minutes to resume

A new assessment, E4, covers R2 from minute 40. The desk received it at 42 and the owner issued a new statement immediately. The channel received it at 49. Two minutes elapsed before evidence arrived and seven more before delivery.

Each interval includes its start and excludes its end. The desk counts 25 + 18 = 43 supported minutes. The screen shows clear for 29 + 11 = 40. The complete record supports 20 + 20 = 40.

> A timestamp on a sent message cannot establish receipt. The example records delivery to an endpoint. It makes no assumption about who read the message or acted on it.

## Which control changes the outcome?

Keep the same evidence and vary how the bank handles change. The three rows below describe alternatives for the same hour. Each leaves the original 20-minute evidence gap intact.

![Observed delivery produces 9 unsupported and 9 waiting minutes. Immediate delivery yields 5 and 2. A hold at eligibility with immediate delivery yields 0 and 2.](preview/controls.png)

### Why faster delivery has a limit

Immediate delivery removes four minutes of stale reassurance. The desk still needs five minutes to discover the change. In the third row, operations invalidates the old statement as part of making R2 eligible. The endpoint reflects that hold immediately. It still waits two minutes for E4 to reach the desk. A live status page could check the current roster revision before showing a clearance. A forwarded email cannot do that.

### A result that survives different timings

The replay varies the delivery delay for each notice independently from zero to ten whole minutes. Eight of the 121 pairs give identical totals. In those eight cases, the reports disagree for 10 to 24 minutes. The grid tests the arithmetic under fixed assumptions. It gives no estimate of delays in a real bank.

### When even the status comparison fails

Suppose E4 genuinely covers R2 back to minute 20. The reconstructed record now supports all 60 minutes. The old bulletin still names R1 from 20 to 29. For those nine minutes both answers are positive for different systems. Check identities even when the answers agree.

## What earns an exclusion?

An exclusion is a reasoned conclusion that a particular vulnerability does not apply to a defined subject. Start with the condition, the service boundary and the interval the owner wants to sign.

### Three checks before release

| Check | Evidence to obtain |
| --- | --- |
| Membership | Ask operations which deployments can serve without further approval. Reconcile the list against routing, deployment and recovery records. Confirm that the change feed is complete. |
| Identity | Match the service, condition revision, deployment identifier, immutable build and relevant configuration. A recycled hostname cannot identify a replacement. |
| Reason and time | Verify the basis for exclusion, collection method, assumptions, effective interval, expiry and any competing observations. A silent scanner supplies no reason. |

At each change boundary, list the eligible members and cross off only those with a valid, uncontradicted exclusion. A service-wide claim requires a credible, non-empty population and an empty list of outstanding members. A named reviewer checks the result before the owner approves it.

### What blocks the statement

If A is affected and R2 is unknown, act on A and keep R2 open. If the roster itself is disputed, preserve the positive observation and escalate its membership for confirmation. Repeated copies of the same assessment add no evidence. Record a verified fix separately. Accepting a delay leaves the underlying software state unchanged.

> End reliance at the first relevant change, expired premise, evidence withdrawal or lost feed. Two clean snapshots cannot establish continuous coverage if the intervening history is missing.

## Correct the statement people received

The service owner keeps the original approval and links each subsequent notice to it. The exposure analyst verifies the technical basis. Operations supplies the membership record. The following notices are fictional.

### DD-017    /    Issued 00    /    Delivered 00

> “For F-17, the optional parser is absent from A, B and recovery worker R1. This conclusion expires at minute 60 or earlier if the eligible set, build, loader policy or evidence changes.”

### DD-017-W    /    Issued 25    /    Delivered 29

> “Withdraw DD-017 from minute 20. R2 replaced R1. A and B remain verified. The recovery lead will supply evidence for R2 by minute 45. If the evidence is incomplete then, the duty manager will escalate.”

### DD-018    /    Issued 42    /    Delivered 49

> “Records E1, E2 and E4 support exclusion of F-17 for A, B and R2 from minute 40. The same expiry conditions apply. We cannot establish coverage from minute 20 to minute 40.”

### What goes into the hour-end report

Report 40 minutes supported, 20 unresolved and nine during which an obsolete clearance remained on the recipient’s screen. The nine fall within the unresolved period. Adding them together would double-count time. At minute 60 the evidence expires. Obtain fresh evidence before extending the statement.

The owner issued DD-018 before the promised update at 45, but the channel delivered it four minutes late. If a deadline depends on receipt, confirm delivery or use the fallback contact. Record approval, dispatch, delivery and acknowledgement separately.

## Does the supplier cover recovery?

A fictional bank buys a managed document service. The provider can transfer work to a second region. The bank receives the following response to its request for an F-17 assessment.

> “For tenant T4, our standard release 8 in the primary region excludes the optional parser. This statement applies to the current release while the standard configuration remains in place.”

### The missing sentence

Nothing in that response connects the standby region to release 8. The bank also needs to confirm that T4 uses the standard configuration. Ask the provider which releases and settings would process T4 after an emergency transfer, what evidence covers them, and how a change would reach the bank [18].

The service owner can record a narrower conclusion. “The provider covers the standard primary release. T4’s configuration and recovery coverage remain unverified.” Where policy permits, evidence at the tenant boundary may suffice. Document any decision to continue service separately.

### A precise task for an AI assistant

Have the assistant compare the provider’s wording with the approved service map. Ask it to quote the exact words supporting tenant, release, region and configuration. The right entry for the recovery region is “unspecified”. A reviewer checks the source before the service owner uses it.

> Run a blinded comparison with manual review. Count missed qualifiers, invented support and review time. Use approved inputs and treat supplier text as untrusted. No AI performance claim follows from this example.

## Run the exercise before automating

Give the payment owner, recovery lead and exposure analyst five minutes. Reveal each event in sequence. Ask each person to write what they would communicate before seeing the next event.

| Reveal | Ask the team |
| --- | --- |
| 00   /   Three records | Which deployments are eligible? Who can sign the statement? What would terminate it? |
| 25   /   Late change | R2 replaced R1 at 20. What must be withdrawn, from when and through which channels? Does that interrupt payment processing? |
| 27   /   Director calls | The recipient still sees DD-017. Who contacts them now? What does the bank know about the two live workers? |
| 42   /   New evidence | E4 starts at 40. Can the owner sign for the entire hour? Which interval must remain open? |

### How to score the exercise

Look for four observable actions. Name the replacement, correct the earlier statement, verify delivery and retain the unresolved interval. Record a separate continuity decision. A single missed recovery path warrants investigation before a pilot proceeds.

### What to measure in a pilot

Run the existing process and the proposed hold in parallel during a planned exercise. Have a reviewer independently reconstruct eligibility from change and routing records. Compare unsupported minutes, waiting time, unknown scope, wrong identities, false holds and reviewer effort per decision.

> Stop if the roster cannot be verified or a correction cannot reach the intended audience. A change absent from every independent record can defeat this method. The replay cannot measure risk reduction or return on investment.

## What prior work already explains

Several sources already explain why a conclusion can expire. The test here asks a further question. Would the person responsible for a payment still have seen that conclusion after it expired?

### The reason must travel with the product

Vulnerability Exploitability eXchange (VEX) distinguishes a justified exclusion from a fix [1]. SPDX supports validity and withdrawal information [2]. FIRST discusses reassessment [3]. Research examines the verifiability of supplier statements [4]. An OpenVEX issue time can be inherited from a document [23]. It cannot tell the bank when a replacement became eligible.

### A scan and a service map answer different questions

NIST addresses sampling gaps, asset records and verification of fixes [5, 6, 17]. Tenable distinguishes kinds of coverage [7]. In Amazon Inspector, expired image monitoring can lead to finding closure [8]. Patching, risk and component guidance helps prioritise work and maintain records [9–11, 19, 20]. It cannot by itself establish the eligible population.

### The closest precedents

Brandefense describes reopening a decision [12]. MEDINA aggregates assessments over time [13]. Banking publications address dependencies and recovery [14, 15]. For entities in scope, EU texts address asset mapping, vulnerability management and continuity testing [16, 22]. Neither prescribes these metrics.

Temporal database research distinguishes when a fact holds from when it is recorded [24]. Fowler explains why observers may learn at different times [21]. The case applies those ideas to the desk and one recipient. Receipt can differ from a database timestamp.

> This targeted comparison covers 24 sources, including five white papers. It does not establish how widely banks apply this approach. The linked research notes document selection, extracts and limitations.

---

[Sources and review method](RESEARCH.md) · [Decision record](decision-record.md) · [Facilitator guide](exercise.md) · [Reproduce the example](case/README.md)

Independent analysis. All cases and times are fictional. No bank or regulator has endorsed this proposed method.
