"""Minute-level teaching example. Inputs are pre-validated assertions, never live assets."""
import json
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
    by_key = {k: classify({r["state"] for r in facts if r["key"] == k}) for k in sorted(keys)}
    states = set(by_key.values())
    if "disputed" in states:
        outcome = "escalate"
    elif "affected" in states:
        outcome = "affected"
    elif not complete or "unresolved" in states:
        outcome = "hold"
    elif "fixed" in states:
        outcome = "remediated/mixed"
    else:
        outcome = "supported"
    return {"outcome": outcome, "scope_complete": complete, "members": by_key,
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


if __name__ == "__main__":
    for name, desk in [("Reconstructed", False), ("Known at the time", True)]:
        print(name)
        for start, end, label in intervals(series(DEMO, desk)):
            print(f"  [{start:02}, {end:02})  {label}")
    print("Membership at minute 25", at(DEMO, 25, as_of=25))
    print("Minutes", measures(DEMO))
