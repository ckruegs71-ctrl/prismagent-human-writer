# Credits and reuse

Human Writer v2.6.0 is a PrismAgent Solutions synthesis of editorial guidance, with new instructions, examples, and packaging.

- **no-ai-slop**, Peter Yang: https://github.com/petergyang/no-ai-slop . Minimal editing, voice preservation, and generic-language review informed this version. See [MIT notice](licenses/no-ai-slop-MIT.txt).
- **humanizer**, Siqi Chen: https://github.com/blader/humanizer . Pattern review and false-positive handling informed this version. See [MIT notice](licenses/humanizer-MIT.txt).
- **li-human**, supplied package with copyright 2026 Jake Schincariol: informed the separation of surface and structural review. Its code, lexicon, scoring system, and automatic rewriting pipeline are not included. Its [MIT notice](licenses/li-human-MIT.txt) is retained for attribution.
- **chad-voice**, the private voice guide PrismAgent Solutions uses for its own writing, informed the optional voice-profile approach. It is not included. Your own voice takes precedence, and no personal identities, business phone numbers, client references, or private source files are bundled.
- **watermarks-remover**, Guillaume Meyer and contributors: https://github.com/guillaumemeyer/watermarks-remover . The scripts in `scripts/` (hidden-character inspection and cleanup, and the stylometry scorer) are adapted from its clean-user-facing-text skill. PrismAgent Solutions added the fake-reveal, honesty-marker and "most people" phrase patterns to `score_stylometry.py`. See [MIT notice](licenses/watermarks-remover-MIT.txt).
- **Wikipedia, "Signs of AI writing"** (WikiProject AI Cleanup): https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing . `references/wikipedia-signs.md` is a paraphrased digest of the parts that apply outside Wikipedia, with short word lists, and records the revision it was synced to. Wikipedia text is CC BY-SA 4.0; no article text is bundled.
- **StoryScope: Investigating idiosyncrasies in AI fiction**, Jenna Russell, Rishanth Rajendhran, Chau Minh Pham, Mohit Iyyer, and John Wieting: https://arxiv.org/abs/2604.03136 . See the [research findings](references/research-findings.md) for scope and evidence.

- **Structural shapes** (`references/structural-shapes.md`, `scripts/ai_shape.py`): original PrismAgent Solutions work, added in v2.2.0 after a published post passed the phrase audit and was still read as AI; the C rules were added in v2.3.0, v2.4.0 and v2.6.0 from lines a reader rejected by eye. Its evidence comes from Wikipedia's "Signs of AI writing" (WikiProject AI Cleanup); Russell, Karpinska and Iyyer (ACL 2025); Reinhart et al. (2025); Boggia (2026 preprint); Jakesch, Hancock and Naaman (PNAS 2023); and the Mailchimp, Shopify, Atlassian and GOV.UK style guides, Nielsen Norman Group research, and Ogilvy, Handley and Schwartz. Each is listed with a link in that file. Short quotations only; no text from these sources is bundled.

The upstream authors and research institutions do not endorse this resource.

PrismAgent Solutions' original contributions are provided under the [MIT license](LICENSE.txt). Keep the applicable copyright and permission notices when redistributing substantial portions. The third-party notices retain their original copyright holders. No right to third-party trademarks or endorsement is granted.
