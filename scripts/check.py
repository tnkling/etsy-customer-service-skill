"""Offline review of sanitized draft replies. No storage, network or sending."""
import json
import re
import sys
import unicodedata


def review(draft, index):
    if not isinstance(draft, dict) or set(draft) != {"channel", "text"}:
        raise ValueError("Each entry needs just channel and text")
    channel = draft["channel"]
    if channel not in ("private", "public", "case", "template"):
        raise ValueError("Use private, public, case or template")
    if not isinstance(draft["text"], str) or not draft["text"].strip():
        raise ValueError("Draft text must be nonempty")
    text = unicodedata.normalize("NFKC", draft["text"]).casefold().replace("’", "'")
    text = " ".join(text.split())
    blocks, notes = [], []

    def has(pattern):
        return re.search(pattern, text) is not None

    if channel != "template" and has(r"\{[^{}]+\}|\[[^\]]+\](?!\()|<(?:name|order|date|amount)>|\b(?:todo|tbd|xxx)\b"):
        blocks.append("unfilled_placeholder")
    if has(r"\b(?:seller only|internal notes?|private notes?|do not send|notes? to seller)\b"):
        blocks.append("internal_note")
    if has(r"\b(?:send|share|give|provide|enter|confirm)\b.{0,30}\b(?:password|verification code|card number|bank details|security code)\b"):
        blocks.append("sensitive_request")
    if has(r"\b(?:change|update|edit|remove|delete|revise|improve)\b.{0,25}\b(?:review|rating|stars)\b|\b(?:5|five)[ -]star review\b"):
        blocks.append("review_pressure")
    contact = has(r"[\w.+-]+@[\w.-]+\.\w+|(?<!\w)\+?\d[\d ().-]{6,24}\d(?!\w)")
    if contact:
        (blocks if channel == "public" else notes).append("possible_contact_or_identifier")
    if channel == "public" and has(r"\b(?:order|tracking|case)\s*(?:(?:number|id|no\.?)\s*)?[:#-]?\s*[a-z-]*\d|\b(?:address|refund(?:ed)?|private messages?)\b|https?://"):
        blocks.append("public_order_or_private_detail")
    if has(r"\b(?:refund(?:ed|ing)?|reimburse\w*|cancel(?:l?ed|lation)?|repla(?:ce|ced|cement)|reship\w*|discount|store credit)\b"):
        notes.append("check_remedy_status_and_authority")
    if has(r"\b(?:guarantee\w*|promise\w*|will arrive|will be delivered|will ship|i'll|we'll|by tomorrow|by friday)\b"):
        notes.append("verify_commitment_or_timing")
    if has(r"\b(?:i|we)(?:'ve| have)? (?:already )?(?:sent|shipped|attached|issued|processed|updated|contacted|reported|opened|changed)\b"):
        notes.append("verify_completed_action")
    if has(r"\b(?:venmo|zelle|whatsapp|wire transfer|outside etsy|off etsy|paypal)\b"):
        notes.append("check_off_platform_request")
    return {"row": index, "channel": channel, "blocks": blocks, "review": notes}


def check(data):
    items = data if isinstance(data, list) else [data]
    if not items:
        raise ValueError("Provide at least one draft")
    return [review(draft, index) for index, draft in enumerate(items, 1)]


if __name__ == "__main__":
    try:
        report = check(json.load(sys.stdin))
    except ValueError:
        print("Invalid input. Supply JSON with channel and nonempty text per draft.", file=sys.stderr)
        sys.exit(2)
    print(json.dumps(report, indent=2))
    sys.exit(int(any(row["blocks"] for row in report)))
