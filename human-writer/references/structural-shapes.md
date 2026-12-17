# Structural shapes: the AI tells a word list can't see

A post can pass every phrase check and still read as machine-written, because the tell is its shape. This file lists the shapes, says how strong the evidence behind each one is, and shows what to write instead. `scripts/ai_shape.py` checks for every shape listed here. Run it on social posts with `python scripts/ai_shape.py FILE`, and on newsletters and articles with `--long`.

## The post that started this

In December 2026 a reader who spots AI copy on sight saw this one live on Facebook and called the whole thing AI-written:

> Which of your forms has its own deadline?
>
> Pick one.
>
> Put its due date on a calendar the day the work starts, not the day before it is due.
>
> Then name the person who confirms it was done.
>
> What is the first form that comes to mind?

The phrase audit scored it clean. It has no banned words, no em dashes and no "delve". Nearly every line is still a template move:

- a question opener
- a two-word order standing alone
- a ladder of one-line instructions
- the "name the person who" assignment
- a "not X" tacked onto a sentence
- no contractions
- a closing question that fishes for comments

A rewrite that keeps the point:

> Most small offices stop at the reminder. The calendar pings, the email goes out, and everybody assumes the job got done.
>
> Sometimes it didn't. The reminder landed with someone who was out that week, and nobody finds out until the renewal has already lapsed.
>
> So set things up to expect an answer back: a signed form, a checked box, a reply that says it's done. If nothing comes back by the due date, you hear about it while there's still time to fix it.

The rewrite explains why the advice matters, uses a real situation, sounds like a person talking, and stops when the point is made.

## Post shapes (S rules)

**How strong the evidence is.** No peer-reviewed study names these post shapes as AI signs. They rest on three things:

- platform rules against engagement bait
- style-guide principles
- a well-documented human habit on LinkedIn ("broetry", BuzzFeed News, 2017) that language models learned and now overproduce

Short paragraphs alone are not an AI sign. Russell et al. (2025) list "short choppy sentences and paragraphs" as a human cue in news writing. The tell is short paragraphs combined with the moves below, which is why the checker scores them together.

| Rule | The shape | Example | Write instead |
|---|---|---|---|
| S1 bare order | A short command standing alone as a paragraph | "Pick one." | Fold the action into a sentence that says why |
| S2 assignment move | "Name the person who...", "give each X an owner" | "Then name the person who confirms it was done." | Say what goes wrong without an owner, in a real situation |
| S2b stock "who decides" line | The same sentence for who stays in charge, post after post | "A person approves the hours and decides every correction." / "Have a person read it." | Say it once, as the real person in that business: "the supervisor who saw the work signs off on the hours." Fails any social post; fails long copy that uses it twice |
| S3 order ladder | Two or more one-line instructions in a row, three orders in a row inside one paragraph, or most paragraphs one short sentence | "Put it on a calendar. Then name the person." | Explain the reasoning in connected sentences; Shopify: "Guide, but don't handhold or prescribe." |
| S4 question bookends, closing question, engagement bait | Opens and closes on a question, or ends asking readers to comment | "What is the first form that comes to mind?" | End on a real next step: read the article, call, book. Mailchimp: "Never ask for retweets, likes, or favorites." |
| S5 define-then-deny, tacked-on not | "A reminder tells you X. It does not tell you Y." / ", not the day before" | | State the point once, positively |
| S6 no contractions | Spelled-out forms a speaker would contract | "it is", "do not", "What is" | Contract where you'd contract out loud. Mailchimp on contractions: "They give your writing an informal, friendly tone." |

S4 is about social posts. In one-to-one email, a real question helps: Boomerang's 2016 analysis of 40 million emails found that messages asking one to three questions were about 50% more likely to get a reply. That's vendor data, not a controlled study. A question that asks for a specific, answerable reply is fine in email. "What comes to mind?" never is.

## Sentence tells with research behind them (R rules)

| Rule | The shape | Evidence |
|---|---|---|
| R1 not X but Y | "Not just a tool, but a partner." / "It's not about X. It's about Y." | Wikipedia, Signs of AI writing, "Negative parallelisms". Russell et al. 2025 name "not only ... but also" among the patterns expert readers spot. Boggia 2026 (preprint) measured models using the figure about twice as often as people do in oratory, and ties it to promotional training text. |
| R2 participial tail | ", highlighting our commitment to..." | Reinhart et al. 2025: instruction-tuned models used present participial clauses at 2 to 5 times the human rate (full text, arXiv 2410.16107v2). Wikipedia, "Superficial analyses". |
| R3 copula avoidance | "serves as", "stands as", "boasts" in place of "is" or "has" | Wikipedia, Signs of AI writing |
| R4 negative listing | "No forms, no waiting, just answers." | Wikipedia, "Negative parallelisms" |
| R5 chatbot residue | "Great question!", "I hope this helps" | Wikipedia, "Communication intended for the user" |
| R6 summary close | A last paragraph that opens "The takeaway:", "In conclusion", "Bottom line" | Wikipedia (section summaries). Hootsuite's broetry definition ends with "an inspirational life lesson or universal truth". Ann Handley's chapter "Limit Moralizing". |

## Lines a reader caught by eye (C rules, December 2026)

Every check above passed these. A reader who spots AI copy on sight rejected each one in a
pair of LinkedIn posts, C6 in a live Facebook post, and C7 to C9 in a live LinkedIn post. `scripts/ai_shape.py` now fails all nine.

| Rule | Rejected line | What to write instead |
|---|---|---|
| C1 coaching opener | "Start with one job your team repeats every week." | Ask it the way a person would: "What tasks does your team repeat every week? Job postings, replies to customers." Fails any social post; fails long copy that uses it twice |
| C2 audience tail | "...still checks it before a customer sees it." | "Whoever usually writes the replies can still check them before they're sent." End on the plain action, not on who might see it |
| C3 "nobody asked" | "Those hours count, even though nobody asked for them." | Cut it. It explains a rule instead of selling anything |
| C4 department possessive | "Microsoft Support's page" | "Microsoft's support page" |
| C5 regulation in a post | "The Labor Department's hours-worked rules at 29 CFR Part 785 say, in section 785.1: ..." | Posts and ads sell the problem and what you build for it. The article keeps the sources. The reader's words: "we are trying to sell our product, not showing them we know labor laws." Social only; articles may cite |
| C6 the job "on you" | "Some I-9s come with an expiration date, and catching it is on you." | Say who does what, the way people talk: "You have to catch it." The reader's words: "nobody says 'is on you' in real life." Same family: "the onus is on", "the ball is in your court", "the buck stops with you". Every format |
| C7 "nobody" lines | "...so nobody types them in twice." "...questions nobody can answer." | Say what happens: "Approved hours go straight into payroll." The reader: it "should never be in a post." Social only |
| C8 tacked-on "instead of" | "...so payroll runs smoothly instead of raising questions nobody can answer." | End on the outcome: "...so payroll runs smoothly." The reader called the "instead of" half "the AI sounding piece." Social only |
| C9 "That means" moral | "That means fewer payroll corrections after payday." | Say the result as something that happened: "Now, the client has fewer payroll corrections after payday." Only for a real build; otherwise state the result plainly. Social only |

## What is not a tell

Don't "fix" these, and don't add errors to look human:

- **Perfect grammar, formal prose and transition words on their own.** Wikipedia lists these under "Ineffective indicators".
- **Short paragraphs on their own** (Russell et al. 2025, above).
- **Em dashes.** They are a dated sign: Wikipedia now treats overuse as a 2022 to 2026 marker. A no-em-dash house style is still a style rule worth keeping.
- **Contractions as proof.** They don't prove a person wrote something: Jakesch et al. (PNAS 2023) found readers use them as a human cue and that the cue is unreliable. Use them because people talk that way and readers hear it, not to beat a detector.

## The senior copywriter test

Run this after the checker passes. Every answer should be yes. Any no means rewrite the whole piece, not one sentence. A template with one sentence changed is still a template.

1. Does the first line give this reader something specific, in words a customer would use, instead of a generic question?
2. Could only this business have written it? Is there at least one real detail: a real task, number, place or named situation?
3. Read aloud, does it sound like one person talking to another, with contractions? (Ogilvy: "Write the way you talk. Naturally." GOV.UK: "Write conversationally.")
4. Does it explain why, instead of ordering the reader through steps?
5. Does it meet the reader where they are? Schwartz's awareness levels run from unaware of the problem to ready to buy.
6. Cut the first sentence and the last line. Is anything lost? If not, they're filler. Nielsen found concise text made pages 58% more usable.
7. Is the next step a real action and never a request for likes or comments?
8. Does it end without a moral, summary or universal truth?
9. Is it warm and moderately enthusiastic, without hype or assumed excitement? (NN/g tone research. Shopify lists "Assume merchants are excited or celebrating" under what not to do.)
10. Does its skeleton differ from the posts around it? Atlassian: "Once may amuse, but a dozen times may annoy."
11. Does every line stay inside what you actually know about the reader? No line assumes how their business runs a process ("the supervisor who ran the job signs off"), and no line promises a perfect result ("flawlessly", "every time").
12. Did the first line, the CTA and any wording the requester supplied get the same scrutiny as the body? When one line is flagged, look for the same problem everywhere else in the piece before handing it back.

## Sources

- Wikipedia, [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), WikiProject AI Cleanup, read December 2026
- Russell, Karpinska and Iyyer, [People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text](https://arxiv.org/abs/2501.15654), ACL 2025
- Reinhart et al., [Do LLMs write like humans? Variation in grammatical and rhetorical styles](https://arxiv.org/html/2410.16107v2), revised August 2025
- Boggia, [Artificial Epanorthosis](https://arxiv.org/abs/2607.21498), July 2026, single-author preprint, not peer reviewed
- Jakesch, Hancock and Naaman, [Human heuristics for AI-generated language are flawed](https://arxiv.org/abs/2206.07271), PNAS 2023
- Mailchimp Content Style Guide: [social media](https://styleguide.mailchimp.com/writing-for-social-media/), [grammar and mechanics](https://styleguide.mailchimp.com/grammar-and-mechanics/), [writing principles](https://styleguide.mailchimp.com/writing-principles/)
- Shopify, [voice and tone](https://shopify.dev/docs/apps/design/content/voice-and-tone)
- Atlassian Design System, [voice and tone](https://atlassian.design/foundations/content/voice-tone)
- GOV.UK, [right tone](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/right-tone/) and [clear language](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-language/)
- David Ogilvy, 1982 memo "How to Write", via [The Marginalian](https://www.themarginalian.org/2012/02/07/david-ogilvy-on-writing/)
- Nielsen Norman Group, [How Users Read on the Web](https://www.nngroup.com/articles/how-users-read-on-the-web/) and [The Impact of Tone of Voice on Users' Brand Perception](https://www.nngroup.com/articles/tone-voice-users/)
- Hootsuite, [Broetry](https://blog.hootsuite.com/social-media-definitions/broetry/), and Ryan Mac and Alex Kantrowitz, [BuzzFeed News on LinkedIn broetry](https://www.buzzfeednews.com/article/ryanmac/why-are-these-posts-taking-over-your-linkedin-feed-because), December 2017
- Meta, [Fighting Engagement Bait on Facebook](https://about.fb.com/news/2017/12/news-feed-fyi-fighting-engagement-bait-on-facebook/)
- Boomerang, [7 tips for getting more responses to your emails](https://blog.boomerangapp.com/2016/02/7-tips-for-getting-more-responses-to-your-emails-with-data/), 2016, vendor data
- Ann Handley, *Everybody Writes*, 2nd edition, Wiley 2022 (chapter titles)
- Eugene Schwartz, *Breakthrough Advertising*, 1966, via the [Personal MBA summary](https://personalmba.com/levels-of-awareness/)
