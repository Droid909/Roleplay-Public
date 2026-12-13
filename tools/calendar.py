#!/usr/bin/env python3
"""Date arithmetic for any defined calendar. No mental arithmetic, ever.

Usage:
  calendar.py add      <calendar.json> <date> <days>            -> date
  calendar.py diff     <calendar.json> <from> <to>              -> days (to minus from)
  calendar.py fmt      <calendar.json> <date>                   -> formatted date
  calendar.py check    <calendar.json> <date>                   -> OK or error
  calendar.py upcoming <calendar.json> <clock-date> <board.md or upcoming.md> [n]
        -> the next n events (default 3) as "- in N days (<date>) — <event> (<src>)"
           Passed events are reported on stderr so they can be dropped.

Date form: Y-M-D  (year, month number from 1, day from 1), e.g. 3-2-14.
Years may be 0 or negative if the calendar defines its epoch that way.

calendar.json:
{
  "name": "<what the people of the world call their reckoning>",
  "months": [ {"name": "<Month>", "days": 30}, ... ],      # required
  "seasons": [ {"name": "<Season>", "months": [1,2,3]}, ... ],   # optional
  "weekdays": ["<Day>", ...],                               # optional
  "times_of_day": ["dawn","morning","midday","afternoon","evening","night"],  # optional
  "format": "{day} {month}, Year {year}",                   # optional; keys: day month year season weekday
  "epoch_note": "<what Year 1 is anchored to>",             # documentation only
  "gregorian": true                                         # optional: real Gregorian dates
}
No leap days, unless "gregorian" is true: then Y-M-D is a real date (year >= 1), leap years
apply, and weekdays (listed Monday first) follow the real calendar. Otherwise, if the source
has leap days, fold them in when defining months.

upcoming.md event lines (anything else is ignored):
- <Y-M-D> | <event text> | <src>
"""
import datetime
import json
import re
import sys


def load(path):
    with open(path, encoding="utf-8") as f:
        cal = json.load(f)
    if not cal.get("months"):
        sys.exit("calendar.json has no months")
    cal["_mdays"] = [int(m["days"]) for m in cal["months"]]
    cal["_ylen"] = sum(cal["_mdays"])
    return cal


def parse(s):
    m = re.fullmatch(r"\s*(-?\d+)-(\d+)-(\d+)\s*", s)
    if not m:
        sys.exit(f"bad date '{s}' (want Y-M-D)")
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def check(cal, d):
    y, mo, da = d
    if cal.get("gregorian"):
        try:
            datetime.date(y, mo, da)
        except ValueError as e:
            sys.exit(f"bad date {y}-{mo}-{da}: {e}")
        return d
    if not 1 <= mo <= len(cal["_mdays"]):
        sys.exit(f"month {mo} out of range 1..{len(cal['_mdays'])}")
    if not 1 <= da <= cal["_mdays"][mo - 1]:
        sys.exit(f"day {da} out of range 1..{cal['_mdays'][mo - 1]} for month {mo}")
    return d


def to_ord(cal, d):
    y, mo, da = check(cal, d)
    if cal.get("gregorian"):
        return datetime.date(y, mo, da).toordinal()
    return y * cal["_ylen"] + sum(cal["_mdays"][: mo - 1]) + (da - 1)


def from_ord(cal, o):
    if cal.get("gregorian"):
        g = datetime.date.fromordinal(o)
        return g.year, g.month, g.day
    ylen = cal["_ylen"]
    y, rem = divmod(o, ylen)
    for i, n in enumerate(cal["_mdays"]):
        if rem < n:
            return y, i + 1, rem + 1
        rem -= n
    raise AssertionError


def fmt(cal, d):
    y, mo, da = check(cal, d)
    month = cal["months"][mo - 1]["name"]
    season = ""
    for s in cal.get("seasons", []):
        if mo in s.get("months", []):
            season = s["name"]
            break
    weekday = ""
    wd = cal.get("weekdays")
    if wd and cal.get("gregorian"):
        weekday = wd[datetime.date(y, mo, da).weekday() % len(wd)]
    elif wd:
        weekday = wd[to_ord(cal, d) % len(wd)]
    template = cal.get("format") or "{day} {month}, Year {year}"
    out = template.format(day=da, month=month, year=y, season=season, weekday=weekday)
    return re.sub(r"\s*\(\s*\)", "", out).strip()


def dstr(d):
    return f"{d[0]}-{d[1]}-{d[2]}"


def upcoming(cal, clock, path, n):
    """Reads upcoming.md lines (`- Y-M-D | event | src`) or board.md lines
    (`- <Y-M-D [time word] | undated> | item | kind | status [| hook: who]`).
    Board items not pending are skipped. Prints the next n dated items; then, for a board,
    up to 3 pending plan steps not already shown, the next pending event not already shown,
    and the next pending moment if none was shown."""
    now = to_ord(cal, clock)
    items = []  # (ord or None, date or None, time, item, kind, hook)
    board = False
    with open(path, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\s*-\s*(?:(-?\d+-\d+-\d+)(?:\s+([A-Za-z][A-Za-z ]*?))?|(undated))\s*\|(.+)$", line)
            if not m:
                continue
            fields = [x.strip() for x in m.group(4).split("|")]
            if len(fields) < 2:
                continue
            item, kind, hook = fields[0], fields[1], ""
            if len(fields) >= 3:
                board = True
                if not fields[2].lower().startswith("pending"):
                    continue
                for x in fields[3:]:
                    if x.lower().startswith("hook:"):
                        hook = x.split(":", 1)[1].strip()
            if m.group(3):
                items.append((None, None, "", item, kind, hook))
            else:
                d = parse(m.group(1))
                items.append((to_ord(cal, d), d, (m.group(2) or "").strip(), item, kind, hook))
    dated = sorted([e for e in items if e[0] is not None], key=lambda e: e[0])
    passed = [e for e in dated if e[0] < now]
    future = [e for e in dated if e[0] >= now]
    for e in passed:
        print(f"PASSED: {dstr(e[1])} | {e[3]} | {e[4]}", file=sys.stderr)
    if len(future) < 12:
        print(f"REFILL: only {len(future)} future items; keep at least 12", file=sys.stderr)

    def line_for(e):
        flag = f" · {e[5]} hook, see the campaign page" if e[5] else ""
        if e[0] is None:
            return f"- undated — {e[3]} ({e[4]}){flag}"
        days = e[0] - now
        when = "today" if days == 0 else f"in {days} day{'s' if days != 1 else ''}"
        t = f", {e[2]}" if e[2] else ""
        return f"- {when} ({fmt(cal, e[1])}{t}) — {e[3]} ({e[4]}){flag}"

    shown = future[:n]
    for e in shown:
        print(line_for(e))
    if board:
        rest = [e for e in items if e not in shown and (e[0] is None or e[0] >= now)]
        rest.sort(key=lambda e: (e[0] is None, e[0] or 0))
        plans = [e for e in rest if e[4].lower() == "plan"][:3]
        for e in plans:
            print(line_for(e))
        if not any(e[4].lower() == "event" for e in shown):
            ev = [e for e in rest if e[4].lower() == "event"][:1]
            for e in ev:
                print(line_for(e))
        if not any(e[4].lower() == "moment" for e in shown):
            mo = [e for e in rest if e[4].lower() == "moment"][:1]
            for e in mo:
                print(line_for(e))


def main(argv):
    if len(argv) < 3:
        sys.exit(__doc__)
    cmd, cal = argv[0], load(argv[1])
    if cmd == "add" and len(argv) == 4:
        print(dstr(from_ord(cal, to_ord(cal, parse(argv[2])) + int(argv[3]))))
    elif cmd == "diff" and len(argv) == 4:
        print(to_ord(cal, parse(argv[3])) - to_ord(cal, parse(argv[2])))
    elif cmd == "fmt" and len(argv) == 3:
        print(fmt(cal, parse(argv[2])))
    elif cmd == "check" and len(argv) == 3:
        check(cal, parse(argv[2]))
        print("OK")
    elif cmd == "upcoming" and len(argv) in (4, 5):
        upcoming(cal, parse(argv[2]), argv[3], int(argv[4]) if len(argv) == 5 else 3)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
