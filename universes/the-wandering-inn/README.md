# The Wandering Inn — library guide
type: readme | src: canon | last: s0000 | tags: guide, layout, how-to-find

This library is the world's truth: who everyone is, what every place is like, how magic and classes work, and what happened on every day it covers. It holds nothing about any campaign. Read this file once to know where everything is.

## How an entry is built
Every person, place, faction, big event and subject has a **card**, and, when there is more to know than a card holds, a **dossier** folder beside it with the same name.
- The card (`people/erin-solstice.md`) is the quick read: who or what it is, how it looks and sounds, one line for each era of its life saying where it was and what it was doing, its main ties, and a list of its dossier files.
- The dossier (`people/erin-solstice/`) holds the depth, one subject per file, as many files as the knowledge needs. Load only the file you need.

Standard dossier files:
- **People**: `portrait.md` (presence, voice, habits, how others see them, in written prose), `history.md` (life before the first period file), period files named for their span, `<start>_<end>.md` with Y-M or Y-M-D dates (the day-dated story in that span; a new span adds a new file), `skills.md` (classes, levels by date, Skills, spells), `relationships.md` (everyone they are tied to, by period).
- **Places**: `portrait.md` (what it is like to be there: sights, sounds, smells, daily life), `layout.md` (districts, streets, buildings, rooms), `establishments.md` (inns, shops, prices, menus), `people.md` (who is found there, by period), `history.md`, and period files where the place changes.
- **Factions**: `portrait.md`, `structure.md` (ranks, offices, members by period), `history.md`, `operations.md` (what it does, how, where).
- **Events**: a war or long campaign has one file per battle or phase.
- **Subjects** (`systems/`): each subject is a folder of topic files with an overview card: `systems/classes/`, `systems/skills/`, `systems/magic/` (with the spell catalogue), `systems/peoples/`, `systems/monsters/`, and so on; `systems/_index.md` lists the subject cards.

## Finding things
- By name: each folder's `_index.md` (split into `_index_<a>-<b>.md` parts when long; read every part) has one line per card: file, other names, one-line summary, tags.
- By date: `timeline.md` points to everything. The days from 5620-11-1 to 5621-2-19 are in `timeline/<Y>-<MM>/w<k>.md`, one file per eight-day week, with `timeline/erin.md` as their guide; earlier eras are in `timeline/` era files.
- For a person or place at a given date: read the card, find the era line covering that date, then open the dossier file it names.
- Flavor for a region or people: `texture/_index.md` lists one texture file per region or people. Names, calendar, how Skills and levels are written: `universe.md`.
- Inventing something new that fits (names, prices, settlements, stock people, classes and Skills, monsters, hooks): `generator.md` and its folder `generator/`.

## Conventions
- Dates are Y-M-D in the Zekol count (16 months of 32 days; `calendar.json`). Refs in parentheses are chapter titles, `(wiki)` where only the wiki gives a fact, `` where a fact follows from the sources without being stated.
- Present tense for what someone or something is; past tense with dates for what happened. Where the serial contradicts itself, the library states one fact.
