# Replaying the collections decision

The [case file](collections.json) represents one invented service and one fictional condition. The [replay](replay.py) reads only that file. It makes no network calls. All inputs are accepted assertions, so results depend on the assumptions below.

## Read the inputs

- A minute stands for the whole interval starting at that minute. The reporting window is `[0, 60)`.
- Each roster revision replaces the previous roster. The most recent effective revision that the desk has received takes precedence. A late older revision cannot displace a newer one.
- A key such as `R2@8/c2` joins deployment R2, build 8 and configuration c2. Real implementations need immutable identities, the service and tenant boundary, the exact condition revision and relevant runtime state.
- An assessment states its own period of coverage. `effective` is the first minute covered and `until` is the first minute outside coverage. `received` is when the desk could use it. A later observation cannot establish earlier coverage by itself.
- The team is assumed to receive validated, complete change history after the exercise. During the exercise the desk cannot see an unreported change. A known interruption must be represented with an incomplete roster revision.

## Compare the same rule twice

| Minutes | Eligible standby after reconstruction | Standby known to the desk | Full record | Desk record |
| --- | --- | --- | --- | --- |
| 0–20 | R1 | R1 | Supported | Supported |
| 20–25 | R2 | R1 | Hold | Supported |
| 25–40 | R2 | R2 | Hold | Hold |
| 40–42 | R2 | R2 | Supported | Hold |
| 42–60 | R2 | R2 | Supported | Supported |

The desk calculation at each minute uses only entries received through that minute. Reconstruction uses the complete file while respecting effective times. The difference between these series identifies five unsupported minutes and two minutes of delayed resumption. The 20-minute gap in reconstructed coverage is a different measure.

## Interpret the results

- **Supported** requires a complete, non-empty roster and an exact exclusion for each member.
- **Hold** identifies uncertainty in membership or missing assessment evidence.
- **Affected** preserves a positive result on a listed member, including when another member is unresolved. **Escalate** flags conflicting evidence that includes a positive result. Inspect the member map alongside the service label.
- **Remediated/mixed** preserves a verified correction where all other members are fixed or excluded.

Unknown scope or a positive conflict blocks a service-wide exclusion. When the scope disappears, this example cannot retain a bank’s outstanding incident history. Track that separately. It also does not model independent authentication, source withdrawals, approval delays, probabilistic coverage or sub-minute changes. A real system needs those controls and a record of decisions actually communicated.

The simple count on page 2 intentionally compares prior assessments on file at minute 25 with current headcount. It is a constructed comparison, unrelated to any vendor’s dashboard or measured bank performance.
