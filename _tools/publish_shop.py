#!/usr/bin/env python3
"""The Shop's own docs, from the repo to the bookshelf.

One source. Edit in the repo, run this, and the shelf holds a copy.

    .agents/manual/*.md   ->  sweaty-shop/manual/    how the Shop works
    .agents/build/*.md    ->  sweaty-shop/build/     how the Shop is built

It writes the maps of the manual and the build chapters from the `description`
line of each piece. Staff and memory are independent bookshelf data, edited
there directly. When the repo and the shelf disagree, the repo wins.

It is also the check. It refuses a piece with no description, a piece the Shop's
loader would cut, and an index over its line limit.

    python3 -I _tools/publish_shop.py             copy what changed, drop what went away
    python3 -I _tools/publish_shop.py --check     list what drifted, exit 1 if anything did
    python3 -I _tools/publish_shop.py --self-test
"""

import argparse
import pathlib
import re
import sys
import tempfile

# The loader reads 6,000 characters of a piece, and AGENTS.md must stay under this.
PIECE_MAX = 6_000
INDEX_LINES = 65
CHAPTERS = {"manual": "How the Shop works, for anyone working under it.", "build": "How the Shop is built, for anyone changing it."}
STAFF_INTRO = "The floor protocol and one guide a member of staff."


def front(text):
    """The front matter as a dict, and the body the Shop's loader would read."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---", 4)
    if end < 0:
        return {}, text
    meta = {}
    for line in text[4:end].splitlines():
        key, _, value = line.partition(":")
        if _ and not key.startswith(" "):
            meta[key.strip()] = value.strip().strip('"')
    return meta, text[end + 4:].lstrip("\n")


def sources(shop):
    """Every (shelf path, source path), the repo's own layout mirrored onto the book."""
    out = []
    for chapter in sorted(CHAPTERS):
        for path in sorted((shop / ".agents" / chapter).glob("*.md")):
            out.append((f"sweaty-shop/{chapter}/{path.name}", path))
    return out


def map_page(chapter, rows):
    lines = [
        "---",
        "book: sweaty-shop",
        f"chapter: {chapter}",
        "audience: shop",
        "generated_by: _tools/publish_shop.py",
        "---",
        "",
        f"# {chapter}",
        "",
        CHAPTERS[chapter] + " Read the piece that matches the task and nothing else.",
        "",
        f"One source, the Shop repo at `.agents/{chapter}/`. When the repo and this copy disagree, the repo wins.",
        "",
        "## Pieces",
        "",
    ]
    for name, description in rows:
        lines.append(f"- [{name}]({name}.md): {description}")
    return "\n".join(lines) + "\n"


def build(shop, shelf):
    """The whole set the shelf should hold. Raises on anything that breaks a rule."""
    shop, shelf = pathlib.Path(shop).expanduser(), pathlib.Path(shelf).expanduser()
    if not (shop / ".agents").is_dir():
        sys.exit(f"no Shop at {shop}. Point --shop at the repo.")
    want = {}
    rows = {chapter: [] for chapter in CHAPTERS}
    problems = []
    for target, source in sources(shop):
        text = source.read_text()
        meta, body = front(text)
        name = source.stem
        if "description" not in meta or not meta["description"]:
            problems.append(f"{source.relative_to(shop)} has no description line, so no map can say when to read it")
        if len(body) > PIECE_MAX:
            problems.append(f"{source.relative_to(shop)} is {len(body)} characters. The loader cuts a piece at {PIECE_MAX}. Split it at the source")
        chapter = source.relative_to(shop / ".agents").parts[0] if source.is_relative_to(shop / ".agents") else None
        if chapter in rows:
            rows[chapter].append((name, meta.get("description", "")))
        want[target] = text
    for chapter, pieces in rows.items():
        if pieces:
            want[f"sweaty-shop/{chapter}/README.md"] = map_page(chapter, sorted(pieces))
    index = shop / "AGENTS.md"
    if index.exists():
        count = len(index.read_text().splitlines())
        if count > INDEX_LINES:
            problems.append(f"AGENTS.md is {count} lines. The invariant says under {INDEX_LINES}")
    if problems:
        sys.exit("\n".join(f"refused  {problem}" for problem in problems))
    return shop, shelf, want


def compare(shelf, want):
    """What is missing, what is stale, and what has no source any more."""
    missing, stale, extra = [], [], []
    for target, text in sorted(want.items()):
        path = shelf / target
        if not path.exists():
            missing.append(target)
        elif path.read_text() != text:
            stale.append(target)
    for chapter in ("sweaty-shop/manual", "sweaty-shop/build"):
        for path in sorted((shelf / chapter).rglob("*.md")) if (shelf / chapter).is_dir() else []:
            name = path.relative_to(shelf).as_posix()
            if name not in want:
                extra.append(name)
    return missing, stale, extra


def publish(shop, shelf, check):
    shop, shelf, want = build(shop, shelf)
    missing, stale, extra = compare(shelf, want)
    did = []
    for target in missing + stale:
        if check:
            did.append(f"{'missing' if target in missing else 'stale'}   {target}")
            continue
        path = shelf / target
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(want[target])
        did.append(f"{'wrote' if target in missing else 'rewrote'}  {target}")
    for target in extra:
        if check:
            did.append(f"no source  {target}")
        else:
            (shelf / target).unlink()
            did.append(f"removed  {target}")
    return did


def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        shop, shelf = pathlib.Path(tmp) / "shop", pathlib.Path(tmp) / "shelf"
        (shop / ".agents/manual").mkdir(parents=True)
        (shop / ".agents/build").mkdir(parents=True)
        (shelf / "staff/grace").mkdir(parents=True)
        (shop / "AGENTS.md").write_text("# index\n")
        (shop / ".agents/manual/z-last.md").write_text("---\nname: z-last\ndescription: Use last.\n---\n\n# Last\n")
        (shop / ".agents/manual/a-first.md").write_text("---\ndescription: Use first.\n---\n\n# First\n")
        (shop / ".agents/build/architecture.md").write_text("---\ndescription: Use when changing the Shop.\n---\n\n# Architecture\n")
        (shelf / "staff/grace/README.md").write_text("independent roster data\n")

        assert publish(shop, shelf, False), "the first run writes"
        assert publish(shop, shelf, False) == [], "and the second writes nothing"
        assert publish(shop, shelf, True) == [], "and nothing drifted"
        page = (shelf / "sweaty-shop/manual/README.md").read_text()
        rows = [line for line in page.splitlines() if line.startswith("- [")]
        assert [row.split("]")[0][3:] for row in rows] == ["a-first", "z-last"], "the map is alphabetical"
        assert "generated_by: _tools/publish_shop.py" in page
        assert (shelf / "staff/grace/README.md").read_text() == "independent roster data\n", "publishing never touches independent staff data"

        (shop / ".agents/manual/a-first.md").write_text("---\ndescription: Use first.\n---\n\n# First\n\nChanged.\n")
        (shop / ".agents/manual/z-last.md").unlink()
        report = publish(shop, shelf, True)
        assert any("stale   sweaty-shop/manual/a-first.md" in line for line in report), report
        assert any("no source  sweaty-shop/manual/z-last.md" in line for line in report), report
        publish(shop, shelf, False)
        assert not (shelf / "sweaty-shop/manual/z-last.md").exists(), "a copy with no source goes"

        (shop / ".agents/manual/a-first.md").write_text("# No front matter\n")
        try:
            publish(shop, shelf, False)
            raise AssertionError("a piece with no description was published")
        except SystemExit as error:
            assert "no description" in str(error), error
        (shop / ".agents/manual/a-first.md").write_text("---\ndescription: Use first.\n---\n\n" + "x" * 6_001 + "\n")
        try:
            publish(shop, shelf, False)
            raise AssertionError("a piece the loader would cut was published")
        except SystemExit as error:
            assert "Split it" in str(error), error
        (shop / ".agents/manual/a-first.md").write_text("---\ndescription: Use first.\n---\n\n# First\n")
        (shop / "AGENTS.md").write_text("\n".join(f"{n} line" for n in range(66)))
        try:
            publish(shop, shelf, False)
            raise AssertionError("an index over the line limit was published")
        except SystemExit as error:
            assert "65" in str(error), error
    print("publish_shop.py self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--shop", default=str(pathlib.Path.home() / "dev/sweaty-shop"))
    parser.add_argument("--shelf", default=str(pathlib.Path.home() / "dev/bookshelf"))
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    did = publish(args.shop, args.shelf, args.check)
    for line in did:
        print(line)
    if args.check:
        sys.exit(1 if did else 0)


if __name__ == "__main__":
    main()
