# Service decision record

Use a new identifier for each correction. Preserve the earlier version and link it here. Replace all bracketed entries. A blank or unresolved check blocks a service-wide exclusion.

## Statement for recipients

> For [condition and advisory revision], the assessment covers [service, live and recovery paths] during [start inclusive, end exclusive, zone]. The supported conclusion is [precise wording and reason]. We have yet to establish [uncertainties]. [Owner] will provide the next update by [time] or earlier if [trigger].

| Decision field | Entry |
| --- | --- |
| Record ID, prior ID and reason for change | [ ] |
| Accountable service owner and technical reviewer | [ ] |
| Effective time, received time and actual approval time | [ ] |
| Condition, necessary prerequisites and exclusions | [ ] |
| Scope authority and independent reconciliation source | [ ] |
| Who can become active without a new approval? | [ ] |
| Last complete revision, feed health and maximum tolerated delay | [ ] |
| Assumptions, confidence limits and inaccessible dependencies | [ ] |
| Earliest expiry, review deadline and reopening triggers | [ ] |
| Missing proof, person responsible, due time and escalation route | [ ] |
| Recipients, channel, delivery confirmations and unresolved contacts | [ ] |

## Evidence ledger

One row per deployment and interval. For a managed service, identify the agreed assurance boundary, provider, tenant, regions and recovery conditions. Keep sensitive evidence in the approved system of record.

| Member, path, build and configuration | Eligibility interval | Source ID and reason | Evidence valid from / until | Received | Finding or dispute |
| --- | --- | --- | --- | --- | --- |
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

- [ ] Reconcile the eligible set, including recovery. Record any interval without a credible roster.
- [ ] Confirm evidence authenticity, check coverage, prerequisites and identity. Remove duplicates. Investigate conflicting positives.
- [ ] Distinguish an exclusion, a verified fix, an affected member and an unresolved observation. Record mitigating controls or accepted risk independently.
- [ ] Check the exact scope at each relevant change and expiry. Retain the effective and received histories.
- [ ] Record the authoriser, wording, approval time, expiry and audience. Notify them of any correction. Preserve prior decisions.

## Correction log

| Prior ID | Change effective | Change learned | Unsupported interval | Replacement ID | Who was notified and when? |
| --- | --- | --- | --- | --- | --- |
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

## Delivery log

Write one line per recipient and bulletin version. Keep the source event, approval, dispatch, delivery and acknowledgement times separately, including the time zone. Record failures and the person responsible for the fallback contact.

| Version | Endpoint | Approved | Dispatched | Delivered | Acknowledged | Fallback action and owner |
| --- | --- | --- | --- | --- | --- | --- |
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

## Worked example for the collections duty manager

| Version | What changed | Issued | Delivered | Acknowledged |
| --- | --- | ---: | ---: | --- |
| DD-017 | E1–E3 cover A, B and R1 from minute 0. | 0 | 0 | Unknown |
| DD-017-W | CH-02 shows R2 replaced R1 at 20. The desk learned of it at 25. Withdraw from 20. | 25 | 29 | Unknown |
| DD-018 | E1, E2 and E4 support A, B and R2 from 40 until 60. | 42 | 49 | Unknown |

The owner asks the recovery lead for evidence by minute 45. A correction sent at 25 remains undelivered at 27. Use the agreed fallback contact when an immediate decision depends on it. The exercise records only the original channel and makes no assumption about the outcome of a fallback call.

The service record has a 20-minute gap from 20 to 40. The screen displays an unsupported clearance during the first nine minutes of that gap. It remains on hold for nine minutes after support resumes. Preserve both the gap and the delivery history.

In this fixture, the owner approves and dispatches each bulletin at its issue time. The replay reads these illustrative records. It cannot approve a decision, dispatch a message or infer that anyone read it.
