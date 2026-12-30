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

## Example for the fictional case

**DD-017** covered A, B and standby R1 for F-17. At minute 25 the duty desk learned that R2 became eligible at minute 20. The owner withdrew the earlier claim from minute 20 and asked recovery operations for evidence by minute 45. The original recipients received a correction.

**DD-018** was issued at minute 42. E1, E2 and E4 support the eligible population from minute 40 until minute 60, conditional on continued eligibility, loader policy, valid evidence and feed health. The 20 minutes before E4 remain unresolved. This is an illustrative authorisation record. The replay computes eligibility for a statement and cannot approve or send one.
