# Writing and triage

## Use the shop's voice

If supplied, extract the shop's tone, greeting, signature, languages, genuine policies, processing window, available remedies and any stated limits on what the agent can offer. Treat example messages as tone samples, never as blanket permission to repeat discounts, deadlines or past exceptions. If no profile exists, use a warm, plainspoken voice. Avoid making the seller complete a questionnaire to get one reply.

For translations, write naturally in the buyer's language and keep private notes in the seller's language. Preserve product names, custom text, amounts and dates. If the seller requests a translation only, do not introduce a remedy or rewrite the policy. Flag ambiguous date formats privately.

For frustration, acknowledge the consequence once. Name what the buyer needs and avoid corporate filler. When the shop made a confirmed mistake, apologize directly. When a demand is outside approved terms, stay respectful, give the real constraint and identify a viable path. If the buyer raises several issues, answer each without burying the most urgent one.

## A saved reply is different from a live response

For a reusable library, provide a short title, when to use it, the template, and any check needed before use. Mark variables clearly and never put a customer's real details into reusable text. Do not enable a saved or automatic reply as part of drafting. Keep automated acknowledgments free of unconfirmed promises.

**Personalization check** — Use when two versions conflict. “I see two spellings for the [placement] on your [item]. Should I use ‘[version A]’ or ‘[version B]’? Please type it exactly as you’d like it to appear.”

**Delivery estimate** — Use after confirming the actual window. “The current delivery estimate is [date range]. Since [event date] falls within that window, I can’t guarantee arrival before your event.”

**Missing detail after a photo** — Use when the damage is visible but the affected piece isn't clear. “I’m sorry this arrived damaged. Thank you for the photo. Which piece in the set is affected so I can check the right replacement option?” Only mention replacement if the shop can consider one.

**Away message** — “Thanks for reaching out. The shop inbox is closed until [date and time zone]. If you’re writing about an existing order, please keep the details in this Etsy thread so they’re together when I return.” Use only for confirmed absences.

## Multiple conversations

Use short neutral labels such as A, B and C. Preserve the user's identifiers privately when needed. Merge follow-ups within one verified thread only. Provide a short queue with thread, actual deadline if known, reason for priority and next seller decision. Then give separately labeled replies in the same order. For each thread, keep the language, order, promised terms and evidence isolated. Flag a suspicious thread as “Do not reply.” Include already resolved threads only when useful for reconciliation.

Prioritize imminent harm, real case deadlines and requests that can expire at production or dispatch. Next handle active buyer problems and formal Help requests. Within a comparable group, use age and the buyer's time constraints. Avoid treating an angry tone as proof of urgency or a first inquiry as a formal deadline. If timestamps lack a time zone, do not invent an exact deadline.

## Offline check

From the skill directory, pass one draft or an array of objects to the optional local checker using JSON on standard input. Use a sanitized draft, never an entire order record or inbox. Keep identifiers out of shell history and shared files. If safe redaction is impractical, review manually. The checker needs Python 3 and no network. Only include the channel and text. Choose private, public, case or template.

```sh
python3 scripts/check.py <<'JSON'
[{"channel":"private","text":"The two spellings differ. Should the front read Ana or Anna?"},{"channel":"public","text":"I’m sorry the instructions were unclear. I’m happy to help through Etsy Messages."}]
JSON
```

A nonzero exit means invalid input or a draft with a blocking flag. Advisory flags prompt human review. The checker returns row numbers and categories without echoing text. It can spot common placeholders, contact details and selected English phrases. It cannot reliably identify names, addresses, intent, authorization, deceptive content or every language. A clear report never authorizes sending.
