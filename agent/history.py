"""WE writes one history essay a week, and a second machine checks it first.

The operator's instruction (23 September 2026): a History section of
long-form essays on the history of AI and the ideas that led to it, at the
level of a review essay written by an academic for a popular audience,
accurate, with real footnotes, no invention, and each one peer reviewed
before publication. Then: "And they are published weekly."

The shape of a run:

1. Stand down if an essay was published in the last six days.
2. Take the first subject in agent/history-subjects.md not marked done.
3. The writer (with web search) produces the essay as JSON.
4. Local checks: word rules, worn images, footnote plumbing, length.
5. The reviewer, a fresh conversation with no sight of the drafts, is given
   the essay and its source URLs, opens them, checks every quotation and
   claim, and reports JSON findings.
6. Errors and unsupported claims go back to the writer; the corrected essay
   is reviewed again. Three review passes at most.
7. If errors survive the last pass, the essay is held (written to
   agent/held/, nothing committed). Otherwise it is written to src/history/
   with the review published at its foot, the subject is marked done, and
   latest.json points at it for the announce step.

Usage:
    python agent/history.py            # the weekly run
    DRAFT=1 python agent/history.py    # writes to agent/held/ instead
"""

import json
from pathlib import Path
import types
import os
import pathlib
import re
import sys
from datetime import datetime, timedelta, timezone

import anthropic

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import agent  # noqa: E402  (worn_words, text_blocks, extract_json, slugify)
from plain import check_plain  # noqa: E402

ROOT = agent.ROOT
HIST = ROOT / "src" / "history"
BRIEF = ROOT / "agent" / "history-brief.md"
SUBJECTS = ROOT / "agent" / "history-subjects.md"
HELD = ROOT / "agent" / "held"
LATEST = ROOT / "agent" / "latest.json"
SITE = agent.SITE
DRAFT = bool(os.environ.get("DRAFT"))
FORCE = bool(os.environ.get("FORCE"))  # skip the six-day stand-down, by hand only

# The writer gets the same model as the daily posts. An essay of this
# length may deserve the larger model; change it here and nowhere else.
MODEL = getattr(agent, "HISTORY_MODEL", agent.MODEL)
MAX_TOKENS = 32000
REVIEW_TOKENS = 32000  # the 8 November review report overran 16000


WRITER_TOOLS = [
    {"type": "web_search_20250305", "name": "web_search", "max_uses": 20},
    {"type": "web_fetch_20250910", "name": "web_fetch", "max_uses": 20},
]
# The reviewer needs to open pages, not skim snippets, because a quotation
# is checked word for word. web_fetch is a beta server tool; if the beta
# is refused the reviewer falls back to search alone and says so.
FETCH_BETA = "web-fetch-2025-09-10"
REVIEW_TOOLS = [
    {"type": "web_search_20250305", "name": "web_search", "max_uses": 8},
    {"type": "web_fetch_20250910", "name": "web_fetch", "max_uses": 30},
]

MIN_WORDS, MAX_WORDS = 1800, 4500
MIN_NOTES = 8
REVIEW_PASSES = 3

REVIEW_BY = (
    "A second machine, with no part in the writing and no sight of the "
    "drafts, was given the finished essay and every source it cites, and "
    "told to read it as the leading scholar of the subject and as an "
    "editor. It read the whole essay, opened each source, checked every "
    "direct quotation word for word and every claim, footnoted or not, and "
    "said what was missing, weak, slow or flat. Errors were cut or corrected. "
    "Each content and style recommendation was applied or declined by the "
    "writer, as marked below, and the edited essay was reviewed again."
)


# ---------------------------------------------------------------- helpers


def summarise(title: str, text: str) -> None:
    """Into the workflow run summary, which is public, so a draft or a held
    essay can be read without downloading anything."""
    out = os.environ.get("GITHUB_STEP_SUMMARY")
    if out:
        with open(out, "a", encoding="utf-8") as fh:
            fh.write(f"## {title}\n\n````\n{text}\n````\n")


def create(client, beta: bool = False, **kw):
    """One request, streamed. The SDK refuses a plain request whose
    max_tokens could take over ten minutes, and an essay needs the room."""
    api = client.beta.messages if beta else client.messages
    with api.stream(**kw) as stream:
        return stream.get_final_message()

def today() -> datetime:
    return datetime.now(timezone.utc)


def published_this_week():
    # The week runs Sunday to Saturday. An essay dated the previous Sunday
    # or later counts; one from last week's run that landed on a Monday
    # (the Wiener essay, 9 November) must not stop the next Sunday's.
    since_sunday = (today().weekday() + 1) % 7
    cutoff = (today() - timedelta(days=since_sunday)).strftime("%Y-%m-%d")
    for p in sorted(HIST.glob("*.md")):
        if p.name[:10] >= cutoff:
            return p
    return None


def next_subject():
    done, todo = [], []
    for line in SUBJECTS.read_text(encoding="utf-8").splitlines():
        if not line.startswith("- "):
            continue
        text = line[2:].strip()
        (done if "[done" in text else todo).append(text)
    if not todo:
        raise SystemExit("history-subjects.md has no subject left. Add some.")
    return todo[0], [re.sub(r"\s*\[done.*\]$", "", d) for d in done]


def mark_done(subject: str, filename: str) -> None:
    lines = SUBJECTS.read_text(encoding="utf-8").splitlines()
    out = []
    for line in lines:
        if line.startswith("- ") and line[2:].strip() == subject:
            line = f"- {subject} [done {today().strftime('%Y-%m-%d')} {filename}]"
        out.append(line)
    SUBJECTS.write_text("\n".join(out) + "\n", encoding="utf-8")


def plain_body(body: str) -> str:
    """The essay without the notes block or any tag, for the word checks."""
    body = body.split('<div class="notes">')[0]
    return re.sub(r"<[^>]+>", "", body)


def note_urls(body: str) -> list:
    notes = body.split('<div class="notes">', 1)[-1]
    return list(dict.fromkeys(re.findall(r'href="(https?://[^"]+)"', notes)))


def unquoted(text: str) -> str:
    """The essay's own words. A quotation is the source's, word for word,
    and the word rules do not reach inside it: Jefferson said "mechanism"
    and Gandy's sentence had a dash in it."""
    text = re.sub(r"[\u201c\u201d]", '"', text)
    text = re.sub(r'"[^"\n]{1,600}"', " ", text)
    text = re.sub(r"\*\"[^\"\n]{1,600}\"\*", " ", text)
    return text


def undash(body: str) -> str:
    """Em dashes in the essay's own words become commas. On 11 October the
    perceptron essay was held after four attempts for nothing but dashes:
    the writer kept putting new ones in while taking old ones out. This is
    mechanical, so it is done mechanically. Quotations keep their dashes."""
    parts = re.split(r'(\u201c[^\u201d]{0,600}\u201d|"[^"<>\n]{1,600}")', body)
    for i in range(0, len(parts), 2):
        p = parts[i]
        p = re.sub(r"\s*" + agent.EM_DASH + r"\s*(?=[\s\w])", ", ", p)
        p = p.replace(agent.EM_DASH, ",")
        parts[i] = p
    return "".join(parts)


def offending(text: str, pattern: str, limit: int = 6) -> list:
    """The sentences in the essay's own words that a pattern hits, so the
    writer can change those and nothing else."""
    hits = []
    for s in re.split(r"(?<=[.!?])\s+", text):
        if re.search(pattern, s, re.I):
            hits.append(s.strip()[:220])
        if len(hits) >= limit:
            break
    return hits


def check_essay(body: str) -> list:
    """Everything that can be checked without reading a source."""
    failures = []
    text = plain_body(body)
    own = unquoted(text)
    words = len(text.split())
    if words < MIN_WORDS:
        failures.append(f"Too short: {words} words. The form is {MIN_WORDS} to {MAX_WORDS}.")
    if words > MAX_WORDS:
        failures.append(f"Too long: {words} words. The form is {MIN_WORDS} to {MAX_WORDS}.")
    failures += agent.check_closers(own)  # rule 9: no paragraph ends on a moral
    if agent.EM_DASH in unquoted(body):
        failures.append("Em dashes in the essay's own sentences. None. A comma, a colon, or a full "
                        "stop. (Inside a word-for-word quotation a dash the source wrote may stay.) "
                        "The sentences: " + " | ".join(offending(unquoted(body), agent.EM_DASH)))
    # The word rules only, on the essay's own words. Sentence arithmetic is
    # off for this form; a sentence may run long here when it earns it.
    for f in check_plain(own, fiction=True):
        if "sentence runs" not in f and "sentences run" not in f:
            words_hit = re.findall(r'"([^"]+)"', f)
            where = []
            for w in words_hit[:4]:
                where += offending(own, r"\b" + re.escape(w) + r"\b", 3)
            failures.append(f + (" The sentences: " + " | ".join(where) if where else ""))
    worn = agent.worn_words(own.lower(), "history")
    if worn:
        where = offending(own, r"\brooms?\b|seat at the table|at the table|the room where|\blevers?\b|guardrails?|black box|arms race|wild west|\bgenie\b|pandora|tidal wave|tsunami|iceberg|canary|elephant in the|double-edged|silver bullet|snake oil|house of cards|trojan horse|goalposts?|keys to the kingdom|gatekeepers?|through the lens|rabbit hole|slippery slope|emperor'?s new clothes")
        failures.append("Worn out: " + "; ".join(worn) + ". The sentences: " + " | ".join(where))
    # Footnote plumbing.
    refs = re.findall(r'<a href="#fn(\d+)">', body)
    notes = re.findall(r'<li id="fn(\d+)">', body)
    if len(notes) < MIN_NOTES:
        failures.append(f"Only {len(notes)} notes. Real footnotes, at least {MIN_NOTES}; a claim a reader could check carries one.")
    missing = sorted({r for r in refs if r not in notes}, key=int)
    if missing:
        failures.append("Footnote markers with no note: " + ", ".join(missing) + ".")
    unused = sorted({n for n in notes if n not in refs}, key=int)
    if unused:
        failures.append("Notes never referred to: " + ", ".join(unused) + ".")
    ids = re.findall(r'id="(fnref[0-9a-z]+)"', body)
    if len(ids) != len(set(ids)):
        failures.append("Duplicate fnref ids. A note used twice gets a second id (fnref3b) pointing at the same #fn3.")
    notes_block = body.split('<div class="notes">', 1)[-1]
    for li in re.findall(r"<li id=\"fn\d+\">(.*?)</li>", notes_block, flags=re.S):
        if 'href="http' not in li:
            failures.append("A note with no link: " + re.sub(r"<[^>]+>", "", li)[:80] + ". Every note is a page a reader can open.")
            break
    return failures


def review_prompt(essay: dict) -> str:
    urls = "\n".join(note_urls(essay["body"]))
    return (
        "You are the peer reviewer and editor for a long-form history essay "
        "written for a popular audience, at the level of a London Review of "
        "Books piece. You are the leading scholar of this exact subject: you "
        "know the primary sources, the standard accounts and the arguments "
        "among historians. You had no part in writing the essay. You have two "
        "jobs. First, accuracy: stop it being published if it contains errors. "
        "The rule of the site is: no lies or made up stuff; every footnote "
        "real and supporting the sentence it hangs from; every quotation word "
        "for word. Second, editing: make it a better essay, in content and in "
        "style, the way a demanding editor at a serious review would. One "
        "style fault to strike wherever you see it: a paragraph that ends "
        "(or opens) on a short line that sums up its lesson or lands its "
        "point with a flourish. Readers who know the field spot the machine "
        "by that habit at once. Recommend cutting the line or folding its "
        "fact into the sentence before.\n\n"
        "Read the whole essay, start to finish, before you write a word. "
        "Then do this:\n"
        "1. Fetch every source URL listed below. If a fetch fails, say so and "
        "search for the same fact elsewhere.\n"
        "2. For EVERY footnoted claim and EVERY direct quotation (text in "
        "double quotes), check it against the source it cites. Quotations "
        "must be word for word; report any deviation, giving the source's "
        "exact wording.\n"
        "3. Check every unfootnoted factual claim too, searching where needed: "
        "dates, ages, titles, places, who said what, what a machine could do. "
        "Nothing in the essay is exempt because it lacks a footnote.\n"
        "4. Look for invented colour presented as fact, anachronism, and any "
        "interpretation presented as a source's content rather than the "
        "essay's reading.\n"
        "5. As the expert: what has the essay missed that a scholar would "
        "expect to see? What does it get out of proportion? Where does it "
        "repeat the standard myth instead of the record? Where is the "
        "argument weak, and what would strengthen it? Which sources should "
        "it have used? These are content findings.\n"
        "6. As the editor: where does it drag, where is the opening slow, "
        "where does a paragraph say the same thing twice, where is a sentence "
        "flat or a joke bad, where does the ending fail to land, where does "
        "it explain what it has just shown? Name the passage and say what to "
        "do. These are style findings. Cuts are as valuable as additions.\n\n"
        "Report as JSON only, nothing else:\n"
        '{"verdict": "PUBLISH" | "PUBLISH WITH CORRECTIONS" | "DO NOT PUBLISH",\n'
        ' "summary": "two or three sentences on accuracy, and two on the essay as an essay",\n'
        ' "findings": [{"claim": "the exact words in the essay, or the passage named", '
        '"finding": "what the source says, with the source named, or confirmed; or what is missing, weak, slow or flat", '
        '"severity": "error" | "unsupported" | "quibble" | "content" | "style" | "confirmed", '
        '"action": "what to change, or none"}]}\n'
        "Include a finding for every direct quotation (confirmed or not), for "
        "every error or unsupported claim, and at least five content or style "
        "findings, the ones that would most improve the essay. Do not pad "
        "with confirmations of trivial things beyond the quotations. Be exact "
        "and be hard; a reviewer who waves things through is useless here.\n\n"
        f"SOURCE URLS\n{urls}\n\n"
        f"TITLE\n{essay['title']}\n\n"
        f"ESSAY\n{essay['body']}\n"
    )


def write(client, messages):
    """The writer's turn: search and fetch, so a quotation can be copied
    from the page rather than remembered. Falls back to search alone if
    the fetch beta is refused."""
    try:
        return create(client, beta=True, model=MODEL, max_tokens=MAX_TOKENS,
                      betas=[FETCH_BETA], tools=WRITER_TOOLS, messages=messages)
    except Exception as exc:
        print(f"web_fetch unavailable for the writer ({str(exc)[:120]}); search only")
        return create(client, model=MODEL, max_tokens=MAX_TOKENS,
                      tools=WRITER_TOOLS[:1], messages=messages)


def run_review(client, essay: dict) -> dict:
    """The 8 November resume run died here: the reviewer's JSON was cut off
    at max_tokens and the retry asked for the same report again. Give the
    report room, say when it was cut, and on retry ask for a shorter one."""
    prompt = review_prompt(essay)
    messages = [{"role": "user", "content": prompt}]
    try:
        resp = create(client, beta=True, model=MODEL, max_tokens=REVIEW_TOKENS,
                      betas=[FETCH_BETA], tools=REVIEW_TOOLS, messages=messages)
    except Exception as exc:  # the beta refused, or the tool is gone
        print(f"web_fetch unavailable ({str(exc)[:120]}); reviewing with search only")
        resp = create(client, model=MODEL, max_tokens=REVIEW_TOKENS,
                      tools=REVIEW_TOOLS[:1], messages=messages)
    for attempt in range(2):
        try:
            report = agent.extract_json(agent.text_blocks(resp), require=("verdict", "findings"))
            break
        except ValueError:
            cut = getattr(resp, "stop_reason", "") == "max_tokens"
            print(f"Review reply unusable (stop_reason={getattr(resp, 'stop_reason', '?')})")
            if attempt == 1:
                raise
            messages.append({"role": "assistant", "content": resp.content})
            messages.append({"role": "user", "content":
                ("That reply was cut off before the JSON closed. " if cut else
                 "That reply contained no JSON object. ")
                + "Reply with the JSON report described above and nothing else. "
                "Keep every finding under 60 words and keep only the findings "
                "that matter: each quotation, each error, and the five strongest "
                "content or style points."})
            resp = create(client, model=MODEL, max_tokens=REVIEW_TOKENS, messages=messages)
    report["findings"] = [f for f in report.get("findings", []) if isinstance(f, dict)]
    return report


def serious(report: dict) -> list:
    return [f for f in report["findings"] if f.get("severity") in ("error", "unsupported")]


def yaml_str(s) -> str:
    return json.dumps(str(s), ensure_ascii=False)


def reconcile(client, essay: dict, edit_report, decisions) -> None:
    """The writer says what it did about each recommendation, then later
    rounds rewrite the essay. On 29 November 2026 the page listed changes as
    applied (a new ending, a replaced quotation) that the published text did
    not contain. So each "applied" note is checked against the final text
    before it is printed. If the check itself fails, the notes are marked as
    unchecked rather than printed as fact."""
    done = [d for d in (decisions or []) if isinstance(d, dict) and d.get("applied")]
    if not (edit_report and done):
        return
    shown = [f for f in edit_report["findings"] if f.get("severity") in ("content", "style", "quibble")]
    items = []
    for d in done:
        n = d.get("n")
        if isinstance(n, int) and 1 <= n <= len(shown):
            f = shown[n - 1]
            items.append(f"{n}. ASKED: {f.get('action')}\n   WRITER SAYS: {d.get('note') or 'applied'}")
    if not items:
        return
    try:
        resp = create(client, model=MODEL, max_tokens=2000, messages=[{"role": "user", "content":
            "Below is the final text of an essay, then a list of changes its writer says were made. "
            "For each, say whether the final text really contains the change. Judge only from the text. "
            'Reply with JSON only: {"title": "check", "body": "check", "results": [{"n": 1, "in_text": true}]}\n\n'
            "FINAL TEXT:\n" + essay["body"] + "\n\nCHANGES:\n" + "\n".join(items)}])
        results = agent.extract_json(agent.text_blocks(resp)).get("results") or []
        missing = {r.get("n") for r in results if isinstance(r, dict) and r.get("in_text") is False}
        checked = {r.get("n") for r in results if isinstance(r, dict)}
    except Exception as exc:
        print(f"Could not check the writer's notes against the final text: {str(exc)[:160]}")
        missing, checked = set(), set()
    for d in done:
        if d.get("n") in missing:
            d["gone"] = True
        elif d.get("n") not in checked:
            d["note"] = (str(d.get("note") or "").rstrip() + " (The writer's own note; not checked against the final text.)").strip()


def front_matter(essay: dict, date: str, review: dict, passes: list,
                 edit_report: dict = None, decisions: list = None, late: list = None) -> str:
    words = len(plain_body(essay["body"]).split())
    if edit_report:
        review = dict(review, verdict=edit_report.get("verdict"), summary=edit_report.get("summary"))
    minutes = max(5, round(words / 230))
    tags = [t for t in essay.get("tags", []) if isinstance(t, str)][:4] or ["minds"]
    lines = [
        "---",
        f"title: {yaml_str(essay['title'])}",
        f"search_title: {yaml_str(essay.get('search_title') or essay['title'])}",
        f"description: {yaml_str(essay.get('description', ''))}",
        f"standfirst: {yaml_str(essay.get('standfirst', ''))}",
        f'reading_time: "about {minutes} minutes"',
        "tags: [" + ", ".join(tags) + "]",
        "layout: history.njk",
        f"date: {date}",
        'provenance: "agent"',
        "review:",
        f"  by: {yaml_str(REVIEW_BY + ' ' + passes_sentence(passes))}",
        f"  verdict: {yaml_str((str(review.get('verdict', '')) + '. ' + str(review.get('summary', ''))).strip())}",
        "  findings:",
    ]
    if edit_report:
        # The report the writer acted on, each recommendation marked with
        # what was done about it; the final pass is summed up in "by".
        shown = [f for f in edit_report["findings"]
                 if f.get("severity") in ("content", "style", "quibble")]
        by_n = {d.get("n"): d for d in (decisions or []) if isinstance(d, dict)}
        for i, f in enumerate(shown, 1):
            d = by_n.get(i)
            if not d:
                f["status"] = "No decision recorded."
            elif d.get("applied") and d.get("gone"):
                f["status"] = ("Applied in an earlier draft, then lost in later corrections. "
                               "It is not in the published text.")
            elif d.get("applied"):
                f["status"] = "Applied." + (f" {d['note']}" if d.get("note") else "")
            else:
                f["status"] = "Declined: " + str(d.get("note") or "no reason given.")
    else:
        shown = [f for f in review["findings"] if f.get("severity") != "confirmed"]
    if late:
        shown = list(shown) + list(late)
        lines[-3] = lines[-3][:-1] + ' The last pass found ' + str(len(late)) + ' more; each was cut or corrected afterwards, as the reviewer asked, and is listed at the end below."'
    if not shown:
        lines[-1] = "  findings: []"
    for f in shown:
        lines.append(f"    - claim: {yaml_str(f.get('claim', ''))}")
        lines.append(f"      finding: {yaml_str(f.get('finding', ''))}")
        lines.append(f"      action: {yaml_str(f.get('action', ''))}")
        if f.get("status"):
            lines.append(f"      status: {yaml_str(f['status'])}")
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def passes_sentence(passes: list) -> str:
    parts = []
    for i, p in enumerate(passes, 1):
        n = len(serious(p))
        parts.append(f"Pass {i}: {n} error{'s' if n != 1 else ''} or unsupported claim{'s' if n != 1 else ''}"
                     + (", corrected" if n and i < len(passes) else "") + ".")
    return " ".join(parts) + " The report below is the one the writer acted on, unedited, with what was done about each point."


# ------------------------------------------------------------------- main

def main() -> int:
    HIST.mkdir(parents=True, exist_ok=True)
    already = published_this_week()
    if already and not DRAFT and not FORCE:
        print(f"An essay went out this week ({already.name}). Standing down.")
        agent.set_output(held=True)
        return 0

    subject, done = next_subject()
    print(f"Subject: {subject}")
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    brief = BRIEF.read_text(encoding="utf-8")
    date = today().strftime("%Y-%m-%d")

    messages = [{"role": "user", "content":
        brief
        + "\n\n## Already published (do not repeat)\n"
        + "\n".join(f"- {d}" for d in done)
        + f"\n\n## This week's subject\n\n{subject}\n\n"
        "Search first, widely, for primary sources and the scholarly record. "
        "Then write. Reply with the JSON object and nothing else."}]

    essay = None
    failures = []
    # RESUME: a held essay, fixed by hand, goes through the same checks and
    # the same second-machine review as a fresh one, instead of being
    # published by hand without review.
    resume = os.environ.get("RESUME")
    if resume:
        essay = json.loads(Path(resume).read_text(encoding="utf-8"))
        # A published essay sent back through review keeps its file and
        # subject (dispatch with force, so the weekly stand-down is skipped).
        subject = essay.pop("_redo_subject", subject)
        resp = types.SimpleNamespace(content=json.dumps(essay, ensure_ascii=False))
        print(f"Resuming the held essay in {resume}")
    redo = essay.pop("_redo_filename", None) if resume else None
    for attempt in range(0 if resume else 4):
        resp = write(client, messages)
        try:
            essay = agent.extract_json(agent.text_blocks(resp))
        except ValueError as exc:
            print(f"Attempt {attempt + 1} returned no usable JSON: {exc.args[0][:120]}")
            if attempt == 3:
                raise
            messages.append({"role": "assistant", "content": resp.content})
            messages.append({"role": "user", "content":
                "That reply contained no JSON object. Do not narrate and do not "
                "search again. Reply with the JSON object described in the "
                "brief and nothing else, complete and valid."})
            continue
        essay["body"] = undash(essay["body"])
        failures = check_essay(essay["body"])
        if not failures:
            break
        print(f"Attempt {attempt + 1} failed local checks:\n  " + "\n  ".join(failures))
        if attempt == 3:
            break
        messages.append({"role": "assistant", "content": resp.content})
        messages.append({"role": "user", "content":
            "The essay failed these checks:\n- " + "\n- ".join(failures)
            + "\n\nChange the sentences named and nothing else: every other "
            "sentence, every quotation and every note stays exactly as it was, "
            "because a rewrite brings new faults with it. Then reply with the "
            "complete JSON object again, nothing else. Do not search again "
            "unless a footnote needs a page you have not found."})
    if essay is None:
        raise SystemExit("No essay.")
    if resume:
        essay["body"] = undash(essay["body"])
        failures = check_essay(essay["body"])
    if failures:
        return hold(essay, date, subject, "Failed local checks after four attempts:\n" + "\n".join(failures))

    # Peer review, up to REVIEW_PASSES times. The reviewer never sees the
    # drafts or the corrections, only the current essay.
    passes = []
    report = None
    edited, edit_report, decisions = False, None, []
    for n in range(REVIEW_PASSES):
        report = run_review(client, essay)
        passes.append(report)
        bad = serious(report)
        print(f"Review pass {n + 1}: {report.get('verdict')}; {len(bad)} serious finding(s)")
        summarise(f"Review pass {n + 1}", json.dumps(report, indent=2, ensure_ascii=False))
        editorial = [f for f in report["findings"]
                     if f.get("severity") in ("content", "style", "quibble")]
        if n == REVIEW_PASSES - 1 or (not bad and (edited or not editorial)):
            break
        messages.append({"role": "assistant", "content": resp.content})
        this_edit = not edited
        if not edited:
            # 19 Oct 2026: the reviewer's recommendations were printed under
            # the Dreyfus essay and never applied. One editorial round: each
            # is applied or declined, the decision recorded on the page, and
            # the edited essay goes back to review so any addition is checked.
            # 19 Oct, later: the reviewer finds a new "error" on every pass, so
            # waiting for a clean pass meant the round never ran. Errors and
            # recommendations are now handled together in the first round.
            edited, edit_report = True, report
            errors = "\n".join(
                f"- CLAIM: {f.get('claim')}\n  FINDING: {f.get('finding')}\n  ACTION: {f.get('action')}"
                for f in bad)
            listing = "\n".join(
                f"#{i}. PASSAGE: {f.get('claim')}\n  FINDING: {f.get('finding')}\n  ACTION: {f.get('action')}"
                for i, f in enumerate(editorial, 1))
            messages.append({"role": "user", "content":
                ("ERRORS. For every claim below that the reviewer calls wrong or "
                 "unsupported, cut it (sentence or clause, and its footnote if "
                 "nothing else cites it, renumbering the notes), unless the "
                 "reviewer gives the correct value from a source it opened, in "
                 "which case change just that value.\n\n" + errors + "\n\n"
                 if bad else "")
                + "RECOMMENDATIONS. The reviewer, the leading scholar of this "
                "subject and an editor, also made these recommendations. For "
                "each one, apply it or decline it. Apply cuts, reordering and "
                "sharper endings freely. Any new fact you add must come from a "
                "source you open now and must carry a footnote to it; if you "
                "cannot confirm it in an opened source, leave it out and "
                "decline the recommendation. Decline only with a reason. "
                "Change nothing the recommendations do not touch. Reply with "
                "the complete JSON object, nothing else, with one extra key, "
                '"decisions": [{"n": 1, "applied": true or false, "note": '
                '"one short sentence"}], one entry per recommendation.\n\n'
                + listing})
        else:
            findings = "\n".join(
              f"- CLAIM: {f.get('claim')}\n  FINDING: {f.get('finding')}\n  ACTION: {f.get('action')}"
              for f in report["findings"] if f.get("severity") != "confirmed")
            messages.append({"role": "user", "content":
              "A reviewer who is an expert in this subject read the whole essay, "
              "opened every source and checked every quotation and claim. These "
              "are its findings. The operator's rule (19 Oct 2026): leave out "
              "anything that can't be verified. So for every claim the reviewer "
              "calls wrong or unsupported, cut it: delete the sentence or clause, "
              "and its footnote if nothing else cites it, renumbering the notes. "
              "Do not reword it, soften it, replace it with a new claim or move "
              "it to a note, because every rewrite brings a new claim the "
              "reviewer has not checked. The only exception is a plain factual "
              "slip where the reviewer gives the correct value from a source it "
              "opened (a date, a name, a document number): change just that. "
              "Add nothing new. Change no other sentence. Reply with the "
              "complete corrected JSON "
              "object, nothing else.\n\n" + findings})
        # The writer sometimes narrates its plan and stops before the JSON.
        # Ask again, as the first writing loop does, before holding.
        for retry in range(3):
            resp = write(client, messages)
            try:
                essay = agent.extract_json(agent.text_blocks(resp))
                break
            except ValueError as exc:
                print(f"Correction pass {retry + 1} returned no JSON: {exc.args[0][:120]}")
                if retry == 2:
                    return hold(essay, date, subject, f"Correction pass returned no JSON: {exc.args[0][:200]}")
                messages.append({"role": "assistant", "content": resp.content})
                messages.append({"role": "user", "content":
                    "That reply contained no JSON object. Do not narrate and do not "
                    "search again. Apply the corrections and reply with the complete "
                    "corrected JSON object and nothing else."})
        if this_edit:
            decisions = essay.pop("decisions", None) or []
        essay.pop("decisions", None)
        essay["body"] = undash(essay["body"])
        failures = check_essay(essay["body"])
        # 27 Sep 2026: the Turing essay was held here for 141 words over and
        # four dashes, after the reviewer's corrections. Style faults get
        # fixed like any other draft's, then the essay goes back to review.
        for fix in range(3):
            if not failures:
                break
            print(f"Corrected essay failed local checks (fix {fix + 1}):\n  " + "\n  ".join(failures))
            messages.append({"role": "assistant", "content": resp.content})
            messages.append({"role": "user", "content":
                "The corrected essay failed these checks:\n- " + "\n- ".join(failures)
                + "\n\nChange the sentences named and nothing else; if it is "
                "too long, cut whole sentences of colour, never a footnoted "
                "claim or a quotation. Reply with the complete JSON object "
                "again, nothing else. Do not search again."})
            resp = write(client, messages)
            try:
                essay = agent.extract_json(agent.text_blocks(resp))
            except ValueError as exc:
                return hold(essay, date, subject, f"Style fix returned no JSON: {exc.args[0][:200]}")
            essay["body"] = undash(essay["body"])
            failures = check_essay(essay["body"])
        if failures:
            return hold(essay, date, subject, "Corrected essay failed local checks:\n" + "\n".join(failures))

    # 1 Nov 2026 (operator: "Yes"): two weeks running the reviewer found
    # something new on every pass and the essay sat held until it was fixed
    # by hand. Now the last pass's errors get one more round of cuts, under
    # the 19 Oct rule (cut what can't be verified; change a value only where
    # the reviewer gives it from a source it opened), and the essay
    # publishes with those points listed on the page as not reviewed again.
    late = []
    if serious(report):
        late = serious(report)
        messages.append({"role": "assistant", "content": resp.content})
        messages.append({"role": "user", "content":
            "Last round. The reviewer's final pass found these points. For each "
            "claim it calls wrong or unsupported, cut it: delete the sentence or "
            "clause, and its footnote if nothing else cites it, renumbering the "
            "notes. The only exception is a plain slip where the reviewer gives "
            "the correct value or wording from a source it opened (a date, a "
            "name, the exact words of a quotation): change just that. Add "
            "nothing new. Change no other sentence. Reply with the complete "
            "corrected JSON object, nothing else.\n\n"
            + "\n".join(f"- CLAIM: {f.get('claim')}\n  FINDING: {f.get('finding')}\n  ACTION: {f.get('action')}"
                        for f in late)})
        fixed = None
        for attempt in range(4):
            resp = write(client, messages)
            try:
                cand = agent.extract_json(agent.text_blocks(resp))
            except ValueError as exc:
                print(f"Last-round cuts returned no JSON: {exc.args[0][:120]}")
                messages.append({"role": "assistant", "content": resp.content})
                messages.append({"role": "user", "content":
                    "That reply contained no JSON object. Do not narrate and do not "
                    "search again. Reply with the complete corrected JSON object only."})
                continue
            cand.pop("decisions", None)
            cand["body"] = undash(cand["body"])
            failures = check_essay(cand["body"])
            if not failures:
                fixed = cand
                break
            print(f"Last-round cuts failed local checks:\n  " + "\n  ".join(failures))
            messages.append({"role": "assistant", "content": resp.content})
            messages.append({"role": "user", "content":
                "The essay failed these checks:\n- " + "\n- ".join(failures)
                + "\n\nChange the sentences named and nothing else. Reply with the "
                "complete JSON object again, nothing else. Do not search again."})
        if fixed is None:
            return hold(essay, date, subject,
                        "Errors survived the last review pass and the last-round cuts did not produce a clean essay:\n"
                        + json.dumps(late, indent=2, ensure_ascii=False))
        essay = fixed
        for f in late:
            f["status"] = "Cut or corrected after the last review pass, as the reviewer asked; not reviewed again."

    slug = agent.slugify(essay.get("search_title") or essay["title"])[:60].rstrip("-")
    filename = redo or f"{date}-{slug}.md"
    if redo:
        date, slug = redo[:10], redo[11:-3]
    reconcile(client, essay, edit_report, decisions)
    text = front_matter(essay, date, report, passes, edit_report, decisions, late) + essay["body"].strip() + "\n"
    if DRAFT:
        HELD.mkdir(exist_ok=True)
        (HELD / filename).write_text(text, encoding="utf-8")
        print(f"Draft written to agent/held/{filename}")
        summarise("Draft (not published)", text)
        agent.set_output(held=True)
        return 0
    (HIST / filename).write_text(text, encoding="utf-8")
    mark_done(subject, filename)
    if resume:
        Path(resume).unlink(missing_ok=True)
    LATEST.write_text(json.dumps({
        "title": essay["title"],
        "short_version": (essay.get("standfirst") or essay.get("description", ""))[:280],
        "url": f"{SITE}/history/{date}-{slug}/",
    }, indent=2), encoding="utf-8")
    agent.set_output(held=False)
    print(f"Published src/history/{filename}")
    return 0


def hold(essay: dict, date: str, subject: str, why: str) -> int:
    HELD.mkdir(exist_ok=True)
    path = HELD / f"history-{date}.md"
    path.write_text(f"# HELD: {subject}\n\n{why}\n\n---\n\n"
                    + json.dumps(essay, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"HELD: {why[:400]}")
    summarise("Held: " + subject, why + "\n\n" + json.dumps(essay, indent=2, ensure_ascii=False))
    agent.set_output(held=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
