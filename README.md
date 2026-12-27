# Etsy Customer Service Skill

Turn buyer messages, screenshots and shop policies into replies you can review and send. Get a clear next step for difficult conversations, a prioritized inbox for busy days and reusable responses in your shop’s voice.

**[Download for Claude](https://github.com/tnkling/etsy-customer-service-skill/releases/latest/download/etsy-customer-service-skill.zip)** · **[Download for Gemini Apps](https://github.com/tnkling/etsy-customer-service-skill/releases/latest/download/etsy-customer-service-skill-gemini.zip)** · [Install in a coding agent](#coding-agents)

## Choose a mode

| Mode | Example request | What happens |
| --- | --- | --- |
| Manual (default) | “Draft a reply to this buyer.” | Review one conversation. Nothing is sent by default. |
| Proactive | “Review these unread threads once. Flag urgent issues and draft replies.” | Prioritize a batch for seller review. Recurring checks require a separate scheduler and authorized source. |
| Automatic | “Simulate an English FAQ rule for finding instant downloads.” | Preview eligible replies and exceptions. Live delivery requires explicit rule approval, a permitted messaging integration and duplicate protection. |

[Mode setup and safeguards](references/modes.md) include an example rule, escalation criteria and the offline decision checker. Installing the skill does not activate a schedule or grant inbox access. An automatic run holds complaints, refunds, order changes, cases and ambiguous requests for a person. Suspected scams get no reply.

## Example

**Seller context** — A customer sent a clear photo of a cracked mug. The seller has authorized a free replacement or a full refund. Neither has been processed.

**Buyer**

> The mug arrived cracked. It was a gift for tomorrow. I already sent a photo. What can you do?

**Reply to buyer**

> I’m sorry the mug arrived cracked, especially with the gift due tomorrow. The photo you sent shows the damage clearly. I can offer a full refund or send a replacement at no charge. I can’t guarantee a replacement by tomorrow. Which option would you prefer?

If the seller hasn’t approved a remedy, the skill flags that decision privately and avoids promising one. It also distinguishes a private reply, a public review response and an open case.

## What it covers

- Product questions, custom requests, proof corrections and delivery estimates
- Address changes, cancellations, lost parcels, damaged orders and digital downloads
- Returns, exchanges, refund requests, formal Help requests and case-log drafts
- Private review follow-ups, public responses and suspicious messages that merit no reply
- Multilingual replies, inbox triage, saved replies and away messages

## Installation

### Claude.ai and Cowork

1. Download [etsy-customer-service-skill.zip](https://github.com/tnkling/etsy-customer-service-skill/releases/latest/download/etsy-customer-service-skill.zip). Keep it zipped.
2. In [Claude Plugins](https://claude.ai/plugins), choose **Add → Upload plugin**. If your sidebar shows Customize, use **Customize → Skills → + → Create skill → Upload a skill**.
3. Select the ZIP and enable the skill. See [Claude’s guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Gemini Apps

Download [etsy-customer-service-skill-gemini.zip](https://github.com/tnkling/etsy-customer-service-skill/releases/latest/download/etsy-customer-service-skill-gemini.zip). On the Gemini Skills page, choose **Create → Upload**, select the ZIP and finish the upload. Availability depends on your account. See [Google’s import guide](https://support.google.com/gemini/answer/18977944?hl=en).

Both packages include the same instructions, references and offline checker. Claude gets a named folder inside the ZIP. Gemini gets `SKILL.md` at the archive root. Use the download links above to skip manual repacking. GitHub’s automatic source archives contain the whole development repository.

### Coding agents

For [Codex](https://developers.openai.com/codex/skills/), [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/) and [Google Antigravity](https://antigravity.google/docs/skills/), install once in the shared user skills directory.

```sh
git clone https://github.com/tnkling/etsy-customer-service-skill.git "$HOME/.agents/skills/etsy-customer-service-skill"
```

For [Claude Code](https://code.claude.com/docs/en/skills), use its personal skills directory.

```sh
git clone https://github.com/tnkling/etsy-customer-service-skill.git "$HOME/.claude/skills/etsy-customer-service-skill"
```

Start a new session. Ask for the skill by name, use `$etsy-customer-service-skill` in Codex or `/etsy-customer-service-skill` in Claude Code. For other [Agent Skills](https://agentskills.io/) clients, place the extracted `etsy-customer-service-skill` folder from the Claude download in the client’s skills directory. Tools and supported features vary by client.

## Try it

Paste a redacted conversation or attach a cropped screenshot. Include what the buyer already tried, the actual order status and any solution you can offer. Omit addresses, payment details and unnecessary identifiers.

- “Use Etsy Customer Service Skill to answer this buyer in French. Give me a short English summary. Production has started and I need to check whether we can still change the spelling.”
- “Sort these six conversations by what needs attention first. Flag anything suspicious. Keep each reply and seller decision separate.”
- “Draft a private reply to this one-star review. Explain what I should check before responding publicly.”
- “Write saved replies for a missing personalization detail, an instant download purchased as a guest and an order that may miss a birthday. Mark what I need to fill in.”

## Privacy and actions

No Etsy connection or API key is required to draft replies. This package includes no inbox connector, background monitor or sender. An assistant with separate tools can only act within the permissions you give it. Review order details and current policies before sending. The skill does not issue refunds, cancel orders or fulfill purchases.

The optional [offline checker](references/writing.md#offline-check) uses Python 3 and the standard library. It flags common placeholders, possible private details in public replies and language that warrants a second look. It reads sanitized drafts from standard input and reports flags without repeating the input. This local check does not change how your AI provider handles a chat. Its language checks focus on English and cannot guarantee a draft is safe or accurate. Manual review works without Python.

The [policy guide](references/policy.md) links to Etsy’s official instructions. Live verification needs web access. Rules can change, and your order-specific case screen may contain important deadlines.

## Development

Run `python3 -m unittest discover -s tests` for the offline tests and `python3 tools/package.py` to build the two upload formats in `dist/`. Use fictional examples when contributing.

Independent project, unaffiliated with Etsy. Released under the [MIT License](LICENSE).
