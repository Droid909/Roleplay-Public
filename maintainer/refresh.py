#!/usr/bin/env python3
"""Refresh this public hub from the maintainer's own working copy.

    python3 maintainer/refresh.py <path-to-source-hub> [--add <slug> ...] [--drop <slug> ...] [--audit-all]

What it does, in order:
1. Libraries: copies each universe's library (`<source>/universes/<slug>/library/`)
   into `universes/<slug>/`, leaving out working notes and anything campaign-related.
   A file whose source has not changed since the last refresh is left exactly as it
   is here, so hand edits made for the public copy survive. Changed or new files are
   copied and run through the scrubs below. Files gone from the source are removed.
2. Chat bundles: rebuilds `chat-bundles/` (00_RULES.md and each universe's files)
   from `rules/`, `CATALOG.md` and `universes/`.
3. Audit: lists, for the files that changed, anything that needs a human look:
   personal names and paths, working-note references, and long quotations.
   Names to look for are read from the source hub at run time, never stored here.
   --audit-all audits every library file, not just the changed ones.

The hand-kept files (README.md, CATALOG.md, rules/, CLAUDE.md, AGENTS.md,
SETUP-CHATGPT.md, tools/) are never touched; maintainer/REFRESH.md says how to
bring them up to date.
"""
import hashlib, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
HUB = os.path.dirname(HERE)
MANIFEST = os.path.join(HERE, "manifest.json")

# Never copied from a source library.
SKIP_NAMES = {"COVERAGE.md", "SEEDED.md", "_debt.md"}
SKIP_DIRS = {"debt", "campaigns"}

# Mechanical scrubs for changed files: (pattern, replacement).
SCRUBS = [
    (re.compile(r"src: director\b"), "src: original"),
    (re.compile(r" \(director(?:, \d{4}-\d{2}-\d{2})?\)"), ""),
    (re.compile(r"\bdirector, \d{4}-\d{2}-\d{2}"), "AU ruling"),
    (re.compile(r" ?\(API, see LOREKEEPER §\d+\)"), ""),
    (re.compile(r" The full list: COVERAGE\.md\."), ""),
    (re.compile(r"(last: ?s)\d{4}\b"), r"\g<1>0000"),
]

# Flagged in changed files for a human look (plus names read from the source).
FLAGS = [
    r"[\w.+-]+@[\w-]+\.[\w.]+",            # email addresses
    r"\b[A-Z]:\\",                          # Windows paths
    r"/home/|/mnt/|/Users/",                 # machine paths
    r"\(director[,)]|src: director|\bthe director's own",
    r"(?<!\w)_system|LOREKEEPER|COVERAGE|_debt|REGISTRY|SEEDED",
    r"claude\.ai/(?:artifact|project)",
]

BUNDLE_LIMIT = 4_000_000  # bytes per chat-bundle file
GROUPS = [("01_core", None), ("02_timeline", ("timeline",)), ("03_people", ("people",)),
          ("04_places", ("places",)), ("05_factions", ("factions",)),
          ("06_events", ("events",)), ("07_systems-items", ("systems", "items"))]


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def walk(root):
    out = []
    for dp, dn, fn in os.walk(root):
        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
        for f in sorted(fn):
            if f in SKIP_NAMES:
                continue
            p = os.path.join(dp, f)
            out.append(os.path.relpath(p, root).replace(os.sep, "/"))
    return out


def scrub(text):
    for pat, rep in SCRUBS:
        text = pat.sub(rep, text)
    return text


def personal_names(src):
    """Player-character names by universe, read from the source hub's registry."""
    names = {}
    reg = os.path.join(src, "REGISTRY.md")
    if os.path.exists(reg):
        for line in open(reg, encoding="utf-8"):
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 3 and cells[0] not in ("campaign", "---") and not cells[0].startswith("-"):
                for n in cells[2].split(";"):
                    if n.strip():
                        names.setdefault(cells[1], set()).add(n.strip())
    # The player characters' full names, from the source catalog's "Playing now" section.
    cat = os.path.join(src, "ROLEPLAYS.md")
    if os.path.exists(cat):
        text = open(cat, encoding="utf-8").read()
        now = text.split("## Playing now", 1)[-1].split("\n## ", 1)[0] if "## Playing now" in text else ""
        for m in re.finditer(r"^- Who: ([^,;\n]+)", now, re.M):
            names.setdefault("*", set()).add(m.group(1).strip())
    # A name that is also a canon character with a card here (Harry Potter) is not personal.
    cards = {}
    for dp, dn, fn in os.walk(os.path.join(HUB, "universes")):
        if os.path.basename(dp) == "people":
            u = os.path.relpath(dp, os.path.join(HUB, "universes")).split(os.sep)[0]
            cards.setdefault(u, set()).update(f[:-3] for f in fn if f.endswith(".md"))
    every = set().union(*cards.values()) if cards else set()
    return {u: sorted(n for n in ns if n.lower().replace(" ", "-") not in cards.get(u, every))
            for u, ns in names.items()}


def refresh_libraries(src, add, drop, manifest):
    slugs = [s for s in sorted(os.listdir(os.path.join(HUB, "universes")))
             if s not in drop and os.path.isdir(os.path.join(HUB, "universes", s))]
    for s in drop:
        shutil.rmtree(os.path.join(HUB, "universes", s), ignore_errors=True)
        manifest.pop(s, None)
    changed, removed = [], []
    for slug in slugs:
        lib = os.path.join(src, "universes", slug, "library")
        if not os.path.isdir(lib):
            print(f"! {slug}: no library at {lib}; left as it is")
            continue
        dest = os.path.join(HUB, "universes", slug)
        old = manifest.get(slug, {})
        new = {}
        files = walk(lib)
        for rel in files:
            sp, dp = os.path.join(lib, rel), os.path.join(dest, rel)
            h = sha(sp)
            new[rel] = h
            if old.get(rel) == h and os.path.exists(dp):
                continue
            os.makedirs(os.path.dirname(dp), exist_ok=True)
            if rel.endswith((".md", ".json", ".txt")):
                with open(sp, encoding="utf-8") as f:
                    text = scrub(f.read())
                with open(dp, "w", encoding="utf-8", newline="\n") as f:
                    f.write(text)
            else:
                shutil.copy2(sp, dp)
            changed.append(f"universes/{slug}/{rel}")
        keep = set(files)
        for rel in walk(dest):
            if rel not in keep:
                os.remove(os.path.join(dest, rel))
                removed.append(f"universes/{slug}/{rel}")
        manifest[slug] = new
    return changed, removed


def bundle_group(rel):
    top = rel.split("/")[0]
    base = top[:-3] if top.endswith(".md") else top
    if base.startswith("timeline"):
        return "02_timeline"
    for name, dirs in GROUPS[2:]:
        if top in dirs:
            return name
    return "01_core"


def write_parts(outdir, slug, name, files, root):
    header_title = name.split("_", 1)[1]
    head = (f"# {slug} library — {header_title}\n"
            f"Part of this universe's library for chat play. Each original file begins with a "
            f"`===== FILE: <path> =====` line; paths match the folder version (`universes/{slug}/<path>`).\n\n")
    chunks, cur, size = [], [], 0
    for rel in files:
        body = open(os.path.join(root, rel), encoding="utf-8").read().rstrip("\n")
        piece = f"\n===== FILE: {rel} =====\n{body}\n\n"
        n = len(piece.encode("utf-8"))
        if cur and size + n > BUNDLE_LIMIT:
            chunks.append(cur); cur, size = [], 0
        cur.append(piece); size += n
    if cur:
        chunks.append(cur)
    for i, ch in enumerate(chunks, 1):
        suffix = f"_part{i}" if len(chunks) > 1 else ""
        with open(os.path.join(outdir, f"{slug}_{name}{suffix}.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(head + "".join(ch))


def rebuild_bundles():
    cb = os.path.join(HUB, "chat-bundles")
    for d in os.listdir(cb):
        p = os.path.join(cb, d)
        if os.path.isdir(p):
            shutil.rmtree(p)
    # 00_RULES.md: the rules files and the catalog.
    parts = ["# RULES — the GM's whole rulebook for chat play\n"
             "This one file holds the rules files of the package, each starting with a "
             "`===== FILE: rules/<name> =====` line, plus the catalog. You are in **chat play** (see SESSION.md).\n\n"]
    for rel in ["rules/GM.md", "rules/SESSION.md", "rules/DICE.md", "rules/SAVE-TEMPLATE.md", "CATALOG.md"]:
        body = open(os.path.join(HUB, rel), encoding="utf-8").read().rstrip("\n")
        parts.append(f"\n===== FILE: {rel} =====\n{body}\n\n")
    with open(os.path.join(cb, "00_RULES.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("".join(parts))
    for slug in sorted(os.listdir(os.path.join(HUB, "universes"))):
        root = os.path.join(HUB, "universes", slug)
        if not os.path.isdir(root):
            continue
        out = os.path.join(cb, slug)
        os.makedirs(out)
        groups = {}
        for rel in walk(root):
            groups.setdefault(bundle_group(rel), []).append(rel)
        core = groups.get("01_core", [])
        first = [r for r in ("README.md", "universe.md") if r in core]
        groups["01_core"] = first + [r for r in core if r not in first]
        for name, _ in GROUPS:
            if groups.get(name):
                write_parts(out, slug, name, groups[name], root)


def audit(paths, names):
    pats = [re.compile(p) for p in FLAGS]
    # A name is looked for in its own universe and in the hand-kept files. One followed by
    # a surname (Talia Kallinad) or in brackets (a [Traveler] class) is a canon namesake.
    by_u = {u: [re.compile(r"(?<!\[)\b" + re.escape(n) + r"\b(?! [A-Z][a-z])(?!-\w)") for n in ns]
            for u, ns in names.items()}
    every = [p for ps in by_u.values() for p in ps]
    quote = re.compile(r'["“]([^"”\n]+)["”]')
    hits = []
    for rel in paths:
        p = os.path.join(HUB, rel)
        if not p.endswith(".md") or not os.path.exists(p):
            continue
        text = open(p, encoding="utf-8").read()
        u = rel.split("/")[1] if rel.startswith("universes/") else None
        for pat in pats + by_u.get("*", []) + (by_u.get(u, []) if u else every):
            for m in pat.finditer(text):
                s = max(0, m.start() - 60)
                hits.append(f"{rel}: …{text[s:m.end() + 40]}…".replace("\n", " "))
        for m in quote.finditer(text):
            if len(m.group(1).split()) >= 40:
                hits.append(f"{rel}: long quotation ({len(m.group(1).split())} words): {m.group(1)[:120]}…")
    return hits


def main(argv):
    if len(argv) < 2 or argv[1].startswith("-"):
        print(__doc__); return 2
    src = os.path.abspath(argv[1])
    add, drop, mode = [], [], None
    audit_all = "--audit-all" in argv
    for a in [x for x in argv[2:] if x != "--audit-all"]:
        if a in ("--add", "--drop"):
            mode = a; continue
        (add if mode == "--add" else drop).append(a)
    for s in add:
        os.makedirs(os.path.join(HUB, "universes", s), exist_ok=True)
    manifest = json.load(open(MANIFEST)) if os.path.exists(MANIFEST) else {}
    changed, removed = refresh_libraries(src, add, drop, manifest)
    with open(MANIFEST, "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=0, sort_keys=True)
    rebuild_bundles()
    if audit_all:
        changed = [f"universes/{s}/{r}" for s in sorted(os.listdir(os.path.join(HUB, "universes")))
                   for r in walk(os.path.join(HUB, "universes", s))]
    hits = audit(changed + ["README.md", "CATALOG.md", "CLAUDE.md", "AGENTS.md", "SETUP-CHATGPT.md",
                            "rules/GM.md", "rules/SESSION.md", "rules/DICE.md", "rules/SAVE-TEMPLATE.md"],
                 personal_names(src))
    print(f"Libraries: {len(changed)} files new or changed, {len(removed)} removed.")
    print("Chat bundles rebuilt.")
    if hits:
        print(f"\nAUDIT: {len(hits)} lines to look at before publishing (fix or confirm each):")
        for h in hits:
            print("  " + h[:300])
    else:
        print("AUDIT: nothing flagged.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
