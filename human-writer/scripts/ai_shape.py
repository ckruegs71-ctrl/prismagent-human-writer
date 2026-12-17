"""Structural AI-writing checks: the shapes a word list can't see.

WHY THIS EXISTS. In December 2026 a reader who spots AI copy on sight flagged this
live social post as AI-written, the "Then name the person" line most of all:

    Which of your forms has its own deadline?

    Pick one.

    Put its due date on a calendar the day the work starts, not the day before it is due.

    Then name the person who confirms it was done.

    What is the first form that comes to mind?

The phrase audit (inspect_text.py) scored it CLEAN, so it was published. Every tell in it is a shape, not a
word: a question opener, a two-word order standing alone as a paragraph, a ladder of
one-line instructions, the "name the person who" assignment move, a tacked-on "not X"
contrast, zero contractions, and a closing engagement question. This module checks
those shapes. Every post a reader flags belongs in references/structural-shapes.md
as a must-fail case.

Each rule returns (rule_id, message). Social posts get every rule. Long-form copy
(newsletters, articles) gets only the rules that hold at length.
"""

import re

# Text inside quotation marks is a source's words, not ours. Blank it before judging
# contractions or constructions, so a quoted regulation can't fail a post.
_QUOTED = re.compile(r"\"[^\"\n]*\"|“[^”\n]*”")
_URL = re.compile(r"https?://\S+|\b\w+\.(?:com|org|gov|net)\S*")

_IMPERATIVE_VERBS = (
    "pick choose make start write list name put look check ask try give set keep stop "
    "find grab take open pull add mark assign map note jot circle schedule book call "
    "text email decide fix think imagine picture count block use save send collect route"
).split()
_IMP = r"(?:%s)" % "|".join(_IMPERATIVE_VERBS)

# Expanded forms people almost always contract in speech. Matched outside quotes.
_EXPANDABLE = re.compile(
    r"(?i)\b(?:it is|that is|there is|what is|who is|here is|do not|does not|did not|"
    r"is not|are not|was not|were not|will not|would not|could not|should not|"
    r"cannot|can not|have not|has not|had not|you are|we are|they are|i am|you will|"
    r"we will|i will|you would|i would|we would|you have|we have|i have|let us)\b")
_CONTRACTION = re.compile(r"(?i)\b\w+(?:'|’)(?:s|t|re|ll|ve|d|m)\b")

_ASSIGN_MOVE = [
    # "Then name the person who confirms it was done." / "Name who does the work."
    re.compile(r"(?i)\b(?:then\s+)?name\s+(?:the\s+)?(?:person|people|someone|owner|who)\b"),
    # "Then give each reminder an owner." / "assign an owner"
    re.compile(r"(?i)\b(?:give|assign)\s+(?:each|every|it|them|that|the)?\s*\w*\s*(?:an?\s+)?owner\b"),
    re.compile(r"(?i)\bwho\s+confirms\s+(?:it|that|the work)\b"),
]

# S2b. The stock "who stays in charge" line, caught by a copywriter review in December 2026
# and found in nearly every piece of six weeks of one brand's copy: "A person approves the
# hours and decides every correction." / "have a person read it". Fails any social post;
# fails long form when used twice (say it once, in the situation's own words).
_STOCK_PERSON = re.compile(
    r"(?i)\b(?:a (?:person|human) (?:approves|decides|reads|reviews|checks|signs off)|"
    r"have (?:a|one) (?:person|human) (?:read|review|check|approve|sign off))\b")

# "A reminder tells someone a date is coming. It does not tell you the work is finished."
_DEFINE_THEN_DENY = re.compile(
    r"(?i)\b(?:is|does|tells|means|shows|gives)\b[^.!?]{3,90}[.!?]\s+"
    r"(?:it|that|this)\s+(?:does not|doesn't|is not|isn't|won't|will not)\b"
    r"(?!\s+(?:legal|tax|financial|medical|investment)\s+advice)")
# "the day the work starts, not the day before it is due" tacked onto an order.
_TACKED_NOT = re.compile(r"(?i),\s+not\s+(?:the|a|an|your|when|before|after|just)\b[^.!?]{0,60}[.!?]")

_ENGAGEMENT_CLOSE = re.compile(
    r"(?i)(?:\bcomes? to mind\b|\btell (?:us|me) (?:below|in the comments)\b|"
    r"\bcomment below\b|\bdrop (?:it|a comment|yours) below\b|\bwhich .{0,40} did you think of\b|"
    r"\bwhat(?:'s| is) the first\b|\bwho confirms yours\b|\bshare yours\b)")

# R rules: sentence-level tells with published research behind them (sources in
# references/structural-shapes.md). Measured against six weeks of published social posts,
# newsletters and articles in December 2026: zero hits outside quoted sources.
# R1. "Not just X but Y" / "It's not X, it's Y": epanorthosis. Wikipedia "Signs of AI
# writing" 3.3 (negative parallelisms); Russell et al. 2025; Boggia 2026 (about 2x the human
# rate in promotional prose).
_EPANORTHOSIS = re.compile(
    r"(?i)(?:(?:\bnot|n[’']t) (?:just|only|merely) [^.?!]{1,60}?\b(?:but|it's|it is)\b|"
    r"it(?:'s| is) not (?:about )?[^.?!]{1,50}?[,.;]\s*it(?:'s| is)\b)")
# R2. Participial tail that pretends to analyze: ", highlighting...". Reinhart et al. 2025
# (present participial clauses at 2 to 5x the human rate); Wikipedia 2.3.
_PARTICIPIAL_TAIL = re.compile(
    r"(?i),\s+(?:highlighting|underscoring|emphasizing|showcasing|reflecting|signaling|"
    r"cementing|solidifying|fostering)\b")
# R3. Copula avoidance: "serves as" instead of "is". Wikipedia 3.2.
_COPULA = re.compile(r"(?i)\b(?:serves as|stands as|boasts|functions as)\b")
# R4. Negative listing: "No forms, no waiting, just answers." Wikipedia 3.3.
_NEG_LIST = re.compile(r"(?i)\bno \w+, no \w+,? (?:just|only)\b")
# R5. Chatbot residue. Wikipedia 5.1.
_RESIDUE = re.compile(r"(?i)\b(?:i hope this helps|great question|certainly!|"
                      r"let me know if you have any)\b")
# R6. A closing paragraph that opens as a summary or moral. Wikipedia (section summaries);
# Hootsuite "broetry" step 5; Handley "Limit Moralizing". Warn-only in long form.
_SUMMARY_OPEN = re.compile(
    r"(?i)^(?:in summary|in conclusion|in short|overall,|ultimately,|bottom line|the bottom line|"
    r"the lesson|the takeaway|the key takeaway|remember:|the moral)\b")

# C rules: lines a reader flagged by eye in December 2026, after every other check had
# passed them. "Nobody says that."
# C1. Coaching opener: "Start with one job your team repeats." Social: any use. Long form:
# twice or more.
_START_WITH = re.compile(r"(?i)^(?:so,?\s+|first,?\s+)?(?:start|begin) (?:with|by)\b")
# C2. The audience tail: "...checks it before a customer sees it." Every format.
_SEES_IT = re.compile(
    r"(?i)\bbefore (?:a|the|your|any)?\s*(?:customer|client|anyone|anybody|someone|buyer|"
    r"reader|patient|guest)s? (?:sees|reads|gets|hears) (?:it|them|that|this)\b")
# C3. "...even though nobody asked for them." Every format.
_NOBODY_ASKED = re.compile(
    r"(?i)\b(?:even though|whether or not|whether) no(?:body|one|\s+one)? (?:asked|requested)\b|"
    r"\beven though (?:no one|nobody) asked\b")
# C4. A department as the possessive: "Microsoft Support's page". Say "Microsoft's
# support page". Every format.
_DEPT_POSSESSIVE = re.compile(r"\b[A-Z][A-Za-z]+ (?:Support|Help|Docs|Learn)['’]s\b")
# C5. A regulation quoted or cited in a social post. The reader's words: "we are trying to
# sell our product, not showing them we know labor laws." The article keeps its sources;
# posts sell. Social only.
_REG_CITE = re.compile(
    r"(?i)(?:\b\d+\s*CFR\b|\bC\.F\.R\.|\bU\.S\.C\.|§|\bsection \d+(?:\.\d+)+\b|"
    r"\bpart \d{3}\b|\bhandbook for employers\b|\bM-274\b|"
    r"\b(?:USCIS|IRS|OSHA|FTC|EEOC|DOL|CFPB|HUD|Department of Labor|Labor Department|"
    r"Federal Register)\b[^.\n]{0,80}(?:says|states|requires|reads|:)\s*[\"“])")
# C6. Putting the job "on you": "Some I-9s come with an expiration date, and catching it is
# on you." Nobody talks like that. Say who does what: "You have to catch it." Same family:
# "the onus is on", "the ball is in your court", "the buck stops with you". Every format.
_ON_YOU = re.compile(
    r"(?i)(?:\b(?:is|are|falls?|rests?|lands?|sits?)|['’]s)\s+(?:squarely\s+|entirely\s+|all\s+|really\s+)?"
    r"on\s+(?:you|your\s+shoulders)\b|"
    r"(?:\b(?:is|are|falls?|rests?|lands?)|['’]s)\s+(?:squarely\s+|entirely\s+)?on\s+(?:the\s+)?"
    r"(?:employer|owner|business\s+owner|manager)s?(?=\s*(?:[.,;:!?]|$|to\b))|"
    r"\bthe\s+onus\b|\bball['’]?s?\s+(?:is\s+)?in\s+your\s+court\b|\bbuck\s+stops\s+with\s+you\b")
# C7. "Nobody"/"no one" in a social post: "so nobody types them in twice", "questions
# nobody can answer", "Nobody has to guess". A reader, December 2026: it "screams AI" and "should
# never be in a post". Hundreds of uses across six months of one brand's posts: a habit, not a phrase. Say what
# happens instead: "approved hours go straight into payroll." Social only.
_NOBODY = re.compile(r"(?i)\b(?:nobody|no\s+one|no-one)(?:['’]s)?\b")
# C8. A tacked-on "instead of...": "so payroll runs smoothly instead of raising questions".
# The reader: the "instead of" half "is the AI sounding piece". End on the outcome. Social only.
_INSTEAD_OF = re.compile(r"(?i)\binstead\s+of\b")
# C9. A one-sentence "That means..." paragraph as the moral: "That means fewer payroll
# corrections after payday." The reader's version: "Now, the client has fewer payroll corrections
# after payday." (only for a real build; otherwise state the result plainly). Social only.
_MEANS_CLOSE = re.compile(r"(?i)^(?:that|this|which|it\s+all)\s+means\b")



def _clean(text):
    text = _URL.sub(" ", text)
    return _QUOTED.sub(" \"\" ", text)


def _paragraphs(text):
    paras = []
    for block in re.split(r"\n\s*\n", text.strip()):
        b = block.strip()
        if not b:
            continue
        if re.fullmatch(r"(?:#\w+\s*)+", b):          # hashtag line
            continue
        if re.match(r"(?i)^(?:suggested visual|https?://)", b):
            continue
        paras.append(b)
    return paras


def _sentences(text):
    return [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]


def _words(s):
    return re.findall(r"[A-Za-z0-9'’$%-]+", s)


def check_post(text, long_form=False):
    """Return a list of (rule, message) for one post or one long piece."""
    out = []
    clean = _clean(text)
    paras = _paragraphs(clean)
    lines = [ln.strip() for p in paras for ln in p.splitlines() if ln.strip()]

    # S1. A bare order standing alone: "Pick one." "Make a list."
    if not long_form:
        for p in paras:
            ws = _words(p)
            if len(ws) <= 5 and re.match(r"(?i)^\s*(?:then\s+|now\s+)?%s\b" % _IMP, p) \
                    and p.rstrip().endswith("."):
                out.append(("S1-bare-order", "a short order stands alone as a paragraph: %r" % p))

    # S2. The assignment move: "Then name the person who...", "give each X an owner".
    for rx in _ASSIGN_MOVE:
        m = rx.search(clean)
        if m:
            out.append(("S2-assign-move", "the 'name the person / give it an owner' move: %r"
                        % clean[max(0, m.start() - 20):m.end() + 30].strip()))
            break

    hits = _STOCK_PERSON.findall(clean)
    if hits and (not long_form or len(hits) >= 2):
        out.append(("S2b-stock-person-line", "the stock 'a person decides X' line, %d time(s): %r"
                    % (len(hits), hits[0])))

    # S3. A ladder of one-line orders or one-sentence paragraphs.
    if not long_form:
        run = best = 0
        for ln in lines:
            if len(_words(ln)) <= 12 and re.match(r"(?i)^\s*(?:then\s+)?%s\b" % _IMP, ln):
                run += 1
                best = max(best, run)
            else:
                run = 0
        if best >= 2:
            out.append(("S3-order-ladder", "%d one-line orders in a row" % best))
        # The same ladder written inside one paragraph: "Pick one job you repeat. Write
        # that prompt once, with care. Save the version that worked..."
        run = best = 0
        for s in _sentences(" ".join(lines)):
            if re.match(r"(?i)^\s*(?:then\s+|and\s+)?%s\b" % _IMP, s):
                run += 1
                best = max(best, run)
            else:
                run = 0
        if best >= 3:
            out.append(("S3-sentence-ladder", "%d orders in a row, sentence after sentence" % best))
        short_paras = [p for p in paras if len(_sentences(p)) == 1 and len(_words(p)) <= 14]
        if len(paras) >= 4 and len(short_paras) / len(paras) >= 0.75:
            out.append(("S3-one-line-paragraphs", "%d of %d paragraphs are one short sentence"
                        % (len(short_paras), len(paras))))

    # S4. Question bookends and engagement-bait closers.
    if not long_form and paras:
        first, last = paras[0], paras[-1]
        last_sent = _sentences(last)[-1] if _sentences(last) else last
        if last_sent.rstrip().endswith("?"):
            if first.rstrip().endswith("?"):
                out.append(("S4-question-bookends", "opens and closes on a question: %r ... %r"
                            % (first[:60], last_sent[:60])))
            else:
                out.append(("S4-closing-question", "ends on an engagement question: %r"
                            % last_sent[:80]))
    m = _ENGAGEMENT_CLOSE.search(clean)
    if m:
        out.append(("S4-engagement-bait", "engagement-bait line: %r"
                    % clean[max(0, m.start() - 30):m.end() + 10].strip()))

    # S5. Define-then-deny and tacked-on "not X" contrasts.
    m = _DEFINE_THEN_DENY.search(clean)
    if m:
        out.append(("S5-define-then-deny", "'X does Y. It does not Z.' contrast: %r"
                    % m.group(0)[:120]))
    m = _TACKED_NOT.search(clean)
    if m:
        out.append(("S5-tacked-not", "a 'not X' contrast tacked onto a sentence: %r"
                    % m.group(0)[:100]))

    # S6. No contractions where a person would use them.
    expanded = _EXPANDABLE.findall(clean)
    contracted = _CONTRACTION.findall(clean)
    if len(expanded) >= 2 and len(expanded) > len(contracted):
        out.append(("S6-no-contractions", "%d spelled-out forms a person would contract "
                    "(%s) against %d contractions" % (len(expanded),
                    ", ".join(sorted(set(e.lower() for e in expanded))[:5]), len(contracted))))

    # R1-R5. Research-backed sentence tells, every format.
    for rule, rx, label in (
            ("R1-not-x-but-y", _EPANORTHOSIS, "'not just X but Y' / 'it's not X, it's Y'"),
            ("R2-participial-tail", _PARTICIPIAL_TAIL, "', highlighting...' tail"),
            ("R3-copula-avoidance", _COPULA, "'serves as' / 'boasts' for 'is' or 'has'"),
            ("R4-negative-listing", _NEG_LIST, "'no X, no Y, just Z'"),
            ("R5-chatbot-residue", _RESIDUE, "chatbot line")):
        m = rx.search(clean)
        if m:
            out.append((rule, "%s: %r" % (label, clean[max(0, m.start() - 20):m.end() + 30].strip())))

    # C1-C9. Reader-flagged lines, December 2026.
    starts = [s for s in _sentences(" ".join(lines)) if _START_WITH.match(s)]
    if starts and (not long_form or len(starts) >= 2):
        out.append(("C1-start-with", "coaching opener 'Start with...': %r" % starts[0][:80]))
    for rule, rx, label in (
            ("C2-sees-it-tail", _SEES_IT, "'before a customer sees it' tail"),
            ("C3-nobody-asked", _NOBODY_ASKED, "'even though nobody asked' line"),
            ("C4-department-possessive", _DEPT_POSSESSIVE, "department as possessive"),
            ("C6-on-you", _ON_YOU, "'is on you' burden line")):
        m = rx.search(clean)
        if m:
            out.append((rule, "%s: %r" % (label, clean[max(0, m.start() - 20):m.end() + 20].strip())))
    if not long_form:
        # Checked on the raw text: the quote itself is the problem, so it is not blanked.
        m = _REG_CITE.search(_URL.sub(" ", text))
        if m:
            out.append(("C5-regulation-in-social", "a regulation cited in a social post: %r"
                        % m.group(0)[:80]))
        # C7-C9. Reader-flagged lines, December 2026.
        for rule, rx, label in (("C7-nobody", _NOBODY, "'nobody/no one' line"),
                                ("C8-instead-of", _INSTEAD_OF, "tacked-on 'instead of' contrast")):
            m = rx.search(clean)
            if m:
                out.append((rule, "%s: %r" % (label, clean[max(0, m.start() - 40):m.end() + 30].strip())))
        for p in paras:
            if _MEANS_CLOSE.match(p) and len(_sentences(p)) <= 1:
                out.append(("C9-that-means-close", "a one-line 'That means...' moral: %r" % p[:80]))
                break

    # R6. Summary or moral opening a closing paragraph (or any paragraph in long form).
    targets = paras if long_form else paras[-1:]
    for p in targets:
        if _SUMMARY_OPEN.match(p):
            out.append(("R6-summary-close", "a paragraph opens as a summary or moral: %r" % p[:80]))
            break

    return out


def split_posts(raw):
    """Split facebook.md / instagram.md / linkedin.md into (label, body) by POST n heads."""
    heads = list(re.finditer(r"(?m)^\s*(?:#{1,4}\s*)?(?:POST|CAPTION)\s+(\d+)\b[^\n]*\n", raw))
    posts = []
    for i, h in enumerate(heads):
        body = raw[h.end():heads[i + 1].start() if i + 1 < len(heads) else len(raw)]
        body = re.split(r"(?mi)^\s*SUGGESTED VISUAL:", body)[0]
        posts.append(("POST %s" % h.group(1), body.strip()))
    return posts


def _main(argv):
    """CLI: python scripts/ai_shape.py FILE [--long]. Exit 1 on any finding."""
    import json
    import sys
    if not argv:
        print("usage: ai_shape.py FILE [--long]")
        return 2
    text = open(argv[0], encoding="utf-8").read()
    long_form = "--long" in argv
    posts = split_posts(text) if not long_form else []
    if not posts:
        posts = [("whole file", text)]
    found = []
    for label, body in posts:
        for rule, msg in check_post(body, long_form=long_form):
            found.append({"where": label, "rule": rule, "detail": msg})
    print(json.dumps({"path": argv[0], "findings": found}, indent=1))
    return 1 if found else 0


if __name__ == "__main__":
    import sys
    raise SystemExit(_main(sys.argv[1:]))
