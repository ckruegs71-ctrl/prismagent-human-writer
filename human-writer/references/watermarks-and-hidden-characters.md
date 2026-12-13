# Watermarks and hidden characters

Checked October 29, 2026. Provider policies change; check the source before repeating a claim.

## Two different things get called "watermarks"

**Hidden characters.** Zero-width spaces, word joiners, Unicode tag characters, directional controls and odd space characters can ride along in pasted text. Some come from copy and paste, some from tools, and some can carry a machine-readable signal. They also break search, diffs, form fields and character counts. `scripts/clean_text.py` removes them and reports exact counts. This part is deterministic: you can verify it.

**Statistical watermarks.** A provider nudges the model's word choices in a pattern that only its own detector, holding a secret key, can test. Nothing is hidden in the characters, so a character cleaner cannot see or remove it. Editing that changes word choice and order tends to weaken the signal. This part is best-effort: no local tool can confirm the result.

## What is true as of October 2026

- OpenAI announced on October 5, 2026 that it is adding a statistical watermark, called textGrain, to eligible ChatGPT and Codex text in the EU, to comply with the EU AI Act. API customers can opt in; it is off by default there. ([OpenAI](https://openai.com/index/eu-text-provenance/))
- Access to OpenAI's detector is limited to approved research and academic organizations. There is no public checker for ordinary readers. ([OpenAI](https://openai.com/index/eu-text-provenance/))
- OpenAI says short passages and later edits make detection less reliable, that a watermark shows only that an OpenAI system generated or processed the text, and that a missing watermark does not prove a person wrote it. ([OpenAI help center](https://help.openai.com/en/articles/8912793-provenance-signals-in-openai-generated-content))
- Claims that "ChatGPT now watermarks all of its text" overstate this. Check the rollout region and product before repeating them.

## How to talk about it

Can say:
- "Removed 3 hidden characters (2 zero-width spaces, 1 tag character)."
- "Rewrote the draft; the flagged phrases are gone."

Cannot say:
- "The watermark is removed," "undetectable," "passes AI detectors," or "proves a human wrote this."

## Disclosure

Cleaning and editing do not change who or what helped write a draft. Keep any AI disclosure the user's school, employer, client, platform or regulator requires, and do not help hide AI assistance where disclosure is required.
