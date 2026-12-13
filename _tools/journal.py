#!/usr/bin/env python3
"""The Shop's shift logs, rolled into journal boxes on the bookshelf.

Reads ~/.local/share/sweatshop and writes <book>/journal/. No model call, so
the same logs always give the same journal. Nothing here is edited by hand.

    python3 -I _tools/journal.py                  write the journal boxes and their map
    python3 -I _tools/journal.py --routing        pass rate and cost, per model per kind
    python3 -I _tools/journal.py --notes          every NOTES line a contractor left
    python3 -I _tools/journal.py --questions      every question raised mid-work
    python3 -I _tools/journal.py --shift <id>     one shift, and where its raw log is
    python3 -I _tools/journal.py --self-test      prove it on a made-up data dir

A journal box is searched and read. It is never injected into a prompt, which
is what `inject: never` in its front matter tells the Shop's loader.
"""

import argparse
import collections
import datetime
import json
import pathlib
import re
import sys
import tempfile

# The same shapes the Shop's scrubber knows. A prompt should never hold one.
REDACT = [
    (re.compile(r"\b[0-9a-fA-F]{40,}\b"), "[hex]"),
    (re.compile(r"\b(?:sk-[A-Za-z0-9_\-]{12,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|eyJ[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,})"), "[key]"),
]
NOTES = re.compile(r"^\s*NOTES:\s*(.+?)\s*$", re.MULTILINE)
GENERATED = re.compile(r"^\d{4}-\d{2}(?:--part-\d+)?\.md$")
WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
# A body the loader will not cut. It reads 6,000 characters of a piece.
BODY_MAX = 5_400

NOTES_PAGE = """---
name: journal-notes
description: Session notes from any harness, oldest first. One line a session. Use when you are closing a session, or want what the journals cannot hold.
inject: never
---

# Session Notes

Hand written. The journals in this folder are what the Shop did. This is what it learned, from any harness at all.

## Format

One line a session, oldest at the bottom. A session that taught nothing writes nothing.

- DATE  HARNESS  BOOK  what was asked  what was learned, as a shelf path

## Notes
"""


def one_line(text, width):
    text = " ".join(str(text or "").split())
    for pattern, replacement in REDACT:
        text = pattern.sub(replacement, text)
    return text if len(text) <= width else text[: width - 1].rstrip() + "…"


def jsonl(path):
    out = []
    if not path.exists():
        return out
    for line in path.read_text(errors="replace").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except ValueError:
            # A corrupt line is skipped in the Shop too. It never takes the journal down.
            continue
    return out


def read_shift(data, name):
    """One shift's meta and its events, or None when it has neither."""
    folder = data / "shifts" / name
    try:
        meta = json.loads((folder / "meta.json").read_text())
    except (OSError, ValueError):
        return None
    meta.setdefault("id", name)
    return meta, jsonl(folder / "events.jsonl")


def load(data):
    shifts = []
    root = data / "shifts"
    for folder in sorted(root.iterdir()) if root.is_dir() else []:
        if folder.is_dir():
            got = read_shift(data, folder.name)
            if got:
                shifts.append(got)
    usage = jsonl(data / "usage.jsonl")
    ledger = jsonl(data / "ledger.jsonl")
    # Chronological. The created time decides, and the id breaks a tie.
    shifts.sort(key=lambda s: (s[0].get("created", ""), s[0]["id"]))
    return shifts, usage, ledger


def when(meta):
    try:
        stamp = datetime.datetime.fromisoformat(str(meta.get("created")).replace("Z", "+00:00"))
    except ValueError:
        return None
    return stamp.astimezone()


def contractor_notes(events):
    """Every NOTES line, with the unit its contractor was on."""
    owners = {}
    found = []
    for event in events:
        if event.get("t") == "work_order":
            snap = event.get("json") or {}
            units = (snap.get("order") or {}).get("units") or []
            for at, progress in enumerate(snap.get("progress") or []):
                if progress.get("contractor"):
                    owners[progress["contractor"]] = units[at]["id"] if at < len(units) else "?"
        elif event.get("t") == "assistant" and event.get("text"):
            for note in NOTES.findall(event["text"]):
                found.append({"agent": event.get("agent", "?"), "unit": owners.get(event.get("agent"), "?"), "note": one_line(note, 200)})
    return found


def summarize(meta, events, usage, ledger):
    sid = meta["id"]
    mine = [row for row in ledger if row.get("shift") == sid]
    calls = [row for row in usage if row.get("shift") == sid]
    orders = [event for event in events if event.get("t") == "work_order"]
    asked = [event for event in events if event.get("t") == "user" and not event.get("shown")]
    files = {event.get("path") for event in events if event.get("t") == "file_change" and event.get("path")}
    stops = [event for event in events if event.get("t") == "agent_stopped" and event.get("reason") not in (None, "done", "stopped by the boss")]
    questions = [event for event in events if event.get("t") == "question"]
    notes = contractor_notes(events)

    credits = sum(float((row.get("charge") or {}).get("credits") or 0.0) for row in calls)
    dollars = sum(float((row.get("charge") or {}).get("usd") or 0.0) for row in calls)
    passed = sum(1 for row in mine if row.get("passed"))
    agents = sorted({event.get("agent") for event in events if event.get("agent")})

    # A shift title is cut at 80 characters by the Shop. A Work Order holds the whole goal.
    title = str(meta.get("title") or "").strip()
    asked_text = one_line(title, 110)
    if len(title) >= 80 and not asked_text.endswith("…"):
        asked_text += "…"
    if orders:
        asked_text = one_line(((orders[-1].get("json") or {}).get("order") or {}).get("goal"), 140) or asked_text

    lines = []
    lines.append("- asked   " + (asked_text or "nothing"))
    lines.append("- where   " + one_line(str(meta.get("cwd", "?")).replace(str(pathlib.Path.home()), "~"), 80))
    if orders:
        snap = orders[-1].get("json") or {}
        units = (snap.get("order") or {}).get("units") or []
        states = collections.Counter(p.get("state") for p in snap.get("progress") or [])
        settled = ", ".join(f"{states[word]} {word}" for word in ("merged", "accepted", "failed", "stopped", "skipped") if states.get(word))
        lines.append("- order   " + ", ".join(part for part in [f"{len(units)} units", one_line(snap.get("status"), 20), settled] if part))
        estimate = float((snap.get("estimated") or {}).get("credits") or 0.0)
    else:
        estimate = 0.0
        who = ", ".join(agents) if agents else "nobody"
        lines.append(f"- order   none. {who} on the desk, {len(asked)} prompt{'s' if len(asked) != 1 else ''} from the boss")
    if mine:
        lines.append(f"- runs    {len(mine)}, {passed} passed")
    cost = f"{credits:.1f} credits in {len(calls)} call{'s' if len(calls) != 1 else ''}" if calls else "no credits spent"
    if estimate:
        cost += f", estimated {estimate:.0f}"
    if dollars:
        cost += f", and ${dollars:.2f}"
    lines.append("- cost    " + cost)
    if files:
        lines.append(f"- files   {len(files)}")
    extra = []
    if questions:
        extra.append(f"{len(questions)} question{'s' if len(questions) != 1 else ''} raised")
    if notes:
        extra.append(f"{len(notes)} NOTES line{'s' if len(notes) != 1 else ''}")
    if stops:
        extra.append(f"{len(stops)} stopped early")
    if extra:
        lines.append("- flags   " + ", ".join(extra))
    return {"lines": lines, "questions": questions, "notes": notes, "runs": len(mine)}


def book_for(cwd, maps, default):
    for prefix, book in sorted(maps, key=lambda m: -len(m[0])):
        if cwd == prefix or cwd.startswith(prefix.rstrip("/") + "/"):
            return book
    return default


def audience(shelf, book, default="shop"):
    """A private book keeps a private journal."""
    text = shelf / book / "README.md"
    if text.exists() and re.search(r"^audience:\s*private", text.read_text(errors="replace"), re.MULTILINE):
        return "private"
    return default


def write_if_changed(path, text):
    if path.exists() and path.read_text() == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return True


def box(book, audience_, title, description, body):
    return (
        f"---\nname: {re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')}\ndescription: {description}\ninject: never\n"
        f"book: {book}\nchapter: journal\naudience: {audience_}\ngenerated_by: _tools/journal.py\n---\n\n# {title}\n\n"
        "Written from the shift logs by `_tools/journal.py`. Nothing here is edited by hand. "
        "One entry a shift, oldest first. The raw log of each is at `~/.local/share/sweatshop/shifts/<id>/`.\n\n"
        + body
    )


def write_journals(shelf, shifts, usage, ledger, maps, default_book):
    groups = collections.defaultdict(list)
    for meta, events in shifts:
        stamp = when(meta)
        month = f"{stamp:%Y-%m}" if stamp else "unknown"
        groups[(book_for(meta.get("cwd", ""), maps, default_book), month)].append((stamp, meta, summarize(meta, events, usage, ledger)))

    written = []
    for (book, month) in sorted(groups):
        entries = groups[(book, month)]
        parts, current = [], []
        used = 0
        for stamp, meta, summary in entries:
            head = f"## {stamp:%Y-%m-%d %a %H:%M}  {meta['id']}" if stamp else f"## unknown  {meta['id']}"
            text = head + "\n" + "\n".join(summary["lines"]) + "\n\n"
            # The page's own heading is charged against the first entry of each part.
            if current and used + len(text) + 320 > BODY_MAX:
                parts.append(current)
                current, used = [], 0
            current.append(text)
            used += len(text)
        if current:
            parts.append(current)

        folder = shelf / book / "journal"
        shared = audience(shelf, book)
        first = f"{entries[0][0]:%Y-%m-%d}" if entries[0][0] else "unknown"
        last = f"{entries[-1][0]:%Y-%m-%d}" if entries[-1][0] else "unknown"
        names = []
        for number, part in enumerate(parts, 1):
            label = f"{month}, part {number}" if len(parts) > 1 else month
            count = len(part)
            description = one_line(f"{book} shifts, {first} to {last}. What was asked, built, and spent. Use when a task needs the history of those days.", 300)
            text = box(book, shared, f"Journal, {label}", description, "".join(part))
            name = f"{month}--part-{number:02d}.md" if len(parts) > 1 else f"{month}.md"
            names.append((name, f"Journal, {label}", f"{first} to {last}, {count} shift{'s' if count != 1 else ''}"))
            if write_if_changed(folder / name, text):
                written.append(f"{book}/journal/{name}")

        # A part whose month shrank, or whose box was renamed, goes.
        for stale in sorted(folder.glob("*.md")):
            if GENERATED.match(stale.name) and stale.name not in [name for name, _, _ in names]:
                stale.unlink()
                written.append(f"removed {book}/journal/{stale.name}")

        notes = folder / "notes.md"
        if not notes.exists():
            write_if_changed(notes, NOTES_PAGE)
            written.append(f"{book}/journal/notes.md")

        lines = [
            "---",
            f"book: {book}",
            "chapter: journal",
            f"audience: {shared}",
            "generated_by: _tools/journal.py",
            "---",
            "",
            "# journal",
            "",
            "The engineering log. One entry a shift, written from the logs by a script and never edited by hand. "
            "Use when a task needs what was asked, built, or spent on a date. "
            "A journal is searched and read on demand. It is never loaded into a prompt. "
            "An agent is named by its id on the day of the shift.",
            "",
            "## Pieces",
            "",
        ]
        for name, title, span in sorted(names, reverse=True):
            lines.append(f"- [{title}]({name}): {span}.")
        lines.append("- [Session notes](notes.md): Hand written, from any harness. Read when you are closing a session or want what the journals cannot hold.")
        if write_if_changed(folder / "README.md", "\n".join(lines) + "\n"):
            written.append(f"{book}/journal/README.md")
    return written


def routing(ledger):
    """Pass rate and cost per model per kind. No claim without its sample size."""
    groups = collections.defaultdict(list)
    for row in ledger:
        groups[(row.get("kind", "?"), row.get("model", "?"), row.get("effort") or "-")].append(row)
    print("| Kind | Model | Effort | Runs | Passed | Credits a run | Credits a pass |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    for (kind, model, effort), rows in sorted(groups.items(), key=lambda g: (g[0][0], -len(g[1]))):
        passed = sum(1 for r in rows if r.get("passed"))
        credits = sum(float((r.get("charge") or {}).get("credits") or 0.0) for r in rows)
        a_run = credits / len(rows)
        a_pass = credits / passed if passed else float("inf")
        thin = "" if len(rows) >= 8 else " (under min_samples)"
        print(f"| {kind} | {model} | {effort} | {len(rows)} | {100 * passed / len(rows):.0f}% | {a_run:.2f} | {'-' if a_pass == float('inf') else f'{a_pass:.2f}'} |{thin} |")


def show(shelf, shifts, usage, ledger, args):
    if args.routing:
        routing(ledger)
    if args.notes:
        for meta, events in shifts:
            stamp = when(meta)
            day = f"{stamp:%Y-%m-%d} " if stamp else ""
            for note in contractor_notes(events):
                print(f"{day}{meta['id']}  {note['unit']}  {note['agent']}  {note['note']}")
    if args.questions:
        for meta, events in shifts:
            for q in (e for e in events if e.get("t") == "question"):
                stamp = when(meta)
                day = f"{stamp:%Y-%m-%d %H:%M}" if stamp else "?"
                print(f"{day}  {meta['id']}  {q.get('agent', '?')}  asked  {one_line(q.get('ask'), 160)}  went with  {one_line(q.get('default'), 160)}")
    if args.shift:
        for meta, events in shifts:
            if meta["id"] == args.shift:
                stamp = when(meta)
                print(f"# {meta['id']}")
                if stamp:
                    print(f"when   {stamp:%Y-%m-%d %a %H:%M}")
                print("\n".join(summarize(meta, events, usage, ledger)["lines"]))
                kinds = collections.Counter(e.get("t") for e in events)
                print(f"log    {args.data / 'shifts' / meta['id'] / 'events.jsonl'}")
                print(f"events {', '.join(f'{n} {kind}' for kind, n in sorted(kinds.items()))}")


def self_test():
    """A made-up data dir, run twice. The journal must be the same both times."""
    home = pathlib.Path.home()
    with tempfile.TemporaryDirectory() as tmp:
        data, shelf = pathlib.Path(tmp) / "data", pathlib.Path(tmp) / "shelf"
        ledger, usage = [], []
        for n in range(30):
            sid = f"shift-test{n:04d}-00"
            folder = data / "shifts" / sid
            folder.mkdir(parents=True)
            cwd = str(home / "dev" / "afho") if n % 2 else "/tmp/scratch"
            (folder / "meta.json").write_text(json.dumps({"id": sid, "cwd": cwd, "created": f"2026-11-{1 + n % 28:02d}T18:{n:02d}:00.00Z", "title": f"Build thing {n} sk-abcdefghijklmnopqrstuvwxyz0123"}))
            events = [
                {"t": "user", "agent": "boss", "text": "do it"},
                {"t": "work_order", "json": {"status": "done", "estimated": {"credits": 10.0}, "order": {"units": [{"id": "one"}, {"id": "two"}]}, "progress": [{"state": "merged", "contractor": "c-001"}, {"state": "failed", "contractor": "c-002"}]}},
                {"t": "assistant", "agent": "c-001", "text": "done\nNOTES: the card never said where the test goes"},
                {"t": "question", "agent": "c-002", "ask": "Which file?", "default": "src/lib.rs"},
            ]
            (folder / "events.jsonl").write_text("\n".join(json.dumps(e) for e in events) + "\n{not json")
            usage.append({"shift": sid, "charge": {"credits": 2.5, "usd": 0.0}})
            ledger.append({"shift": sid, "kind": "code_small", "model": "m", "effort": "high", "charge": {"credits": 2.5}, "passed": n % 3 != 0})
        (data / "usage.jsonl").write_text("\n".join(json.dumps(r) for r in usage))
        (data / "ledger.jsonl").write_text("\n".join(json.dumps(r) for r in ledger))
        (shelf / "afho").mkdir(parents=True)
        (shelf / "afho" / "README.md").write_text("---\naudience: private\n---\n# afho\n")

        maps = [(str(home / "dev" / "afho"), "afho")]
        shifts, usage, ledger = load(data)
        assert len(shifts) == 30, "a corrupt line never takes the journal down"
        first = write_journals(shelf, shifts, usage, ledger, maps, "sweaty-shop")
        again = write_journals(shelf, shifts, usage, ledger, maps, "sweaty-shop")
        assert again == [], f"a second run writes nothing. {again}"

        shop = sorted((shelf / "sweaty-shop" / "journal").glob("*.md"))
        theirs = sorted((shelf / "afho" / "journal").glob("*.md"))
        # One box, its map, and the notes page.
        assert len(shop) == 3 and len(theirs) == 3, f"a box, a map, and notes each. {shop} {theirs}"
        text = (shelf / "sweaty-shop" / "journal" / "2026-11.md").read_text()
        assert "audience: shop" in text and "inject: never" in text
        assert "audience: private" in (shelf / "afho" / "journal" / "2026-11.md").read_text(), "a private book keeps a private journal"
        assert "sk-abcdefghijklmnopqrstuvwxyz0123" not in text and "[key]" in text, "a key shape is redacted"
        assert text.count("\n## ") == 15, text.count("\n## ")
        assert "2 units, done, 1 merged, 1 failed" in text
        assert "1 question raised, 1 NOTES line" in text
        # The body the Shop's loader would read, front matter off, cut at 6,000.
        body = text[4 + text[4:].find("\n---") + 4:].lstrip("\n")
        assert len(body) <= 6_000, f"the loader would cut this. {len(body)}"
        map_text = (shelf / "sweaty-shop" / "journal" / "README.md").read_text()
        assert "(2026-11.md)" in map_text and "[Session notes](notes.md)" in map_text
    print("journal.py self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--data", default=str(pathlib.Path.home() / ".local/share/sweatshop"))
    parser.add_argument("--shelf", default=str(pathlib.Path.home() / "dev/bookshelf"))
    parser.add_argument("--book", default="sweaty-shop", help="the book for shifts in an unmapped folder")
    parser.add_argument("--map", action="append", default=[], metavar="PREFIX=BOOK", help="shifts under PREFIX belong to BOOK")
    parser.add_argument("--routing", action="store_true")
    parser.add_argument("--notes", action="store_true")
    parser.add_argument("--questions", action="store_true")
    parser.add_argument("--shift")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        self_test()
        return
    maps = [(piece.split("=", 1)[0], piece.split("=", 1)[1]) for piece in args.map if "=" in piece]
    shelf = pathlib.Path(args.shelf).expanduser()
    shifts, usage, ledger = load(pathlib.Path(args.data).expanduser())
    show(shelf, shifts, usage, ledger, args)
    if not (args.routing or args.notes or args.questions or args.shift):
        if not shelf.is_dir():
            sys.exit(f"no bookshelf at {shelf}. Point --shelf at it.")
        for line in write_journals(shelf, shifts, usage, ledger, maps, args.book):
            print(f"wrote  {line}")


if __name__ == "__main__":
    main()
