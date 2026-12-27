"""Offline disposition for trusted, redacted metadata. Never reads an inbox or sends."""
import json
import sys

FAQ = {"private", "complete", "rule_match", "unanswered"}
LIVE = {"seller_authorized", "channel_ready", "current", "reserved"}
FLAGS = FAQ | LIVE | {"dry_run"}


def route(record):
    if not isinstance(record, dict) or set(record) - FLAGS - {"mode", "risk"}:
        raise ValueError("Expected only supported metadata")
    if any(type(record[k]) is not bool for k in FLAGS & record.keys()):
        raise ValueError("Flags must be booleans")
    mode = record.get("mode", "manual")
    risk = record.get("risk", "review")
    if mode not in ("manual", "proactive", "automatic") or risk not in ("routine", "review", "no_reply"):
        raise ValueError("Unknown mode or risk")
    if risk == "no_reply":
        return "do_not_reply"
    if record.get("unanswered") is False:
        return "skip_or_reconcile"
    if mode == "manual":
        return "manual_review"
    if mode == "proactive":
        return "queue_for_review"
    if risk != "routine" or not all(record.get(k) for k in FAQ):
        return "hold_for_review"
    if record.get("dry_run", True):
        return "dry_run_candidate"
    if not all(record.get(k) for k in LIVE):
        return "hold_for_review"
    return "eligible_for_authorized_host"


def check(data):
    records = data if isinstance(data, list) else [data]
    if not records:
        raise ValueError("No records")
    return [{"row": n, "decision": route(item)} for n, item in enumerate(records, 1)]


if __name__ == "__main__":
    try:
        print(json.dumps(check(json.load(sys.stdin)), indent=2))
    except ValueError:
        sys.exit("Invalid input. Supply only supported routing metadata.")
