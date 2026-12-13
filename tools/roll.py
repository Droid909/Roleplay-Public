#!/usr/bin/env python3
"""The world's own odds. Rules: rules/DICE.md.

Usage (from the package folder):
  python3 tools/roll.py <campaign> react  "<who>" [--mod N]
  python3 tools/roll.py <campaign> known  "<who sees which look>" --tier T --people N
  python3 tools/roll.py <campaign> ask    "<question>" --odds O
  python3 tools/roll.py <campaign> pick   "<question>" "option" "option" ... [--weights 3,2,1]
  python3 tools/roll.py <campaign> span   "<what the stretch is>" --days N [--pace quiet|normal|busy]

Every roll is appended to campaigns/<campaign>/rolls.md before it is shown.
Randomness comes from the operating system (secrets), never from the GM.
"""
import argparse
import datetime
import math
import os
import secrets
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = secrets.SystemRandom()

REACT = [  # (lowest 2d6 total, label, meaning)
    (2, "hostile", "wants the character gone or hurt, and acts on it as far as their position allows"),
    (3, "cool", "wary or short; gives what their job or manners require and no more"),
    (6, "busy", "deals with the character as one more person in their day; their mind is on their own concern"),
    (9, "open", "friendly or helpful, in their own manner"),
    (11, "taken", "the character catches their interest: curiosity, liking, a wish to be useful or to impress"),
    (12, "struck", "strongly struck (attraction, awe or fixation), with the awkwardness that brings"),
]

TIERS = {  # chance that one person who gets a real look at the character ties this look to a name
    "none": 0.0,
    "rumour": 1 / 1000,
    "description": 1 / 300,
    "seen": 1 / 40,
    "famous": 1 / 8,
}

ODDS = {"certain": 90, "likely": 75, "even": 50, "unlikely": 25, "remote": 10}

PACE = {"quiet": 14.0, "normal": 9.0, "busy": 5.0}  # days per notable episode, on average

FORTUNE = [
    (2, "goes badly", "a real cost: injury, loss, failure, an enemy made, or a mess to clean up"),
    (5, "mixed", "about as expected, or a win with a price"),
    (10, "goes well", "better than expected: a find, a friend, a windfall, a name made"),
]


def d(n, sides):
    return [R.randint(1, sides) for _ in range(n)]


def band(table, total):
    row = table[0]
    for r in table:
        if total >= r[0]:
            row = r
    return row


def log(campaign, kind, question, setup, result):
    folder = os.environ.get("DICE_ROLLS") or os.path.join(os.path.dirname(HERE), "campaigns")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, campaign, "rolls.md")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    new = not os.path.exists(path)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(path, "a", encoding="utf-8") as f:
        if new:
            f.write(f"# Rolls: {campaign}\n"
                    f"type: log | src: gm | last: s0000 | tags: dice, {campaign}\n"
                    "Every roll as made. The first roll stands (`rules/DICE.md`).\n\n")
        f.write(f"- {now} · {kind} · {question} · {setup} → {result}\n")
    return path


def main():
    p = argparse.ArgumentParser(description="The world's own odds (rules/DICE.md).")
    p.add_argument("campaign")
    sub = p.add_subparsers(dest="kind", required=True)

    a = sub.add_parser("react")
    a.add_argument("who")
    a.add_argument("--mod", type=int, default=0)

    a = sub.add_parser("known")
    a.add_argument("who")
    a.add_argument("--tier", choices=list(TIERS), required=True)
    a.add_argument("--people", type=int, required=True)

    a = sub.add_parser("ask")
    a.add_argument("question")
    a.add_argument("--odds", choices=list(ODDS), required=True)

    a = sub.add_parser("pick")
    a.add_argument("question")
    a.add_argument("options", nargs="+")
    a.add_argument("--weights")

    a = sub.add_parser("span")
    a.add_argument("what")
    a.add_argument("--days", type=int, required=True)
    a.add_argument("--pace", choices=list(PACE), default="normal")

    x = p.parse_args()
    c = x.campaign

    if x.kind == "react":
        mod = max(-2, min(2, x.mod))
        dice = d(2, 6)
        total = max(2, min(12, sum(dice) + mod))
        _, label, meaning = band(REACT, total)
        out = f"{label}: {meaning}"
        log(c, "react", x.who, f"2d6 {dice}{mod:+d}={total}", label)
        print(f"{x.who}: {out}")

    elif x.kind == "known":
        pr = TIERS[x.tier]
        n = max(0, x.people)
        sure = half = 0
        for _ in range(n):
            if R.random() < pr:
                if R.random() < 1 / 3:
                    sure += 1
                else:
                    half += 1
        if sure == 0 and half == 0:
            res = "nobody ties the character to any name; to everyone here they are who they look like"
            short = "nobody"
        else:
            parts = []
            if sure:
                parts.append(f"{sure} {'knows' if sure == 1 else 'know'} the character for who they are")
            if half:
                parts.append(f"{half} {'finds' if half == 1 else 'find'} the character familiar and can't place them")
            res = "; ".join(parts) + ". Who, and what they do with it, comes from them"
            short = f"sure {sure}, half {half}"
        chance = 1 - (1 - pr) ** n if n else 0.0
        log(c, "known", x.who, f"{x.tier} x{n} (any: {chance:.0%})", short)
        print(f"{x.who}: {res}.")

    elif x.kind == "ask":
        t = ODDS[x.odds]
        roll = R.randint(1, 100)
        if roll <= t:
            if roll <= max(1, t // 5):
                res = "yes, and"
            elif roll > t - 10:
                res = "yes, but"
            else:
                res = "yes"
        else:
            if roll > t + math.ceil((100 - t) * 4 / 5):
                res = "no, and"
            elif roll <= t + 10:
                res = "no, but"
            else:
                res = "no"
        log(c, "ask", x.question, f"{x.odds} ({t}%) d100={roll}", res)
        print(f"{x.question} {res}.")

    elif x.kind == "pick":
        opts = x.options
        if len(opts) < 2:
            sys.exit("pick needs at least two options.")
        if x.weights:
            w = [float(v) for v in x.weights.split(",")]
            if len(w) != len(opts) or min(w) < 0 or sum(w) == 0:
                sys.exit("--weights needs one non-negative number per option.")
        else:
            w = [1.0] * len(opts)
        choice = R.choices(range(len(opts)), weights=w, k=1)[0]
        listed = " | ".join(f"{o} ({w[i]:g})" for i, o in enumerate(opts))
        log(c, "pick", x.question, listed, opts[choice])
        print(f"{x.question} {opts[choice]}")

    elif x.kind == "span":
        mean = x.days / PACE[x.pace]
        # Poisson draw for the number of episodes worth a scene
        L, k, prod = math.exp(-mean), 0, R.random()
        while prod > L:
            k += 1
            prod *= R.random()
        eps = []
        for _ in range(k):
            dice = d(2, 6)
            eps.append(band(FORTUNE, sum(dice))[1])
        if k == 0:
            res = "nothing in this stretch worth a scene beyond what the player asked for; it passes as routine"
        else:
            res = f"{k} episode{'s' if k != 1 else ''} worth a scene beyond the player's asks: " + "; ".join(
                f"{i + 1}. {e}" for i, e in enumerate(eps))
        log(c, "span", x.what, f"{x.days} days, {x.pace}", res)
        print(f"{x.what}: {res}.")
        for row in FORTUNE:
            print(f"  {row[1]}: {row[2]}")


if __name__ == "__main__":
    main()
