#!/usr/bin/env python3
"""Read docs by section, so an agent loads only what its stage needs.

  docsec.py toc DOC [DOC...]        headings (and bold-lead paragraphs) with their size in ~tokens
  docsec.py read DOC "part" [...]   print each section whose heading contains "part" (case-insensitive),
                                    with its subsections; a bold-lead paragraph prints up to the next lead
                                    or heading
  docsec.py tail FILE N             the last N journal entries (blocks starting with a "## " or "### " heading)

DOC is a path or a bare name: MANUAL, PRODUCTION, LESSONS, CRAFT, TECHNO... resolve to docs/<NAME>.md.
A "part" of "=exact" matches the whole heading text only; a trailing "!" prints the section's own text
only, up to its first subheading (e.g. "=Studio manual!" is the manual's introduction). Size is characters / 4.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEAD = re.compile(r"^(#{1,6}) +(.*)$")
LEAD = re.compile(r"^\*\*(.+?)\*\*")


def path(name):
    p = Path(name)
    if p.exists():
        return p
    q = ROOT / "docs" / (name.upper().removesuffix(".MD") + ".md")
    if q.exists():
        return q
    sys.exit(f"no such doc: {name}")


def parse(p):
    """List of (level, title, start, end) over lines; bold leads are level 7, inside no fenced code."""
    lines = p.read_text().splitlines(keepends=True)
    marks, fence = [], False
    for i, ln in enumerate(lines):
        if ln.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        m = HEAD.match(ln)
        if m:
            marks.append((len(m.group(1)), m.group(2).strip(), i))
        elif (m := LEAD.match(ln)) and i > 0 and not lines[i - 1].strip():
            marks.append((7, m.group(1).strip(), i))
    out = []
    for k, (lv, t, s) in enumerate(marks):
        e = len(lines)
        for lv2, _, s2 in marks[k + 1:]:
            if lv2 <= lv or (lv == 7 and lv2 < 7):
                e = s2
                break
        out.append((lv, t, s, e))
    return lines, out


def toc(names):
    for n in names:
        p = path(n)
        lines, secs = parse(p)
        total = sum(len(x) for x in lines) // 4
        print(f"== {p.relative_to(ROOT) if p.is_relative_to(ROOT) else p}  (~{total} tokens)")
        for lv, t, s, e in secs:
            size = sum(len(x) for x in lines[s:e]) // 4
            ind = "  " * (min(lv, 4) - 1) + ("· " if lv == 7 else "")
            print(f"{size:>7}  {ind}{t[:110]}")


def read(name, parts):
    lines, secs = parse(path(name))
    for part in parts:
        own = part.endswith("!")
        part_ = part[:-1] if own else part
        exact = part_.startswith("=")
        key = part_[1:].lower() if exact else part_.lower()
        hits = [x for x in secs if (x[1].lower() == key if exact else key in x[1].lower())]
        if not hits:
            print(f"[docsec: no section matching {part!r} in {name}; run `docsec.py toc {name}`]")
            continue
        # drop hits nested inside an earlier hit
        kept, end = [], -1
        for h in hits:
            if h[2] >= end:
                kept.append(h)
                end = h[3]
        for lv, t, s, e in kept:
            if own:
                e = next((s2 for lv2, _, s2, _ in secs if s < s2 < e and lv2 < 7), e)
            sys.stdout.write("".join(lines[s:e]).rstrip() + "\n\n")


def tail(name, n):
    lines = Path(name).read_text().splitlines(keepends=True)
    starts = [i for i, ln in enumerate(lines) if re.match(r"^#{2,3} ", ln)]
    s = starts[-n] if len(starts) >= n else 0
    sys.stdout.write("".join(lines[s:]))


if __name__ == "__main__":
    import signal
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "toc":
        toc(a[1:])
    elif len(a) >= 3 and a[0] == "read":
        read(a[1], a[2:])
    elif len(a) == 3 and a[0] == "tail":
        tail(a[1], int(a[2]))
    else:
        sys.exit(__doc__)
