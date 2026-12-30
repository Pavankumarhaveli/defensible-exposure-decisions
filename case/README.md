# Replaying the collections decision

The [case file](collections.json) represents one invented service and one fictional condition. The [replay](replay.py) reads only that file. It makes no network calls. All inputs are accepted assertions, so results depend on the assumptions below.

## Read the inputs

- A minute stands for the whole interval starting at that minute. The reporting window is `[0, 60)`.
- Each roster revision replaces the previous roster. The most recent effective revision that the desk has received takes precedence. A late older revision cannot displace a newer one.
- A key such as `R2@8/c2` joins deployment R2, build 8 and configuration c2. Real implementations need immutable identities, the service and tenant boundary, the exact condition revision and relevant runtime state.
- An assessment states its own period of coverage. `effective` is the first minute covered and `until` is the first minute outside coverage. `received` is when the desk could use it. A later observation cannot establish earlier coverage by itself.
- The team is assumed to receive validated, complete change history after the exercise. During the exercise the desk cannot see an unreported change. A known interruption must be represented with an incomplete roster revision.

## Reconstruct three histories

The original decision, withdrawal and replacement have separate issue and delivery times. A bulletin takes effect at one endpoint on delivery. A higher sequence supersedes the current version. Expired or missing messages cannot create a clearance. Delivery to a channel never proves a person read or acted on it.

| Minutes | Full record | Desk | Delivered bulletin |
| --- | --- | --- | --- |
| 0–20 | Supported | Supported | DD-017 · clear |
| 20–25 | Hold | Supported | DD-017 · clear |
| 25–29 | Hold | Hold | DD-017 · clear |
| 29–40 | Hold | Hold | DD-017-W · hold |
| 40–42 | Supported | Hold | DD-017-W · hold |
| 42–49 | Supported | Supported | DD-017-W · hold |
| 49–60 | Supported | Supported | DD-018 · clear |

The desk uses only entries received through each minute. Reconstruction uses the complete file, respecting effective times. The endpoint displays the latest delivered status. The full record supports 40 minutes. The desk supports 43. The endpoint displays a clearance for 40. The first and last totals conceal 18 minutes of disagreement.

## Run the checks

From the repository root with Python 3.12, run `python case/replay.py` for the three histories and four variants. Add `--csv` to print the minute ledger. Use `--input path/to/copy.json` to vary timings in a copy of this fixture. The counterfactuals depend on its record order and identities. The script is an illustration for this specific service, not a general file validator.

For reconstructed supported minute set R and recipient clear set C, count C minus R as unsupported, and R minus C as waiting. Disagreement is their sum. A missing roster contributes to unknown scope, which can overlap unsupported minutes. Report it separately. If both display a positive result, also compare the exact member sets.

## Interpret the results

- **Supported** requires a complete, non-empty roster and an exact exclusion for each member.
- **Hold** identifies uncertainty in membership or missing assessment evidence.
- **Affected** records a positive member of a credible roster, including when another member is unresolved. **Escalate** flags conflicting positive evidence or a positive on a disputed roster. Inspect the member map alongside the service label.
- **Remediated/mixed** preserves a verified correction where all other members are fixed or excluded.

Unknown scope or a positive conflict blocks a service-wide exclusion. When the scope disappears, this example cannot retain a bank’s outstanding incident history. Track that separately. It also omits independent authentication, evidence revocation, probabilistic coverage and sub-minute changes. The supplied notices assume immediate approval on the desk’s status change. A real system needs those controls and a record of decisions actually communicated.

## Check the arithmetic independently

Let **c** be the time from withdrawal issue at 25 to delivery. Let **r** be the time from replacement issue at 42 to delivery. The tests hold all other events fixed and vary both delays independently across 0 to 10 whole minutes.

| Quantity | Expression | Recorded case (c = 4, r = 7) |
| --- | --- | ---: |
| Minutes shown clear | (25 + c) + (60 − 42 − r) | 40 |
| Unsupported minutes | 5 + c | 9 |
| Waiting minutes | 2 + r | 9 |
| Total disagreement | 7 + c + r | 18 |

Exactly eight of the 121 constructed delay pairs yield equal totals. They satisfy r = c + 3 for c from 0 to 7. Those pairs disagree for 10 to 24 minutes. The grid is a deterministic check, with no probability assigned to any pair. The expressions assume the notices arrive in order within the hour and the withdrawal reaches the endpoint before E4 becomes effective.

**Earlier historical proof** changes the scope of E4 to begin at 20 while keeping the delivery log fixed. All 60 minutes are then supported, but the endpoint still names R1 for nine minutes after it retired. This distinct identity error is counted only while both records show a positive status.

The simple count on page 3 compares prior assessments on file with the headcount after the replacement. It is a constructed comparison, unrelated to any vendor’s dashboard or measured bank performance.
