#!/usr/bin/env python3
"""Import the zcode per-project memory stores into the bookshelf.

Rules of the shelf (see ../README.md):
  - every book is a folder
  - the map is README.md at the top level of every book folder and chapter folder
  - pieces are small and copied byte for byte
  - a piece over SPLIT_AT characters is split at its level-2 headings

Idempotent. Re-running rewrites the maps and every piece this script owns.
Books marked HAND keep a hand-written README.md at their top level.

Usage:
  python3 -I import_zcode_memories.py --list   # show where every file lands
  python3 -I import_zcode_memories.py          # write
"""

import argparse
import datetime
import re
import sys
from pathlib import Path

PROJECTS = Path.home() / ".zcode" / "cli" / "memories" / "projects"
ROOT = Path(__file__).resolve().parent.parent
SPLIT_AT = 6000
IMPORTED_ON = datetime.date.today().isoformat()

# store key -> prefix of the store directory under PROJECTS
STORES = {
    "JH": "jobhunt-",
    "VOL": "volat-",
    "TS": "trade-slop-",
    "AFHO": "testy-token-",
    "PLT": "plotter-",
    "MAL": "malware-evidence-",
    "PPR": "power-packs-remix-",
    "SCR": "screener-",
    "SC": "1796605398936-",
    "PASS": "889afbb9-",
    "DEF": "default-",
    "SS": "sweaty-shop-",
}

# store -> book that receives anything the rules below do not place
DEFAULT_BOOK = {
    "JH": "jobhunt",
    "VOL": "volat",
    "TS": "trade-slop",
    "AFHO": "afho",
    "PLT": "plotter",
    "MAL": "malware-evidence",
    "PPR": "power-packs-remix",
    "SCR": "screener",
    "SC": "kev",
    "PASS": "passport-nft",
    "DEF": "kev",
    "SS": "sweaty-shop",
}

# book -> shelf entry. map: "script" writes the book README, "hand" keeps yours.
BOOKS = {
    "afho": dict(
        title="AFHO", kind="project", audience="shop", map="script",
        blurb="Solana DeFi protocol. Launch, authorities, programs, oracles, frontend, brand.",
    ),
    "volat": dict(
        title="Volat", kind="project", audience="shop", map="script",
        blurb="Solana volatility project and the Quasar framework notes.",
    ),
    "trade-slop": dict(
        title="Trade Slop", kind="project", audience="shop", map="script",
        blurb="Token launch research and scanner conclusions.",
    ),
    "plotter": dict(
        title="Plotter", kind="project", audience="shop", map="script",
        blurb="Hotkey first financial charting and drawing app.",
    ),
    "power-packs-remix": dict(
        title="Power Packs Remix", kind="project", audience="private", map="script",
        blurb="GameStop interview project remixed from Power Packs.",
    ),
    "screener": dict(
        title="Screener", kind="project", audience="private", map="script",
        blurb="Market screener project vision.",
    ),
    "passport-nft": dict(
        title="Passport NFT", kind="project", audience="private", map="script",
        blurb="Solana passport collection and game idea. First big customer of Sweaty Shop.",
    ),
    "sweaty-shop": dict(
        title="Sweaty Shop", kind="project", audience="shop", map="script",
        blurb="The harness itself. Kickoff research and decisions. Day to day rules live in the repo.",
    ),
    "trading": dict(
        title="Trading", kind="reference", audience="shop", map="script",
        blurb="Positions, trade ideas, TA and harmonics research, market data sources.",
    ),
    "lead-gen": dict(
        title="Lead Gen", kind="reference", audience="private", map="script",
        blurb="Past rank and rent business, the 2026 industry snapshot, re-entry lanes.",
    ),
    "jobhunt": dict(
        title="Jobhunt", kind="project", audience="private", map="script",
        blurb="Resume, outreach lanes, pipeline state, opsec.",
    ),
    "malware-evidence": dict(
        title="Malware Evidence", kind="project", audience="private", map="script",
        blurb="Abuse report filing and the Percolator case files.",
    ),
    "research-dossiers": dict(
        title="Research Dossiers", kind="reference", audience="private", map="script",
        blurb="Commissioned research answers. Private.",
    ),
    "project-ideas": dict(
        title="Project Ideas", kind="reference", audience="private", map="script",
        blurb="Standalone ideas that have no project yet.",
    ),
    "kev": dict(
        title="Kev", kind="person", audience="shop", map="hand",
        blurb="The boss. Working rules, machine and tools, profile.",
    ),
    "harness": dict(
        title="Agent Harnesses", kind="reference", audience="shop", map="hand",
        blurb="How the leading agent harnesses work. Modes, providers, quotas, models, browser control.",
    ),
    "writing": dict(
        title="Writing", kind="reference", audience="shop", map="hand",
        blurb="The boss's writing rules, voice samples, and anti-patterns.",
    ),
    "skills": dict(
        title="Skills", kind="skills", audience="shop", map="hand",
        blurb="Skill books. Each is a folder with a SKILL.md map.",
    ),
}

# (book, chapter) -> blurb, plus audience when it differs from the book
CHAPTERS = {
    ("afho", "_unsorted"): "Not yet placed. Read the pieces and file them.",
    ("afho", "overview"): "What AFHO is, its vocabulary, research notes.",
    ("afho", "launch-ops"): "Audits, buy bundles, fees, tiers, mainnet split, buyer tests.",
    ("afho", "authority-and-halts"): "Key rotation, authority decisions, halt drills, trade hours.",
    ("afho", "programs-and-oracles"): "Program design, state encoding, oracle buildout and migration.",
    ("afho", "testing-and-debugging"): "Localnet harness, transaction debugging, devnet rate limits.",
    ("afho", "frontend"): "Performance architecture, state, GUI testing, CSS and layout traps.",
    ("afho", "product"): "Feature design. Buy-in holdings, swap widget, optics.",
    ("afho", "brand-and-marketing"): "Marketing stack, explainer video, ecosystem logos, site copy rules.",
    ("volat", "_unsorted"): "Not yet placed.",
    ("volat", "project"): "Project context and framework notes.",
    ("trade-slop", "_unsorted"): "Not yet placed.",
    ("trade-slop", "project"): "Purpose, launch research, scanner conclusions.",
    ("plotter", "_unsorted"): "Not yet placed.",
    ("plotter", "project"): "Goals and stack direction.",
    ("power-packs-remix", "_unsorted"): "Not yet placed.",
    ("power-packs-remix", "project"): "Interview project, setup, demo tuning.",
    ("screener", "_unsorted"): "Not yet placed.",
    ("screener", "project"): "Vision.",
    ("passport-nft", "_unsorted"): "Not yet placed.",
    ("passport-nft", "project"): "The idea and its hard constraint.",
    ("sweaty-shop", "_unsorted"): "Not yet placed.",
    ("sweaty-shop", "decisions"): "Kickoff research and the principles the boss set on 2026-12-11.",
    ("trading", "_unsorted"): "Not yet placed.",
    ("trading", "positions-and-trades"): dict(
        blurb="Open and past positions, staged trade ideas.", audience="private"),
    ("trading", "harmonics-research"): "Harmonic pattern studies, TA evidence tiers, Fibonacci claims.",
    ("trading", "data-sources"): "Option chain and price history sources that work.",
    ("trading", "tools"): "Desk and copy trading tooling.",
    ("lead-gen", "_unsorted"): "Not yet placed.",
    ("lead-gen", "business"): "Past business, industry snapshot, re-entry lanes.",
    ("jobhunt", "_unsorted"): "Not yet placed.",
    ("jobhunt", "resume-and-positioning"): "Resume, experience timeline, pitches, vocabulary.",
    ("jobhunt", "outreach"): "Outreach lanes, networking, lead fit.",
    ("jobhunt", "pipeline"): "Pipeline state, portals, application forms, workspace layout.",
    ("jobhunt", "ops-and-security"): "Scanning, incident triage, PII audits, key handling.",
    ("jobhunt", "misc"): "Small notes.",
    ("malware-evidence", "_unsorted"): "Not yet placed.",
    ("malware-evidence", "case"): "Abuse report filing and case state.",
    ("malware-evidence", "percolator"): "Percolator trade status and holds tracker rows.",
    ("research-dossiers", "_unsorted"): "Not yet placed.",
    ("research-dossiers", "dossiers"): "One piece per commissioned research answer.",
    ("project-ideas", "_unsorted"): "Not yet placed.",
    ("project-ideas", "ideas"): "One piece per idea.",
    ("kev", "_unsorted"): "Not yet placed.",
    ("kev", "working-rules"): "How the boss wants agents to work. Load these before doing work for him.",
    ("kev", "profile"): dict(
        blurb="Who the boss is. Personal. Never auto-load.", audience="private"),
    ("kev", "machine-and-tools"): "The machine, dotfiles, editors, harnesses, and their traps.",
}

# (store, regex on the file stem, book, chapter). First match wins.
RULES = [
    # ---- kev: working rules
    ("DEF", r"^kev-(idea-stress-testing|approaches-before-execution|right-sized-effort|pushes-his-own-git)$",
     "kev", "working-rules"),
    ("AFHO", r"^(dont-finish-kevs-tests-for-him|clean-slate-when-kev-says-new-instance|no-ceremony-flags-unless-irreversible|env-edits-go-in-real-dotenv|always-ls-hidden-files|launch-steps-automated-not-manual|parallel-sessions-shared-repo|kev-no-changes-on-main|no-browser-windows-on-active-workspace)$",
     "kev", "working-rules"),
    ("MAL", r"^kev-no-polish-loops$", "kev", "working-rules"),
    ("PLT", r"^(token-efficient-agent-context|plotter-hotkey-conventions)$", "kev", "working-rules"),
    ("PPR", r"^(confirm-target-before-building|visual-fx-standards)$", "kev", "working-rules"),
    ("SCR", r"^no-research-subagents$", "kev", "working-rules"),
    ("JH", r"^(minimal-token-housekeeping|no-per-application-folders|never-quiz-kev-on-pipeline-state)$",
     "kev", "working-rules"),
    ("SS", r"^kev-rejected-jev-at-sweaty-shop-kickoff$", "kev", "working-rules"),
    # ---- kev: profile
    ("DEF", r"^kev-(livelihood-no-wages|asahi-mbp-m1max|ex30-euc-owner|hydro-cactus-grow|ccna-networking-study)$",
     "kev", "profile"),
    ("PPR", r"^kev-dev-environment$", "kev", "profile"),
    ("PLT", r"^plotter-user-profile$", "kev", "profile"),
    ("AFHO", r"^user-kev-sol-launcher$", "kev", "profile"),
    ("SC", r"^kev-prefers-local-first-software$", "kev", "profile"),
    # ---- kev: machine and tools
    ("DEF", r"^(dotfiles-stow-repo(-state)?|zcode-mcp-server-registry|web-search-fallbacks)$",
     "kev", "machine-and-tools"),
    ("PPR", r"^nvim-undo-autosave-fix$", "kev", "machine-and-tools"),
    ("JH", r"^nvim-kill-swap-recovery$", "kev", "machine-and-tools"),
    ("AFHO", r"^(zcode-cli-lost-input-recovery|jev-mcp-zcode-setup)$", "kev", "machine-and-tools"),
    ("SC", r"^simply-conserve-ss-15a1-hardware$", "kev", "machine-and-tools"),
    # ---- afho
    ("AFHO", r"^(freeze-lockup-feature-design|state-encoding-restored-0-open|cre-oracle-shadow-buildout|switchboard-shutdown-oracle-migration|pyth-hermes-core-upgrade-2026-08|anchor-coder-camelcase-gotcha|raydium-sdk-v2-program-id-exports)$",
     "afho", "programs-and-oracles"),
    ("AFHO", r"^(localnet-test-harness-gotchas|solana-tx-debugging-gotchas|raydium-devnet-429-misc-2026-09-26|zip-grep-pipefail-gotchas)$",
     "afho", "testing-and-debugging"),
    ("AFHO", r"^(program-key-rotation-devnet|upgrade-authority-renounce-decision|bounty-authority-wallet-mismatch|halt-drill-.*|squads-devnet-rehearsal-2026-09-30|trade-days-live-and-set-keeper|trade-hours-23x5-leave-as-is)$",
     "afho", "authority-and-halts"),
    ("AFHO", r"^(afho-frontend-perf-architecture|frontend-state-mgmt-assessment-2026-11-04|frontend-tasks-use-gui-testing|iab-gui-testing-traps|flex-wrap-phantom-line-bug|never-css-grid-use-flex|tx-result-modal-system|activity-page-the-tape|market-status-stale-badge-broken|afho-state-image-pipeline|afho-frontend-bundle-optimization)$",
     "afho", "frontend"),
    ("AFHO", r"^(afho-buyin-holdings-management|afho-swap-widget-decision|buyer-screener-optics|bond-desk-e2b-floor-pricing|xmr-payment-path-bond-desk)$",
     "afho", "product"),
    ("AFHO", r"^(alpenglow-simd0437-rent-deploy-fees)$", "afho", "launch-ops"),
    ("AFHO", r"^(design-skills-and-tightness-proposal)$", "afho", "frontend"),
    ("AFHO", r"^(hercules-hacking-for-profit-article)$", "afho", "overview"),
    ("AFHO", r"^(afho-launch-marketing-stack|afho-explainer-video-plan|ecosystem-logo-buildout|ecosystem-logos-authority-taste|wallet-logo-placement-decision|site-copy-style-rules)$",
     "afho", "brand-and-marketing"),
    ("AFHO", r"^(afho-launch-plan|afho-prelaunch-audit-2026-09-17|launch-buy-bundle-plan|launch-fee-lp-growth-assessment|launch-opsec-audit-2026-10-29|launch-attack-defense-2026-10-28|cpmm-launch-tier-decision|mainnet-deploy-repo-split|mainnet-readiness-audit-2026-10-01|buyer-devnet-test-status|buyer-failed-buys-notapproved-2026-09-25|bount-test-watch-demo-mechanics|bounty-test-watch-demo-mechanics)$",
     "afho", "launch-ops"),
    ("JH", r"^afho-project-vocabulary$", "afho", "overview"),
    # ---- trading
    ("DEF", r"^(kev-gme-options-trader|gme-portfolio-roll-plan|msos-dec4-4c-position|clean-energy-leaps-trifecta-trade|iowa-lead-azide-detonation-trades)$",
     "trading", "positions-and-trades"),
    ("DEF", r"^(harmonic-patterns-research-project|harmonics-field-sociology|ta-evidence-tiers|kev-ta-education-pivot|fibonacci-nature-myth-debunk|fslr-nov2026-chart-analysis)$",
     "trading", "harmonics-research"),
    ("DEF", r"^(maximum-pain-api|price-history-data-sources)$", "trading", "data-sources"),
    ("DEF", r"^fomo-desk-copy-trading-project$", "trading", "tools"),
    # ---- lead gen
    ("DEF", r"^(kev-lead-gen-past|leadgen-industry-2026-snapshot|leadgen-reentry-lanes)$", "lead-gen", "business"),
    # ---- research dossiers
    ("DEF", r"^(jensen-huang-china-ai-race-quotes|holocaust-camp-photo-provenance|aisha-age-verified-answer|kev-israel-blackmail-thesis|manhattan-beach-quake-haarp-facts)$",
     "research-dossiers", "dossiers"),
    # ---- project ideas
    ("DEF", r"^x-age-filter-extension$", "project-ideas", "ideas"),
    # ---- writing
    ("DEF", r"^kev-writing-style-no-emdash$", "writing", "rules"),
    ("JH", r"^kev-writing-voice$", "writing", "voice-samples"),
    # ---- jobhunt
    ("DEF", r"^(kev-job-search-resume|gme-interview-solana-pitch)$", "jobhunt", "resume-and-positioning"),
    ("JH", r"^(rust-experience-timeline|gamestop-powerpacks-lead)$", "jobhunt", "resume-and-positioning"),
    ("JH", r"^(x-outreach-shifkey|manual-search-lanes|vegas-networking-lane|lead-seat-fit|lead-winnability-gate)$",
     "jobhunt", "outreach"),
    ("JH", r"^(pipeline-state-oct-2026|portal-submission-mechanics|application-form-troubleshooting|yc-lane-deprioritized|felony-small-team-strategy|odds-gauge-rubric)$",
     "jobhunt", "pipeline"),
    ("PPR", r"^jobhunt-workspace$", "jobhunt", "pipeline"),
    ("JH", r"^(scan-verification-protocol|security-incident-triage|github-pii-audit|detection-tooling-notes|git-history-rewrite-method|obsidian-plaintext-api-keys)$",
     "jobhunt", "ops-and-security"),
    ("JH", r"^no-voiceover-video-demos$", "jobhunt", "misc"),
    # ---- malware evidence
    ("MAL", r"^(abuse-report-filing-links|percolator-case-state)$", "malware-evidence", "case"),
    ("JH", r"^(percolator-trade-status|calc-holds-tracker-rows)$", "malware-evidence", "percolator"),
    # ---- small project books
    ("VOL", r".*", "volat", "project"),
    ("TS", r".*", "trade-slop", "project"),
    ("PLT", r"^(plotter-project-goals|plotter-stack-direction)$", "plotter", "project"),
    ("PPR", r"^(centralize-tuning-teams-demo|powerpacks-interview-project|remix-not-clone-setup-first)$",
     "power-packs-remix", "project"),
    ("SCR", r"^screener-project-vision$", "screener", "project"),
    ("PASS", r".*", "passport-nft", "project"),
    ("SS", r".*", "sweaty-shop", "decisions"),
]

# chapters written by hand, or by another script, that the importer must not touch
HAND_CHAPTERS = {("writing", "anti-patterns"), ("writing", "forms-playbook")}

FM = re.compile(r"\A---\n(.*?)\n---\n?", re.S)
H2 = re.compile(r"(?m)^## (.+?)\s*$")

Book = str


def parse_frontmatter(text: str):
    """Return (fields, body). Handles plain scalars continued on indented lines."""
    m = FM.match(text)
    if not m:
        return {}, text
    fields, key = {}, None
    for line in m.group(1).split("\n"):
        kv = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if kv:
            key = kv.group(1)
            fields[key] = kv.group(2).strip().strip('"')
        elif key and line.startswith("  "):
            fields[key] = (fields[key] + " " + line.strip()).strip()
    return fields, text[m.end():]


def one_line(text: str, limit: int = 170) -> str:
    fields, body = parse_frontmatter(text)
    desc = fields.get("description", "").strip()
    if not desc:
        desc = next((l.strip("# ").strip() for l in body.split("\n") if l.strip()), "")
    desc = re.sub(r"\s+", " ", desc)
    if len(desc) <= limit:
        return desc
    cut = desc[:limit].rsplit(" ", 1)[0]
    return cut.rstrip(",;") + "..."


def slug(text: str) -> str:
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", text.lower())).strip("-")


H3 = re.compile(r"(?m)^### (.+?)\s*$")
CHUNK = 4800
FENCE = "```"


def split_piece(text: str, stem: str):
    """Small pieces only. Returns [(filename, content, one_liner)].

    Over SPLIT_AT: split at level-2 headings, else level-3, else at paragraph
    boundaries without breaking a code fence.
    """
    if len(text) <= SPLIT_AT:
        return [(f"{stem}.md", text, one_line(text))]
    fields, body = parse_frontmatter(text)
    for rx in (H2, H3):
        matches = list(rx.finditer(body))
        if len(matches) >= 2:
            return _by_heading(fields, body, stem, text, matches)
    return _by_paragraph(fields, body, stem)


def _front(fields, name, desc, stem, part, total):
    keep = {k: v for k, v in fields.items() if k not in ("name", "description")}
    lines = ["---", f"name: {name}", f"description: {desc}"]
    for k, v in keep.items():
        lines.append(f"{k}: {v}")
    lines += [f"part_of: {stem}", f"part: {part} of {total}", "---", ""]
    return "\n".join(lines)


def _by_heading(fields, body, stem, text, matches):
    intro = body[: matches[0].start()].strip()
    sections = []
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        sections.append((m.group(1), body[m.start():end].strip()))
    total = len(sections) + (1 if intro else 0)
    out, idx = [], 1
    if intro:
        out.append((f"{stem}.md", _front(fields, stem, one_line(text, 120), stem, idx, total) + intro,
                    one_line(text)))
        idx += 1
    for title, chunk in sections:
        name = f"{stem}--{slug(title)}"
        out.append((f"{name}.md", _front(fields, name, title, stem, idx, total) + chunk + "\n", title))
        idx += 1
    return out


def _by_paragraph(fields, body, stem):
    """Pack paragraphs into chunks near CHUNK characters, never inside a fence."""
    paras, chunks, cur, cur_len, in_fence = [], [], [], 0, False
    for para in body.split("\n\n"):
        plen = len(para)
        if cur and cur_len + plen > CHUNK and not in_fence:
            chunks.append("\n\n".join(cur).strip())
            cur, cur_len = [], 0
        cur.append(para)
        cur_len += plen + 2
        if para.count(FENCE) % 2 == 1:
            in_fence = not in_fence
    if cur:
        chunks.append("\n\n".join(cur).strip())
    # a single oversized paragraph or fence still gets cut, at line boundaries,
    # and each cut fence is closed and reopened so every part renders on its own
    final = []
    for chunk in chunks:
        if len(chunk) <= int(CHUNK * 1.5):
            final.append(chunk)
            continue
        part, plen, open_fence = [], 0, False
        for line in chunk.split("\n"):
            if part and plen > CHUNK and not open_fence:
                final.append("\n".join(part))
                part, plen = [], 0
            if part and plen > CHUNK * 2:  # pathological fence, cut anyway
                final.append("\n".join(part) + "\n" + FENCE)
                part, plen, open_fence = [FENCE], len(FENCE) + 1, True
            part.append(line)
            plen += len(line) + 1
            if line.lstrip().startswith(FENCE):
                open_fence = not open_fence
        if part:
            final.append("\n".join(part))
    chunks = final
    total = len(chunks)
    out = []
    for i, chunk in enumerate(chunks, start=1):
        name = f"{stem}--part-{i:02d}"
        out.append((f"{name}.md", _front(fields, name, _first_words(chunk), stem, i, total) + chunk + "\n",
                    _first_words(chunk, 150)))
    return out


def _first_words(chunk: str, limit: int = 110) -> str:
    line = next((l for l in chunk.split("\n") if l.strip()), "")
    line = re.sub(r"^[#>*\-\d.\s`\[\(]+", "", line).strip()
    line = re.sub(r"\s+", " ", line)
    return line if len(line) <= limit else line[:limit].rsplit(" ", 1)[0] + "..."


def store_dir(key: str):
    prefix = STORES[key]
    found = sorted(p for p in PROJECTS.iterdir() if p.is_dir() and p.name.startswith(prefix))
    return found[0] if found else None


def resolve(store: str, stem: str):
    for s, pattern, book, chapter in RULES:
        if s == store and re.match(pattern, stem):
            return book, chapter
    return DEFAULT_BOOK[store], "_unsorted"


def chapter_meta(book: str, chapter: str):
    meta = CHAPTERS.get((book, chapter))
    if meta is None:
        return "Not yet placed.", None
    if isinstance(meta, dict):
        return meta["blurb"], meta.get("audience")
    return meta, None


def collect():
    """Return {(book, chapter): [(filename, content, one_liner, source_store)]}."""
    result = {}
    for store in STORES:
        d = store_dir(store)
        if not d or not (d / "memory").exists():
            continue
        for f in sorted((d / "memory").glob("*.md")):
            if f.name == "MEMORY.md":
                continue
            book, chapter = resolve(store, f.stem)
            pieces = split_piece(f.read_text(encoding="utf-8"), f.stem)
            result.setdefault((book, chapter), []).append(
                (pieces, d.name))
    return result


def cmd_list():
    data = collect()
    total = 0
    for (book, chapter), entries in sorted(data.items()):
        print(f"\n{book}/{chapter}  ({len(entries)} source files)")
        for pieces, _ in entries:
            for filename, _, line in pieces:
                total += 1
                print(f"  {filename}: {line}")
    print(f"\n{total} pieces")


def chapter_readme(book, chapter, entries, stores):
    blurb, audience = chapter_meta(book, chapter)
    audience = audience or BOOKS[book]["audience"]
    title = chapter.replace("-", " ")
    lines = [
        "---",
        f"book: {book}",
        f"chapter: {chapter}",
        f"audience: {audience}",
    ]
    if stores:
        lines.append("imported_from: " + ", ".join(f"zcode memory store {s}" for s in sorted(stores)))
        lines.append(f"imported_on: {IMPORTED_ON}")
    lines += [
        "---",
        "",
        f"# {title}",
        "",
        blurb,
        "",
    ]
    if stores:
        lines += [
            f"Imported on {IMPORTED_ON}. Facts are as of the dates stated inside each piece.",
            "",
        ]
    lines += ["## Pieces", ""]
    for pieces, _ in entries:
        for filename, _, line in pieces:
            name = filename[:-3]
            lines.append(f"- [{name}]({filename}): {line}")
    return "\n".join(lines) + "\n"


def book_readme(book, chapters, top_level):
    meta = BOOKS[book]
    lines = [
        "---",
        f"book: {book}",
        f"title: {meta['title']}",
        f"type: {meta['kind']}",
        f"audience: {meta['audience']}",
        "---",
        "",
        f"# {meta['title']}",
        "",
        meta["blurb"],
        "",
    ]
    if chapters:
        lines += ["## Chapters", ""]
        for chapter, entries in chapters:
            blurb, audience = chapter_meta(book, chapter)
            note = f" PRIVATE, never auto-load" if audience == "private" else ""
            lines.append(f"- [{chapter}/]({chapter}/): {blurb}{note}")
        lines.append("")
    lines += ["## Pieces", ""]
    for pieces in top_level:
        for filename, _, line in pieces:
            lines.append(f"- [{filename[:-3]}]({filename}): {line}")
    if not top_level:
        lines.append("(none)")
    return "\n".join(lines) + "\n"


def catalog():
    kinds = [
        ("project", "Projects"),
        ("reference", "Reference"),
        ("person", "The Boss"),
        ("skills", "Skills"),
    ]
    lines = [
        "# Catalog",
        "",
        "The shelf. Start here, open one book's `README.md`, open one chapter's `README.md`, "
        "read only the pieces you need. A piece is small on purpose.",
        "",
        "Books marked private never load on their own. An agent reads one only when the boss "
        "names it, or when a task cannot proceed without it and the boss is told first.",
        "",
    ]
    for kind, heading in kinds:
        books = sorted(b for b, m in BOOKS.items() if m["kind"] == kind)
        if not books:
            continue
        lines += [f"## {heading}", ""]
        for b in books:
            m = BOOKS[b]
            note = " PRIVATE" if m["audience"] == "private" else ""
            lines.append(f"- [{b}/]({b}/): {m['blurb']}{note}")
        lines.append("")
    return "\n".join(lines)


def cmd_write():
    data = collect()
    by_book = {}
    for (book, chapter), entries in data.items():
        if (book, chapter) in HAND_CHAPTERS:
            continue
        target = ROOT / book / chapter
        target.mkdir(parents=True, exist_ok=True)
        for stale in target.glob("*.md"):
            if stale.name != "README.md":
                stale.unlink()
        stores = set()
        for pieces, store in entries:
            stores.add(store)
            for filename, content, _ in pieces:
                (target / filename).write_text(content, encoding="utf-8")
        (target / "README.md").write_text(chapter_readme(book, chapter, entries, stores), encoding="utf-8")
        by_book.setdefault(book, []).append((chapter, entries))
    for book, chapters in sorted(by_book.items()):
        if BOOKS[book]["map"] == "script":
            (ROOT / book / "README.md").write_text(
                book_readme(book, sorted(chapters), []), encoding="utf-8")
    (ROOT / "CATALOG.md").write_text(catalog(), encoding="utf-8")
    pieces = sum(len(p) for e in data.values() for p, _ in e)
    unplaced = sum(len(p) for (b, c), e in data.items() if c == "_unsorted" for p, _ in e)
    print(f"wrote {pieces} pieces into {len(data)} chapters across {len(by_book)} books, {unplaced} unplaced")
    for (b, c), e in sorted(data.items()):
        if c == "_unsorted":
            for p, _ in e:
                print(f"  UNPLACED {b}/{c}: {p[0][0]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()
    if args.list:
        cmd_list()
    else:
        cmd_write()


if __name__ == "__main__":
    sys.exit(main())
