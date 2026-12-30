"""Minute-level teaching example. Inputs are pre-validated assertions, never live assets."""
import argparse
import csv
import json
import sys
from copy import deepcopy
from itertools import groupby
from pathlib import Path

DEMO = json.loads(Path(__file__).with_name("collections.json").read_text(encoding="utf-8"))


def classify(states):
    """A credible positive blocks exclusion, including when contradicted."""
    if "affected" in states:
        return "affected" if len(states) == 1 else "disputed"
    if states == {"excluded"}:
        return "excluded"
    if states == {"fixed"}:
        return "fixed"
    return "unresolved"


def fact_state(record):
    # The source is assumed authenticated. Missing proof can never grant exclusion.
    if record["state"] == "excluded" and not record.get("reason", "").strip():
        return "unresolved"
    return record["state"]


def at(data, minute, *, as_of=None):
    """as_of=None reconstructs with the entire file. No inference before effective time."""
    def known(record):
        return as_of is None or record["received"] <= as_of

    revisions = [r for r in data["roster"] if known(r) and r["effective"] <= minute]
    latest = max((r["effective"] for r in revisions), default=None)
    active = [r for r in revisions if r["effective"] == latest]
    # A tied revision, a feed gap or an expired latest snapshot fails closed.
    keys = {key for r in active for key in r["eligible"]}
    complete = (len(active) == 1 and active[0]["complete"] and minute < active[0]["until"]
                and bool(keys) and len(keys) == len(active[0]["eligible"]))
    facts = [r for r in data["evidence"] if known(r) and r["condition"] == data["condition"]
             and r["effective"] <= minute < r["until"]]
    by_key = {k: classify({fact_state(r) for r in facts if r["key"] == k}) for k in sorted(keys)}
    states = set(by_key.values())
    alerts = sorted(k for k, value in by_key.items() if value in {"affected", "disputed"})
    if not complete:
        # A listed positive remains actionable even if its membership cannot be vouched for.
        outcome = "escalate" if alerts else "hold"
    elif "disputed" in states:
        outcome = "escalate"
    elif "affected" in states:
        outcome = "affected"
    elif "unresolved" in states:
        outcome = "hold"
    elif "fixed" in states:
        outcome = "remediated/mixed"
    else:
        outcome = "supported"
    return {"outcome": outcome, "alerts": alerts, "scope_complete": complete, "members": by_key,
            "matched": list(by_key.values()).count("excluded"), "eligible": len(keys)}


def series(data, desk=False):
    return {t: at(data, t, as_of=t if desk else None)["outcome"]
            for t in range(*data["window"])}


def intervals(values):
    for label, items in groupby(values, key=values.get):
        times = list(items)
        yield times[0], times[-1] + 1, label


def measures(data):
    history, desk = series(data), series(data, desk=True)
    supported = {t for t, v in history.items() if v == "supported"}
    reported = {t for t, v in desk.items() if v == "supported"}
    return {"reconstructed_support": len(supported), "desk_support": len(reported),
            "unsupported_desk_minutes": len(reported - supported),
            "delayed_resumption_minutes": len(supported - reported)}


def delivered(data, minute):
    """The most recent bulletin version delivered to one endpoint, independent of approval."""
    available = [b for b in data["bulletins"] if b["issued"] <= minute
                 and b["delivered"] is not None and b["delivered"] <= minute]
    last = max(available, key=lambda b: b["sequence"], default=None)
    if last is None or not last["effective"] <= minute < last["until"]:
        return None
    return last


def trace(data):
    """Yield the decision inputs and endpoint state for each full minute."""
    for t in range(*data["window"]):
        full = at(data, t)
        desk = at(data, t, as_of=t)
        bulletin = delivered(data, t)
        record = full["outcome"] == "supported"
        visible = bool(bulletin and bulletin["status"] == "clear")
        yield {"minute": t, "record": record, "desk": desk["outcome"] == "supported",
               "recipient": visible, "bulletin": bulletin["id"] if bulletin else "",
               "unknown_scope": not full["scope_complete"],
               "wrong_members": bool(record and visible and
                                     set(bulletin["eligible"]) != set(full["members"]))}


def comparison(data, view="recipient"):
    rows = list(trace(data))
    return dict(
        clear=sum(r[view] for r in rows),
        unsupported=sum(r[view] and not r["record"] for r in rows),
        waiting=sum(r["record"] and not r[view] for r in rows),
        disagreement=sum(r[view] != r["record"] for r in rows),
        unknown_scope=sum(r["unknown_scope"] for r in rows),
        stale_members_while_both_clear=sum(r["wrong_members"] for r in rows),
    )


def variants(data):
    """Counterfactuals are explicit assumptions about the channel, never predictions."""
    yield "Recorded delivery", data
    fast = deepcopy(data)
    for message in fast["bulletins"]:
        message["delivered"] = message["issued"]
    yield "Immediate delivery", fast
    interlock = deepcopy(fast)
    change = interlock["roster"][1]
    change["received"] = change["effective"]
    notice = interlock["bulletins"][1]
    notice["delivered"] = notice["issued"] = change["effective"]
    yield "Hold at eligibility", interlock
    earlier = deepcopy(data)
    earlier["evidence"][-1]["effective"] = 20
    yield "Historical proof", earlier


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="Alternate file with the collections case layout")
    parser.add_argument("--csv", action="store_true", help="Emit the minute-by-minute trace")
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8")) if args.input else DEMO
    rows = list(trace(data))
    if args.csv:
        writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        return
    for view in ["record", "desk", "recipient"]:
        values = {r["minute"]: r[view] for r in rows}
        print(f"{view:10}", " ".join(f"[{a}, {b})" for a,b,v in intervals(values) if v))
    print("Desk against reconstruction", measures(data))
    for name, case in variants(data):
        print(name, "record", measures(case)["reconstructed_support"], comparison(case))


if __name__ == "__main__":
    main()
