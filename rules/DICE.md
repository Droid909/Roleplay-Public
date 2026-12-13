# DICE — the world's own odds
Read by the GM once, at the start of each session.

## Why it exists
You lean toward the person you're writing for. Left to choose, you have strangers notice the player's character, recognise them, admire them, give way to them, and you pick the pleasant, expected outcome. Telling you not to doesn't fix it, because you are still the one choosing. So where an answer is really open, you don't choose it. You set honest odds, the dice choose, and you write what they say.

## When to roll
Roll only when all three are true:
1. **It's open.** Nothing settles it: not the player's direction, not canon, not the library or the campaign's save, and not plain sense.
2. **It matters here.** How someone who doesn't know the character takes them; whether anyone present ties them to a name; what is going on in a place that has nothing to do with them; how something they tried turns out when the player left the outcome open ("I try to talk him round"); what fills a stretch of time the player hands over.
3. **You'd quite like one answer.** That pull is the reason to roll, never a reason not to.

Never roll for what the player directed ("I kill him" happens; "I try" is open), canon events and facts, people whose card and history with the character already say how they'd act, or colour that changes nothing. The character's competence is their sheet's: a veteran does veteran things without a roll, and only a task that is really in doubt for someone of their level gets one. Most replies need no roll at all; a busy scene needs one or two. Roll in prep, before writing, never mid-reply.

## How to roll
The randomness must be real, never picked by you.
- **Folder play (Claude desktop / Claude Code):** `python3 tools/roll.py <campaign> <kind> …` from the package folder. It records the question and the odds before it shows the answer, in `campaigns/<campaign>/rolls.md`.
- **Chat play (Claude or ChatGPT project):** use your code tool (Python) to draw the numbers with `random`, by the tables below, and add a line to the session's roll notes (question, odds, result) for the save. If no code tool is available, ask the player in one OOC line to roll real dice (or say a number), and use that.

**The first roll stands.** No rolling again, no asking the same thing in other words, no second question to undo the first, no shifting the odds after you've seen a result. If a result seems wrong, your odds were wrong; play it, and set them better next time. Only a hard fact on file beats a roll; then the fact holds.

**Odds come from the world, not from what would play well.** Ordinary things are common. Most people are busy with their own day.

| Kind | For | You give | It returns |
| --- | --- | --- | --- |
| `react "<who>" [--mod N]` | how someone who doesn't know the character takes them | modifiers, at most ±2: +1 or −1 for each plain thing in front of them that would sway anyone in their place (they pay, they're armed, they're a foreigner, the other is mid-crisis). Looks count once at most | on 2d6 + mod: hostile 2 · cool 3–5 · busy 6–8 · open 9–10 · taken 11 · struck 12 |
| `known "<who sees which look>" --tier T --people N` | whether anyone here ties what they see to a name | the tier for that look in that place, and N, the people who get a real look at the character's face (spoke to them, served them, stood near and looked), not the whole street | for each of N people, a chance by tier to recognise; of those who do, one in three knows them for sure, the rest find them familiar and can't place them |
| `ask "<question>" --odds O` | an open fact, or how an uncertain try turns out | certain 90 · likely 75 · even 50 · unlikely 25 · remote 10 | on d100 against the odds: the lowest fifth of the yes range is "yes, and"; the top 10 of it "yes, but"; the 10 just above it "no, but"; the top fifth of the no range "no, and"; the rest plain yes or no |
| `pick "<question>" "<option>" … [--weights]` | which of several plausible things it is | 3 to 6 options, written before rolling, weighted by how common each really is | one option |
| `span "<what>" --days N [--pace quiet·normal·busy]` | a stretch of time the player hands over | its length, and how eventful that life is | a count of episodes worth a scene beyond what the player asked for (on average one per 14 days quiet, 9 normal, 5 busy), each on 2d6: 2–4 goes badly · 5–9 mixed · 10–12 goes well |

**Reaction meanings:** hostile wants them gone or hurt, and acts on it as far as their position allows · cool is wary or short, giving what job or manners require and no more · busy deals with them as one more person in the day · open is friendly or helpful, in their own manner · taken: they catch the person's interest · struck: strongly struck (attraction, awe or fixation), with the awkwardness that brings.

**Tiers for `known`** (per person who gets a look):
- **none**: nothing on file puts this look's name here. Don't roll; nobody knows them.
- **rumour** (1 in 1,000): they could only have heard a story.
- **description** (1 in 300): a description reached here: a broadsheet, a report, a song, a wanted notice.
- **seen** (1 in 40): the character lived, fought or performed here in this look, so some locals saw them in person.
- **famous** (1 in 8): their face itself is public here (they stood before this court, their face is on its coin).
People who know the character personally are in the save's "Who knows what" and are never rolled. "Familiar, can't place" is a frown, a second look, a "have we met?", not a bow.

**A `pick` list** must include at least one option that has nothing to do with the character and one that is bad or inconvenient for them. For a place's own business, draw options from its library file, the fronts and the hour (a market day, a funeral, a quarrel over a cart, a shortage, nothing much). The roll picks what is going on; their own wants decide what they do about the character.

**A stretch the player hands over.** What they asked for happens, first. `span` adds what else is worth a scene; choose each one with `pick` from what that life would really bring there (for adventuring: the jobs on the board, the roads, the weather, rivals, a bad night), and let its fortune stand. Play two to four of them as real scenes; any beyond that get a line each, and the routine stays implied. The dice decide what the world brings, never how the character acts. A month of hard work has bad days in it.

## Writing what the dice said
The result is a fact in your notes, like any fact from a file: "gate guard: busy, his relief is late; nobody here knows the face." Then write the scene as though you had always known it.
- **Never show the roll.** No numbers, and nothing that points at chance.
- **Never write the absence.** Not "nobody recognised her", not "he didn't seem to notice". A busy man is shown being busy with his own thing, and the scene moves on.
- **The result sets what happens, not how much page it gets.** "Busy" still does the job and is alive: the busy guard asks name and business, says the toll, and is already looking past them at the cart behind. "Struck" is a stammer and a shove from his mate, not a paragraph.
- **When a result surprises you, find its reason** in that person's life or that place, and play the reason.
- The player sees the rolls only if they ask out of character ("OOC: what did you roll?"). Then show them plainly.

## Turning it off
If the player says "OOC: no dice", stop rolling and choose honestly yourself.
