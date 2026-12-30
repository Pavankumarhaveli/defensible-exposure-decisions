# Beyond vulnerability scanning

<a href="beyond-vulnerability-scanning.pdf"><img align="right" width="210" src="preview/cover.png" alt="Cover of Beyond vulnerability scanning"></a>

**When can a bank say a service is unaffected?**

Three systems can process direct debits. The security team has three clean assessments. Then the recovery team replaces the standby. The totals still match, but one assessment now belongs to a retired system.

This white paper follows the service owner through the next hour. It shows which conclusions still hold, how to correct a statement already sent and how to explain the gap to a risk committee.

[**Read the 12-page PDF**](beyond-vulnerability-scanning.pdf) · [Download](https://github.com/Pavankumarhaveli/defensible-exposure-decisions/raw/refs/heads/main/beyond-vulnerability-scanning.pdf) · [Read as text](paper.md)

<br clear="right">

## The five minutes the dashboard missed

The replacement became eligible at minute 20. The desk learned about it at minute 25. Evidence for the new standby covered the period from minute 40 and arrived at minute 42.

| View | Supported intervals | Minutes supported |
| --- | --- | ---: |
| What the desk could see at each minute | 0–25 and 42–60 | 43 |
| What the full record later supported | 0–20 and 40–60 | 40 |

Each interval includes its start and excludes its end. The three-minute difference hides **five minutes of overstatement** and **two minutes of waiting for evidence**. A clean result at the end cannot settle the missing 20 minutes. The gap alone establishes neither exposure nor compromise.

## Explore the evidence

| Resource | What you can do |
| --- | --- |
| [Research comparison](RESEARCH.md) | Check 20 sources, including five white papers, and see where earlier work already covers the problem. |
| [Decision record](decision-record.md) | Record the eligible members, reason, validity, reviewer and recipients of a correction. |
| [Walkthrough](case/README.md) and [case data](case/collections.json) | Inspect the two roster revisions and four evidence records. |
| [Challenge cases](case/test_replay.py) | Test a conflicting assessment, expired evidence, a verified fix and late information. |

## Reproduce the result

From the repository root, run these commands with Python 3.12. The case uses only the standard library.

```sh
python case/replay.py
python -m unittest discover -s case -v
```

For a counterexample, change E4’s `effective` minute from 40 to 20 in a copy of the case. Leave `received` at 42. Replaying it should show 60 minutes of reconstructed support and the same 43 minutes on the desk record. That change would require genuine earlier evidence in practice.

[Browse pages 1–4](preview/pages-01-04.jpg) · [Pages 5–8](preview/pages-05-08.jpg) · [Pages 9–12](preview/pages-09-12.jpg) · [Publication checks](https://github.com/Pavankumarhaveli/defensible-exposure-decisions/actions/workflows/publication.yml)

All examples are fictional. The replay assumes trusted inputs. It cannot discover missing deployments, approve a decision or demonstrate compliance. No bank or regulator has endorsed this method.
