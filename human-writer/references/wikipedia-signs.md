# Wikipedia "Signs of AI writing": what applies outside Wikipedia

Synced to revision: 1391844861 (2026-12-16T07:45:13Z)
Source: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing (WikiProject AI Cleanup, CC BY-SA 4.0). This file is a paraphrased digest with short word lists, not a copy.

The guide is the best public field guide to AI writing, and it changes as new models change. Its editors are also clear about its limits: detectors and human judgment both misfire, and it is written to catch AI text on Wikipedia. So use it to find sentences worth re-reading, never as proof of who wrote something. The phrase audit (`scripts/score_stylometry.py`) carries the patterns below that a regex can see.

## Signs that apply to business writing

| Sign | What it looks like | The fix |
|---|---|---|
| Inflated significance and broader trends | A small fact tied to a big story: a new restaurant "reflects the city's broader shift to sustainability"; "marks a pivotal moment", "setting the stage for", "evolving landscape", "deeply rooted" | Say the fact and its real consequence. Cut the trend unless a source supports it |
| Importance announcements | "That distinction matters because...", "Here's why this matters" | Show the consequence and let the reader judge the weight |
| Superficial -ing analysis | A trailing "...highlighting its commitment to", "...contributing to the", "...ensuring", "valuable insights" | Replace it with a supported consequence, or cut it |
| Copula avoidance | "serves as a", "functions as", "boasts", "features" where "is" or "has" would do | Use "is" and "has" |
| Vague attribution | "Experts argue", "industry reports", "studies show", "several sources" when there are one or none | Name the source or cut the claim |
| Outline conclusions | "Despite these challenges, X continues to...", a "Future outlook" close | End on the last concrete point |
| Negative parallelism | "Not just X, but Y", "It's not X, it's Y", and the 2026 reversal "Y rather than X" | State Y directly |
| Corrective framings (mid-2026 on) | "should be treated as X rather than Y", "does not by itself establish that", "should not be confused with", "based on available information" | Say what is known. Drop the disclaimer unless the reader needs the warning |
| Online presence filler | "maintains an active social media presence" | Cut it, or say what they actually post |
| Assistant chatter left in | "Certainly!", "I hope this helps", "Let me know if", "Would you like me to" | Delete it from finished copy |
| Rule of three | Triads used to make thin analysis sound complete | Keep the items that are distinct and needed |
| Style tells | Title Case headings, bold scattered through prose, inline-header bullet lists, emoji on headings | Sentence case, plain prose, lists only where content is a list |

## AI vocabulary by period

The guide lists words that models overuse, by the model generation that overused them. Take each word literally: overuse of a word does not make its synonyms suspect, and one use proves nothing. They count when several turn up together.

- 2023 to mid-2024: additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate, interplay, key, landscape, meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant
- Mid-2024 to mid-2025: align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant
- Mid-2025 to mid-2026: emphasizing, enhance, highlighting, showcasing
- Mid-2026 on: challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally. The guide marks the source for this list as possibly unreliable. In one brand's published copy, "quietly" appeared 57 times and "matters" 121 times, including "slow replies quietly cost sales" and "that distinction matters", so the list earns its place as a prompt to re-read.

## Punctuation after the em dash

The guide moved em dash overuse to its historical section (2022 to September 2026). Newer models are often blocked from using em dashes at all, and the side effect is its own tell: almost nothing but commas and periods, in sentences held to a narrow 8 to 20 word band. A no-em-dash house style is still fine. Just don't let every sentence fall into the same length and the same two marks. A colon, a question, parentheses or a semicolon belongs where the thought calls for one, and sentence length should follow the thought.

## Not tells (per the guide)

Perfect grammar, mixed casual and formal registers, "bland" prose, formal or academic vocabulary as such, transition words on their own, and missing citations. Don't edit these out to look human, and don't add errors.

## Wikipedia-only signs, left out on purpose

Citation and markup problems (broken links, invalid DOIs and ISBNs, `utm_source` parameters, placeholder dates and URLs), edit summaries, AfC submission habits, talk-page and user-page patterns, maintenance templates, notability padding about media coverage and database listings, and lead sentences that treat a list title as a proper noun. They describe how AI text shows up in an encyclopedia, not in a post, email or article.
