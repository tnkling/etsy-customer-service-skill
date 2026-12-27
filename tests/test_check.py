import json
from pathlib import Path
import subprocess
import sys
import unittest
from scripts.check import check


def reply(text, channel="private"):
    return {"channel": channel, "text": text}


class DraftChecks(unittest.TestCase):
    def test_template_is_not_a_live_reply(self):
        for token in ("[first name]", "{{amount}}", "<date>"):
            self.assertTrue(check(reply(token))[0]["blocks"])
            self.assertFalse(check(reply(token, "template"))[0]["blocks"])

    def test_public_private_separation(self):
        for example in ("Order #1234", "Tracking ID 1Z531", "I refunded you.",
                        "a@example.org", "Call +1 (202) 555-0119"):
            private, public = check([reply(example), reply(example, "public")])
            self.assertFalse(private["blocks"])
            self.assertTrue(public["blocks"])

    def test_internal_text(self):
        for channel in ("public", "private", "case", "template"):
            self.assertTrue(check(reply("Seller only — verify cost.", channel))[0]["blocks"])

    def test_safety(self):
        for s in ["Please update your rating for a refund.",
                  "Can you send me your verification code?", "Give me your card number."]:
            self.assertTrue(check(reply(s))[0]["blocks"])

    def test_advice(self):
        for s in ["I’ve already shipped your item.", "We’ll send another one.",
                  "You can pay with Venmo.", "I issued a refund."]:
            self.assertTrue(check(reply(s))[0]["review"])

    def test_batch_isolation_and_no_text_in_output(self):
        messages = [reply("Should the name read Zoë or Zoe?"),
                    reply("Send it to test@example.org", "public"),
                    reply("Merci pour votre photo.", "private")]
        result = check(messages)
        self.assertEqual([x["row"] for x in result if x["blocks"]], [2])
        self.assertNotIn("example.org", json.dumps(result))
        self.assertNotIn("Zo", json.dumps(result))

    def test_reject_invalid(self):
        for s in [[], None, {}, reply(" "), reply("hi", "unknown"), reply(None),
                  dict(reply("Hello"), customer_id="123")]:
            with self.assertRaises(ValueError):
                check(s)

    def test_cli(self):
        sample = Path("references/writing.md").read_text(encoding="utf-8").split("<<'JSON'\n")[1].split("\nJSON")[0]
        for value, status in [(sample, 0), (json.dumps(reply("[name]")), 1),
                              ("invalid private123", 2)]:
            r = subprocess.run([sys.executable, "scripts/check.py"], input=value,
                               text=True, capture_output=True)
            self.assertEqual(r.returncode, status)
            self.assertNotIn("private123", r.stdout + r.stderr)
