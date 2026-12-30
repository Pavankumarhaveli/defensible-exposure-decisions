# Beyond vulnerability scanning

<a href="beyond-vulnerability-scanning.pdf"><img align="right" width="200" src="preview/cover.png" alt="Beyond vulnerability scanning, a banking case study"></a>

**When can a bank say a service is unaffected?**

At minute 27, a payments director asks whether the collections service is clear. The duty manager’s screen says yes. The exposure team withdrew that answer two minutes earlier.

The bank replaced a standby. Three assessments remained on file for three systems, but only two matched the systems that could process payments.

[**Read the 12-page white paper**](beyond-vulnerability-scanning.pdf) · [Download PDF](https://github.com/Pavankumarhaveli/defensible-exposure-decisions/raw/refs/heads/main/beyond-vulnerability-scanning.pdf) · [Text edition](paper.md)

<br clear="right">

## Both reports say 40 minutes. They disagree for 18.

![The full evidence supports minutes 0–20 and 40–60. The desk supports 0–25 and 42–60. The duty manager sees clear during 0–29 and 49–60.](preview/timeline.png)

The screen showed a clearance for **nine minutes without supporting evidence**. Later, it showed a hold for nine minutes after the evidence began to apply. Looking only at totals would miss both problems.

In this fictional hour, immediate delivery would cut unsupported clearance from nine minutes to five. Withdrawing the old statement when the standby changes and displaying the hold immediately would reduce it to zero. Neither control fills the 20-minute evidence gap.

## Put the decision to the test

| Reader | Start here |
| --- | --- |
| Service owner | [Run the five-minute exercise](exercise.md) before reading the answer. |
| Exposure analyst | [Use the decision record](decision-record.md) to document a withdrawal and its delivery. |
| Risk or audit reviewer | [Inspect all 60 minutes](case/minutes.csv) and [compare the 24 sources](RESEARCH.md). |
| Engineer | [Replay the case](case/README.md) and change the assumed delays. |

## Reproduce the result

The replay uses Python 3.12 and the standard library. Run these commands from the repository root.

```sh
python case/replay.py
python case/replay.py --csv
python -m unittest discover -s case -v
```

The [tests](case/test_replay.py) include 121 pairs of delivery delays and an example where the status is right for the wrong systems. The [publication workflow](https://github.com/Pavankumarhaveli/defensible-exposure-decisions/actions/workflows/publication.yml) builds the PDF, figures and minute ledger from the same case.

[Preview pages 1–4](preview/pages-01-04.jpg) · [Pages 5–8](preview/pages-05-08.jpg) · [Pages 9–12](preview/pages-09-12.jpg)

The case uses invented systems and timings. Delivery means arrival at one endpoint. The exercise cannot establish who read a message, whether exploitation occurred or how well a control would perform in a real bank.
