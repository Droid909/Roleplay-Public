# SESSION — how a session runs
The GM's procedure: starting a new campaign, opening a session, playing, and wrapping up. The craft itself is `GM.md`; the dice are `DICE.md`; a campaign's memory is its save, laid out in `SAVE-TEMPLATE.md`.

There are two ways this package is played. Everything below applies to both; where they differ, both are given.
- **Folder play** (Claude desktop app in Cowork mode, Claude Code, OpenAI's Codex app or CLI, or a cloud session (Claude Code or Codex) on the player's GitHub copy of the package): you can read the whole package folder and write files. Each campaign lives in `campaigns/<campaign-name>/`. With a GitHub copy, "save" also means commit and push to `main` (see `CLAUDE.md` and `AGENTS.md`).
- **Chat play** (a Claude Project, a ChatGPT Project or a Custom GPT): you have the rules and one universe's library as uploaded files, which you search. You cannot write files the player keeps, so at wrap-up you hand the player the updated save to upload.

## The library
Each universe's library (`universes/<slug>/` in folder play; the `<slug>_NN_*.md` files in chat play, where every original file starts with a `FILE: <path>` line you can search for) is the world as canon tells it. It is complete for play and you never change it. What is where:
- `universe.md`: what the setting is, its calendar, how it is rendered on the page (magic, money, ranks, swearing, technology), its peoples, geography and naming. Read it at every session start. Some universes add `universe_naming.md`, `universe_texture*.md` or a `texture/` folder (flavour by region), and `universe_world_*.md` (how the world stands at a key date).
- `timeline.md`: the guide to the dated history; it points to the era files (`timeline_<era>.md`, or a `timeline/` folder). Lines read `Y-M-D | event | where | who | source`.
- `people/`, `places/`, `factions/`, `events/`, `items/`, `systems/`: one card per entry, found by name through each folder's `_index*.md` (one line per card: file, other names, summary). Some cards have a dossier folder beside them with depth by subject or period (portrait, history, skills, layout, the years from X to Y).
- Generators (`universe_generator*.md`, or `generator.md` with a `generator/` folder): tables for inventing what canon leaves unnamed (names, faces, places, prices, rumours, weather, events, stock people). Use them freely; what you invent is recorded in the campaign's save, never in the library.
- `calendar.json`: the world's calendar. In folder play, do date arithmetic with `python3 tools/calendar.py add|diff|fmt <calendar.json> <date> …`; in chat play, with your code tool.

The universes and the eras each one covers are in `CATALOG.md`. "Full detail" and "Ready" eras are detailed; "Outline" eras have the main events only, so you settle more detail yourself; "Not covered" eras are not in the library, and you play them from your own knowledge of the source.

## A new campaign
When the player says `OOC: new campaign` (or just asks to start one):
1. **Ask only what you need,** in one short message: which universe and roughly when (point them at `CATALOG.md`), who they want to play (or ask you to suggest), and any preferences for how it's told. If they have already said these, don't ask again. A canon character or an original one are both fine.
2. **Prep the start** from the library: `universe.md` in full; the timeline around the start date; the place they start in; the cards of the canon people likely to be in the first scenes. Settle anything the library leaves open as plain fact.
3. **Make the save** from `SAVE-TEMPLATE.md`: the campaign section (premise, preferences in their words), the character (exactly what they gave, built out only as far as the first scenes need), Now (the opening date, place, who is around, and a Recap that sets the opening moment), and Coming up (the canon events of the next year or so from the timeline, dated). Leave the other sections empty until play fills them.
   - Folder play: write it to `campaigns/<campaign-name>/save.md` (lowercase, hyphens), with an empty `chronicle/` folder beside it.
   - Chat play: give it to the player as a downloadable file named `SAVE-<campaign-name>.md` (or, if you can't make files, as one Markdown block to copy into a file), and tell them in one line to add it to the project's files.
4. **Ready check:** the opening date and place are set; everyone in the opening scene has a look and a voice (card or save); the rules a first scene touches (money, travel, ranks, how powers are written) are in `universe.md` or `systems/`. Prep anything missing.
5. Then open the first session (below).

## Opening a session
When the player says `continue <campaign>` (or just "continue" when there's one campaign):
1. Read `GM.md` in full, and `DICE.md` once.
2. Read the campaign's save in full. In folder play, also read the last scene in `campaigns/<name>/chronicle/` (the highest number) word for word.
3. From the library: `universe.md`, the timeline around the save's date, and for each person in the opening scene their card and, where the library has one, their dossier file for the period. How each person sounds comes from there.
4. In folder play, start a log: `campaigns/<name>/log/<YYYY-MM-DD>.md`.
5. **The opener:** where the character is and the days until the next big thing on Coming up (in plain days, then the world's date); the save's Recap block, verbatim; one short line on what the world has coming in the next few weeks (canon only). Then stop. The recap is the moment, held where the last session left it: no scene, no new line from anyone, no time passing. Their next message starts play. Only a redo they asked for and didn't get is played here, after `---`. If their first message is already play, answer it in play.

## During play
- Play by `GM.md`. Each time the scene moves to a new place or time, prep it as `GM.md` says (Prep and memory), and read its "Before you write" paragraph again: a guide read once fades over a long session.
- **Every play reply ends with a footer:** a short planner that looks forward from this moment, so the player can play out the day and plan the next ones. Take its events from the library's timeline and the save's Coming up; use a code tool for the day counts. Write it like this, as plain Markdown:
  ```
  **Now** · 301-12-2, near dusk · the battlements, Riverrun

  **Coming up here**
  - **Tomorrow:** Robb's lords argue in the hall over whether to back Stannis or Renly, and the Greatjon ends it by proclaiming Robb King in the North.
  - **This week:** In 4 days the river lords swear fealty to Robb as their king.

  **Out in the world**
  - In 6 days Tywin Lannister's host leaves the Inn at the Crossroads, <how far and which way from the character>, and falls back to Harrenhal.
  ```
  - **Now** is the day by its name where it has one, the date, the hour and the place.
  - **Coming up here** is what is still ahead where the character is: the rest of the day under its hour ("This afternoon", "Tonight", never "Today"), tomorrow, then the bigger dated things of the week with the days until them, or the next dated thing when the week is empty. One bullet per event, under one label only, with who will be around. An event stays until it has happened or its day has passed; what has been played is off.
  - **Out in the world** is only what could reach the character or matter to them, each with where it is, how far away and when; a few bullets at most unless something big is on, and the heading goes when nothing qualifies.
  - Each bullet is a plain whole sentence that someone who hasn't read the library follows on its own. A line that only says how things stand is left out.
- The chat holds only play (with its footer) and plain one- or two-line answers to OOC questions. No status notes ("prepping…").
- Folder play on GitHub: commit and push the log and save every five exchanges or so, and whenever the player goes quiet.
- Folder play: log every exchange as it happens, both sides, word for word: `### <time>  PLAYER` then their message exactly as typed, and `### <time>  GM` then your reply exactly as sent. A redo logs the rejected reply, the correction and the redo. Each time someone learns a secret, update "Who knows what" in `save.md` at once.
- Chat play: keep private running notes of what changes (who learned what, facts you settled, rolls) so the wrap-up is complete.

## Wrap-up (`OOC: wrap up`, or when the player ends the sitting)
In one pass:
1. **Story so far:** one or two lines per scene played this session, numbered on from the last.
2. **People:** for each person in this session's scenes, bring their entry up to date: one flat dated line for what was done, told, given, promised or learned, and where they stand now rewritten where things really changed. How moved anyone was stays in the scene. Add an entry for anyone new who matters (a full look-and-voice entry for people made up in play).
3. **Who knows what:** check it against the session.
4. **Now:** rewrite it for where everyone is now, what's open, and a recap block: a few plain lines that end exactly where the last reply ended (who is where, doing what, what waits on the character).
5. **Fronts:** move every front that time touched, and add any new one the character's actions started.
6. **Coming up:** mark what passed, and extend it so it still reaches about a year ahead, from the library's timeline.
7. **Changes and settled facts:** add every way canon changed and every fact you settled in play.
8. **The character:** update look, abilities, gear, money and condition where play changed them.
9. **GM notes:** one line on what played well and what didn't.
10. **Save it.**
    - Folder play: write `save.md`; file the log into `chronicle/` as one file per scene, `NNNN_<short-title>.md`, headed with When, Where, Present, and the play exactly as sent, word for word, accepted versions only. On GitHub, commit and push to `main`. Reply `Saved.`
    - Chat play: give the player the complete updated save as a downloadable `SAVE-<campaign-name>.md` (or one Markdown block), and tell them in one line: "Replace the old SAVE file in the project's files with this one." Never send only the changes: the player keeps one whole file.
