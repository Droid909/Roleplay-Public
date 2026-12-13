# the-wandering-inn library — core
Part of this universe's library for chat play. Each original file begins with a `===== FILE: <path> =====` line; paths match the folder version (`universes/the-wandering-inn/<path>`).


===== FILE: README.md =====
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


===== FILE: universe.md =====
# The Wandering Inn
type: universe | src: canon | last: s0000 | tags: fantasy, litrpg, web-serial

## Identity
Web serial by pirateaba since 2016, past Volume 10 and ten million words. A levelling world of Drakes, Gnolls, Humans, Antinium and Goblins where classes and Skills shape every trade and war; Earthers like Erin Solstice are pulled into it. Tone: slow, humane, funny, then brutal.

## Sources
1. https://wanderinginn.com/ — chapters; Volume 1 (2023 rewrite, rw1-xx) and Volume 2 need a Patreon login, Volume 3 on is free.
2. https://wiki.wanderinginn.com/<Page>?action=raw — the chapter-cited wiki, raw; its Chapter_Timeline gives early-volume day counts.

## Calendar
Sixteen months of 32 days, each four eight-day weeks ending in three rest days (Calendar_System; 9.14, 9.39, 10.43). Seasons: Spring 1–4, Summer 5–8, Autumn 9–12, Winter 13–16. Month names: Caelhic (1), Vernhal (2), Ostrem (3), Rerrk (4), Haldis (5), Sunnet (6), Solla (7), Eviun (8), Norium (9), Corrent (10), Ashwane (11), Duskell (12), Liuwhe (13), Mouring (14), Elfebelfast (15), Thawmere (16). Canon names eight; Vernhal, Ostrem, Haldis, Sunnet, Corrent, Ashwane, Duskell and Thawmere are this hub's (2026-12-06). Weekdays Beithday, Saelsmorn, Liriean, Nendas, Tirenv, Lundas, Laudas, Zenze; every month opens on Beithday. Summer Solstice 6-32; Winter Solstice 32 Mouring, both moons full (9.66). Years run on Rhir's Zekol count; northern villagers also count "After Flos" (A.F. = Zekol − 5598; 3.00 E; wiki Timeline). People age as on Earth (9.40).
- Erin arrives 5620-11-1; Battle of Liscor 5621-2-18; Volume 6 5621-2-19 to 4-32; Volume 7 from 5-1 (Pallass's Wyverns 5-14, Erin shot 6-27, Solstice 6-32: universe_world_5621-6-32.md); Volume 8 7-1 to 8-23 (universe_world_5621-8-23.md); Volume 9 8-24 to 16-1 (Solstice 14-32, Roshal takes Erin 15-1, found 16-1: universe_world_5621-16-1.md). Daily: timeline/erin.md.
- Header form: `Nendas, 4 Caelhic, 5621 Zekol (Spring)`.

## Rendering
- Classes, Skills, spells and conditions in capitalized brackets: [Innkeeper], [Basic Cleaning], [Fireball]. Levels: a Level 23 [Guardsman]. Never "lvl".
- Announcements come only in sleep or unconsciousness (undead and faith classes awake), a flat genderless voice, each alone on its line, shaped so (canon: System_messages):
  `[Scout Class Obtained!]`
  `[Scout Level 4!]`
  `[Skill – Quiet Step Obtained!]`
  `[Skill Change – Quick Draw → Lightning Draw!]`
  `[Skill – Loud Voice Lost.]`
  `[Conditions Met: Warrior → Commander Class!]`
  `[Spell – Stone Dart Obtained!]`
  `[Class Consolidation: Mage and Warrior → Spellblade!]`
  On waking, narration gives what was heard and the Skill's name only; its effect is learned by use.
- A Skill's effect is shown physically, never as a stat: the arrow bends to the mark. Power is sensed only by Skill ([Appraisal]) or bearing; a level is printed only when a character states it.
- Spells run on will and mana, named in brackets; mages speak tiers, "a Tier 3 spell", most topping out there (systems/magic/tiers.md). Spent mana: shaking, then fainting.
- Money: 10 copper = 1 silver, 20 silver = 1 gold (5.06); northerners often say bronze for copper, and "penny" informally (6.19 H, 6.25). Words in dialogue, numerals in lists. Meal 2–5 copper; decent room 2 silver; weak healing potion a few silver, a good one 1–2 gold (2.07, 2.15); fine steel shortsword 2 gold; laborer's day 3 silver; Gold-rank enchanted blade 3,000 gold (canon: Currency). Calanferian coin is thinner, richer in gold (10.01).
- No living faith: everyone holds the gods dead and swears by them; there is no religion, no [Priests], no churches, services, holy days or Sunday (systems/history/gods-and-the-old-war.md; systems/classes/faith-horror-and-hero-classes.md). Narration, songs and scenery keep to this as dialogue does: no priest, parson, sermon or "found religion". Earth faith words mean nothing to anyone but an Earther. The exception: the Free Hive's [Priests] work real miracles (Interlude – Hectval Pt. 2). A few gods survive, unknown to the world (8.85).
- Distances in miles; letters go by Runner, or by [Message] for silver or gold.
- Adventurer ranks Bronze, Silver, Gold, Named; Named is a title known by deed; Gold is about Level 30 (4.27). Level 30 is a handful per town, 40 true achievement, 50 a national asset, 60 world-shaking; class changes land on tens (systems/classes/levels.md).

## Peoples
One spoken tongue for all; Drakes write their own cursive (1.05, 1.11). Bodies, lifespans and customs: systems/peoples.md.
- Drakes: scaled, one dominant colour, moods in the tail; under one in a thousand Oldblood, winged or breathing; proud, quarrelsome; "lizard" a grave insult.
- Gnolls: hyena-folk of Great Plains tribes and Drake cities; noses read fear and lies; debts paid to the coin; white fur a dread omen; barred from magic by Drake magicore until 5621 (8.42).
- Antinium: four-armed chitin; Workers, Soldiers and Queens in Hives under Drake cities by treaty; the "Black Tide".
- Goblins: small, green, red-eyed; adult at three; Hobs and memory-bearing Chieftains; killed on sight, ears bountied.
- Humans: north Izril (Five Families, no kings), Terandria (monarchies, knights), Chandrar (robes, slavery), Baleros's companies.
- Also: Half-Elves (Elves extinct), Dwarves, String People, Selphids (corpse-riders), Dullahans (armour is rank), Centaurs, Lizardfolk (Baleros's most numerous; rare evolutions Nagas, Lamias, Gorgons, Quexal), Fraerlings, Garuda, Minotaurs, Beastkin, Drowned People, Vampires (living, sun-burned, never level) (6.01, 6.05 D, 6.20 D).

## Geography
- Izril, 8,000+ miles long (cracked across the Great Plains in 5621, a new land raised south: 8.85): Humans north (First Landing, Invrisil, Celum, Reizmelt), the High Passes across it, Liscor in the one safe gap, Drakes and Gnolls south (Walled Cities Pallass, Manus, Zeres, Salazsar, Oteslia, Fissival; Great Plains; Bloodfields), Hivelands farthest south (1.34). Liscor–Celum ~88 miles; Liscor–Pallass ~380–400; Celum–First Landing ~4,000 (2.09, 6.56).
- Terandria, north of Izril: Calanfer (House Marquin; Dawn Concordat with Kaliv and Gaiil-Drome), Ailendamus, Noelictus, Pheislant, Desonis, Erribathe, Kaaz, Deríthal-Vel (1.39 R; 6.44).
- Chandrar, largest, south and south-west of Izril round the Zeikhal: Reim (north-east), Germina, Hellios, Jecrass, Belchan, Pomle, Tiqr, Khelt (ruled by its undead), Nerrhavia's Fallen, Illivere, Savere, the Empire of Sands, Roshal (slavers) (2.06, 4.00 K, 6.12 K–6.15 K).
- Baleros, west of Izril, jungle and plains ruled by the Four Great Companies; ports Talenqual, Daquin, Cinfal; Elvallian, the Titan's city and school (1.00 D, 1.39 R, 6.04 D–6.07 D, 6.21 D).
- Rhir, north-west: the Blighted Kingdom against the Demons (1.00 C). Wistram: island academy in the central sea. Crossings take two to seven weeks (systems/travel-and-communication/).

## Naming
- Terandrian nobles: given + "du" + house (Reclis du Marquin); commoners one name, perhaps a trade or town byname (Hrome); knights "Ser"/"Dame". Original: Alvere du Castelain, Dame Perinne, Tobis the miller.
- Izril Humans: given + house surname (Magnolia Reinhart, Bethal Walchaís). Original: Edrin Harrowell.
- Drakes: given + compound scale-word surname (Zel Shivertail, Relc Grasstongue). Original: Vessk Emberscale. Garuda raised among Drakes take such surnames (Bevussa Slenderscale); others, like Minotaurs, go by name + "of" + home (Chaita of Keymos, Bezale of Maweil).
- Gnolls: clustered consonants + tribe (Krshia Silverfang, Urksh of the Stone Spears). Original: Tkrn Weatherfur.
- Antinium: Workers unnamed; Individuals take a plain word (Pawn, Bird); Prognugators consonant strings (Klbkch, Xrn); Painted Soldiers are named for their paint (Yellow Splatters).
- Goblins: one blunt word from a Shaman (Rags, Tremborag); without one, nicknames (Headscratcher, Numbtongue) (3.17 T).
- Chandrar: resonant single names, sometimes with a deed-title (Flos Reimarch, Gazi Pathseeker, Takhatres). Original: Semra Dunewarden. Khelt's ruler: "<name> of Khelt", Eternal Majesty (Fetohep).
- Baleros: Centaurs given + surname or epithet (Perorn Sadiluc, called Fleethoof; Marian Felthof; Charlay the Dustrider); Lizardfolk short names (Quexa, Quallet, Umina Caxical); Dullahans single names (Maughin, Eldima, Cameral); Selphids keep one name through every body (Jelaqua Ivirith).
- Vampires: given + "val" + family (Serafierre val Lischelle-Drakle). Witches: "Witch <Name>" or a craft title (the Stitch Witch, the Tea Witch).
- Half-Elves: nature compounds (Ceria Springwalker). Fraerlings: Niers Astoragon.

## Texture
Daily life per region or people: texture/_index.md.

## Register
Grounded and real; no softening added. Potions mend flesh, not death, which is permanent save by rare costly magic; resurrection costs ten levels (1.63). Humor constant, banter and absurdity, even when grim. Swearing runs on "dead gods," ancestors and rot. Slavery, Goblin slaughter, prejudice and war crimes are shown plainly and judged by consequence, never by the narrator.


===== FILE: calendar.json =====
{
  "name": "Innworld reckoning (Rhir's Zekol count)",
  "months": [
    {"name": "Caelhic", "days": 32},
    {"name": "Vernhal", "days": 32},
    {"name": "Ostrem", "days": 32},
    {"name": "Rerrk", "days": 32},
    {"name": "Haldis", "days": 32},
    {"name": "Sunnet", "days": 32},
    {"name": "Solla", "days": 32},
    {"name": "Eviun", "days": 32},
    {"name": "Norium", "days": 32},
    {"name": "Corrent", "days": 32},
    {"name": "Ashwane", "days": 32},
    {"name": "Duskell", "days": 32},
    {"name": "Liuwhe", "days": 32},
    {"name": "Mouring", "days": 32},
    {"name": "Elfebelfast", "days": 32},
    {"name": "Thawmere", "days": 32}
  ],
  "seasons": [
    {"name": "Spring", "months": [1, 2, 3, 4]},
    {"name": "Summer", "months": [5, 6, 7, 8]},
    {"name": "Autumn", "months": [9, 10, 11, 12]},
    {"name": "Winter", "months": [13, 14, 15, 16]}
  ],
  "weekdays": ["Beithday", "Saelsmorn", "Liriean", "Nendas", "Tirenv", "Lundas", "Laudas", "Zenze"],
  "times_of_day": ["dawn", "morning", "midday", "afternoon", "evening", "night"],
  "format": "{weekday}, {day} {month}, {year} Zekol ({season})",
  "epoch_note": "Year count is Rhir's Zekol reckoning (1 Zekol follows the end of the Creler Wars). Erin Solstice arrives in Innworld in autumn of 5620 Zekol (= Year 22 A.F., After Flos; A.F. = Zekol minus 5598). Sixteen months of 32 days (four eight-day weeks); every month begins on Beithday; the last three days of each week are the weekend. Winter Solstice = 32 Mouring. Canon names eight months (Solla 7, Eviun 8 and Norium 9 among them; Weris is Ailendamus' own month name, not this count's); Vernhal, Ostrem, Haldis, Sunnet, Corrent, Ashwane, Duskell and Thawmere were settled for this hub (2026-12-06)."
}


===== FILE: generator.md =====
# Generator
type: system | src: canon | last: s0000 | tags: generator, names, prices, settlements, npcs, classes, skills, monsters, bounties, hooks, rumours, invention
one-line: quick rules and ready tables for inventing people, places, prices, classes, Skills, monsters and hooks that fit the world anywhere and any year from 5547 to 5621, without research

## How it works
The library holds what the world is; the generator holds how to make more of it on the spot. When a scene needs someone or something canon does not name, a passing [Guardsman], a village on the road, the price of a lantern, a monster in a cave, take it from here and it fits.
- **Canon first**: a named canon person, place or price always beats a generated one. The generator's files point to the owning library files where canon lists already exist.
- **Order**: name it (names), place it (settlements), people it (npcs), price it (prices), give it power (classes-and-skills), give it trouble (monsters-and-hooks).
- **Fit**: every generated thing keeps the world's rules: one tongue, coin of copper, silver and gold, classes and Skills in brackets, no living faith, Goblins hunted, levels hidden unless spoken (universe.md).
- **Era**: the tables cover Izril, Terandria, Chandrar, Baleros, Rhir, Wistram and the seas from 5547 to summer 5621; where a table has an era line, use the one for the year in play, and check the timeline so a generated thing never contradicts a dated canon event.
- **Grain**: one name, one detail, one want is enough for a passer-by; a recurring figure gets a class, a level range, two Skills and a hook.

## Rendering
Generated things are rendered exactly as canon ones: Skills and classes in capitalized brackets, effects shown physically, prices spoken in coins ("two silver and six copper"), levels guessed from bearing (universe.md, Rendering).

## Dossier
- `generator/names.md` — ready names per people and region (Humans of north Izril, each Terandrian kingdom, Chandrar, Baleros, Rhir; Drakes by city; Gnolls by tribe; every other people), houses, inns, shops, ships, teams, companies, nicknames.
- `generator/prices.md` — one price list for play: food, drink, rooms, rent, clothes and tools, travel and [Message], gear, potions, magic, animals, slaves, wages, soldiers' pay, Guild fees and bounties, tolls; wartime and season shifts, regions, and eras from 5547 to 5621.
- `generator/settlements.md` — each kind of settlement by region, a ready set of named ones with leader, watch, guilds, inns and a problem per era, trouble by era and region, and a five-line method.
- `generator/npcs.md` — stock people for every common job, by region and army, with class and level range, two Skills, look, want and era notes.
- `generator/classes-and-skills.md` — how class and Skill names are built, what levels mean at the table, inventing a class, Skill or spell, worked examples by tier and by region.
- `generator/monsters-and-hooks.md` — monster tables by region with rank and bounty, inventing and grading monsters, dungeons and ruins, hooks by region and by era, rumours.


===== FILE: universe_world_5621-16-1.md =====
# The Wandering Inn — the world on 5621-16-1, a month after the Winter Solstice, when word comes that Erin Solstice is found
type: universe | src: canon | last: s0000 | tags: world-state, 5621, winter-solstice, night-of-bloodtear, erin, liscor, izril, new-lands, chandrar, terandria, baleros, rhir, wistram, khelt, roshal, antinium, kasigna

Companion to `universe.md`: how things stand on 5621-16-1, one month after the Winter Solstice, the night word reaches the inn that Erin Solstice is found. The world before: `universe_world_5621-8-23.md`. Day by day: `timeline/erin.md`.

## The day
- At the Winter Solstice (14-32) time stopped at the last minute and Kasigna raised ten thousand Draugr against the inn on the Floodplains of Liscor, and the dead rose worldwide against those who had refused her. Halrac's arrow and Cauwine ended it; Kasigna is fallen, her land of the dead poured into Hellste, where the dead now go, Kevin among them (9.66, 9.67 Pt. 1–2, Epilogue).
- Just after midnight (15-1) Roshal struck: Erin was drugged, collared and teleported out to sea. She freed the slave ship with the Lucifen and steered it into the sea battle near Wistram, the Night of Bloodtear; there Silvenia polymorphed her and the ship was destroyed (9.68, 9.70 Pt. 1–3).
- Erin drifted for a month, half a foot tall, on driftwood with her bag of holding and a jar of Apista's honey. She is [The Wandering Innkeeper] Level 55; she refused every capstone offered and was given a Skill made for her alone, a box that appeared in her inn. Word comes past midnight on 16-1 that she is found; Lyonette guesses Baleros (9.70 Pt. 3, Epilogue).

## Southern Izril
- Liscor: the Solstice of Liscor killed Tersk, Sest, Jeiss, Tekshia, Gershal of Vaunt and many more; Bird died as the secret Second Queen of the Free Antinium and has sent word he will recover; Kevin was shot dead in Invrisil. Liscor has finished burying its dead and mending its gates; Tekshia has a street and a statue (9.57 B, 9.67 Pt. 2, 9.68, Epilogue).
- The inn, nearly burned, was carried by the Antinium far southeast of the city; its door still reaches Liscor, Celum, Esthelm, Invrisil, Riverfarm and Pallass. Lyonette, now [Princess of the Inn], runs it with Mrsha and Nanette; its Goblins are gone but for the staff, Joseph has moved out, Imani lost an eye, Hexel will build a new foundation. Liscor's army still faces Hectval; no peace is signed (9.57 B, Epilogue).
- The Drakes: Pallass is diminished, its army broken in Chaldion's charge, whom Kasigna refused to let die. Salazsar's old Drakes under Zail beat Fissival at Sserys' Line and Fissival surrendered; Ilvriss, under Erin's Heroic Quest, digs in the north. Zeres signed a cessation with Khelt; the Drowned Folk seized Covieke (9.26 F, 9.51 Z, 9.52, 9.56, 9.67 Pt. 2, Epilogue).
- The Great Plains: the tribes built the Meeting of Earths settlement; Feshi, graduated [Strategist] by Niers, leads Weatherfur; undead struck the Meeting at the Solstice; Gnoll tribes are moving north (Interlude – Beginnings, 9.67 Pt. 1, Epilogue).
- The Antinium: the Flying Queen sided with Kasigna and her Pivr killed Alcaz; after weeks of the first Hive infighting she moved her Hive away, and Pivr and Anand were brought back in new bodies; Xrn gave up her body; the Grand Queen named Roshal's freed slaves Sha-Antinium (9.67 Pt. 2, Epilogue).
- The new lands: Nombernaught, the Drowned port, rose off the new shore; half-Elves, Dwarves, Earthers, a Demon colony and Terandrian ships stake claims (Interlude – Singing Ships, Interlude – The Competition, Epilogue).

## Northern Izril
- Magnolia Reinhart and Ressa lie in Invrisil, shot with cursed bullets no healer can draw out; Magnolia's binding on her family broke at the Solstice and the Reinharts run free. Bethal betrayed Xitegen, Kasigna raised Thricia Walchaís, and the Five Families met at First Landing over House Walchaís (9.67 Pt. 2, 9.68, Epilogue).
- Tyrion Veltras, now [Lord of the Pursuit], means to follow Ryoka; Oswen was destroyed in the Solstice (9.67 Pt. 1, Epilogue).
- Riverfarm: Laken's Goblinlands held against Xitegen's adventurers on 14-5, where Erin knighted the Order of Solstice, Normen Grandmaster; the Order brings Rheirgest's homeless villagers south (9.41 Pt. 3, Epilogue).
- Tolveilouka, wounded by Taletevirion, entered Erin's garden at Christmas and was driven off (9.38 TV, 9.55 Pt. 2).
- Az'kerash sits in his broken castle: Ijvani is dead, Nerrhavia has left, and Toren fled with Maviola; he means to bury Ijvani and set out (Epilogue).

## Chandrar
- Reim: Flos means to take Izril as a campaign while he conquers Nerrhavia; Silvenia parleyed with him at Reim's fortress (Interlude – The Great Race, 9.46 S).
- Khelt: Fetohep named Pewerthe his heir and settled the Gnoll tribes he took in; Vizir Hecrelunn took a province as New Khelt; undead struck Khelt at the Solstice; on the Night of Bloodtear Fetohep's vault scrolls fell as dust on Lailight Scintillation and then on Paranfer (Interlude – The Competition, 9.26 F, 9.67 Pt. 1, 9.70 Pt. 3).
- Nerrhavia's Fallen lost again at Pomle: Savere destroyed the oasis, but Orjin retook it and Thelican died; a ten-year peace holds and Orjin is allied with Nsiia of Tiqr (9.35 O, 9.59 O).
- Roshal is struck and suspected: Iert drowned in the deep, and Pisces and Colth, set down off Chandrar by Silvenia, are bound there to free their friends; Rémi Canada, scarred, broadcasts that truth spells can be faked (9.70 Pt. 3, Epilogue).

## Terandria
- The first Terandrian fleet was destroyed in the Night of Bloodtear: Prince Iradoren of Erribathe, Altestiel and many knights are dead, and the Iron Vanguard under Greydath turned on the fleet. Terandria answers by sending a second, larger fleet (9.70 Pt. 1–3, Epilogue).
- Ailendamus: the war with Pheislant goes on; twenty-four Lucifen died at sea, Visophecin is stripped of his title and banished, and Uziel holds the link with Rhisveri (Interlude – Age and Tales, Epilogue).
- Wistram is a shambles: Verdan died shielding Erin, its weather spell was cut, and Eldavin cut a live link when Rémi asked whether he had a hand in the killings (9.70 Pt. 2, Epilogue).

## Baleros and the seas
- Niers destroyed the Gathering Citadel and freed Geneva; Elvallian held against Jungle Tails; Paeth on the coast was relieved; the Dyed Lands still burn; Rhir sent forces with Tom (9.05 NPR, 9.23 GGGGGGGGG, 9.29, Interlude – Age and Tales).
- Perorn lives, saved by Yamath's last potion; Yamath and Ixeth are dead (Epilogue).
- The Throne's Will came ashore with Rabbiteater, Seraphel, Ksmvr, Vofea, Revi and Ryoka, near many Goblin fires; Ceria was picked up by a fishing ship and Yvlon walks the seabed (Epilogue).
- At sea: the Kraken, roused by Belavierr, lies dead; Terandrians still hunt pirates and the Iron Vanguard; Maxy bought his crews' freedom; Cauwine has worshippers among the Sariant Lambs (9.70 Pt. 3, Epilogue).

## Rhir
- Silvenia sank Rhir's lead ship bound for the new lands, then the three Deaths toured Chandrar and came home. On the Solstice Kasigna struck Rhir and Cauwine tempted its Antinium; Rhir's Earther [Heroes] fell on the Night of Bloodtear, Othius turned Rhir's wrath on Erin, and Paranfer was struck (9.38 TV, 9.46 S, 9.66, 9.70 Pt. 3).


===== FILE: universe_world_5621-6-32.md =====
# The Wandering Inn — the world at the Summer Solstice, 5621
type: universe | src: canon | last: s0000 | tags: world-state, summer-solstice, 5621, izril, chandrar, terandria, baleros, rhir, wistram, earthers, fae

Companion to `universe.md`: how things stand on 5621-6-32, the Summer Solstice, and the dawn of 7-1. Day by day: `timeline.md`.

## The Solstice night
- At sunset the sun is eclipsed across the world. The fae's Summer Court comes to Laken Godart's iron-free ground at Riverfarm, where Tyrion Veltras, the heads of Houses El, Terland and Walchaís, adventurers and the Players of Celum attend (Solstice Pt. 1, Pt. 2).
- Ryoka Griffin passes through the fae's gateway to find a cure for Erin Solstice, touches a scroll in Rhisveri's hoard in Ailendamus and loses it; Oberon names her a friend of the fae and she steps back to Riverfarm after midnight. The gateway closes and the fae withdraw from this world (Solstice Pt. 9).
- In Paranfer King Othius IV runs a second summoning, ten times the first: about a thousand people from Earth, almost all [Heroes], arrive in the Blighted Kingdom, three Antinium Hives on Rhir vanish, and Silvenia, the Death of Magic, screams at the fools. On 7-1 Othius tells the world, under [A King's Truth], that the Demon Kingdom cast the spell (Solstice Pt. 9).
- Every Earth device in the world lights with "The Gods are alive", sent through Aaron Vanwell's phone at Wistram by the god Emerrhain; the Archmages cannot trace it (Solstice Pt. 9, 8.04 T).
- Ivolethe buries Az'kerash's castle under summer snow and cuts Belavierr's threads; the two dig out saying the threads are torn (Solstice Pt. 8, Pt. 9).

## Southern Izril
- Liscor is at war with Hectval, Drisshia and Luldem. On 6-27 Hectval squads shot Erin Solstice with poisoned bolts outside her inn; Xrn froze her and Hedault enchanted the ice, and she lies on a bier in her Garden, protected and not living (7.61, 7.62).
- On 6-28 Liscor's force (the 4th Company, the Watch, adventurers, Esthelm and Celum volunteers) destroyed Hectval's 3rd Regiment and beat the alliance's army, about a thousand Antinium joining against Xrn's order; Maviola El died there. No peace is made; the Watch holds the city at a third of its strength (7.62).
- Pallass watched and would not intervene; Chaldion cut ties with the alliance. Manus's Dragonspeaker Luciva declared a new state of war with the Antinium; the Hives stand on alert (7.62).
- Liscor is a third larger with a new western district, full of Humans; the road round the Bloodfields to Hectval is open. Klbkch is being rebuilt in the Silent Hive (7.51, 7.52; texture/liscor-new-districts.md).
- Pallass is rebuilding after the Frost Wyvern weyr killed about 5,600 there on 5-14 (7.04).
- On 7-1 the Meeting of Tribes begins on the Great Plains. Krshia and the Silverfangs are on the road to it (Solstice Pt. 9; 7.62).
- Goblinhome, Rags's fortress in the High Passes, holds tamed Wyverns and a settling clan of Ogres (7.43 G, 7.62).

## Northern Izril
- In the run to cure Tyrion Veltras's poisoned sons (6-20 to 6-24) the north fought the Guild of Assassins: the battle of Invrisil on 6-23, Lord Toldos Everight and Harbormistress Gresaria Wellfar dead. The Circle of Thorns and the Guild are declared enemies of the Five Families and all Izril; the Guild's First Landing headquarters is destroyed and its agents hunted. Ryoka is named a Courier (7.58, 7.59, 7.60).
- Magnolia Reinhart has left the north by sea for Oteslia and is at sea on 7-1 (7.45, 7.62).
- Riverfarm's Unseen Empire includes the Goblinlands, where Goblins have rights (7.61).
- Niers Astoragon left Baleros on 6-27 and, ambushed by bounty hunters, is alone on foot in the High Passes; the Iron Vanguard offers 800,000 gold for him alive (8.14 N).

## Chandrar
- Reim is at war with a coalition of about twenty nations, Nerrhavia's Fallen, the Claiven Earth, Savere and Medain among them, declared on 6-7. Flos spent [Army of the King] at Medain; on the Solstice he charges (7.47 K, 7.48 K; Solstice Pt. 1).
- Jecrass's King Raelt was taken at Medain on 6-7; his daughter Jecaina rules as [Queen (Temporary)], squeezed between Reim and Medain (7.47 K, 8.08 J).
- Hellios lives under Reim, with Gnoll tribes settling the land Flos gave them; Tiqr, fallen 4-15, is carved up among its conquerors; Khelt stays apart (7.10 K, 8.08 J).

## Terandria
- Ailendamus has been at war with the Dawn Concordat (Calanfer, Kaliv, Gaiil-Drome) since 6-8: its armies are over Kaliv's border and its ships blockade Pheislant (7.48 K, 8.06 RT).
- Talia Kallinad's knights of the Order of Seasons, Rabbiteater among them as Ser Solstice, escaped Ailendamus's coastal camp on 6-26 and ride for the Order's keep (Interlude – The Innkeeper's Knight).

## Baleros and the seas
- The Great Companies fight on; the Forgotten Wing is without its Titan. Earthers live at Talenqual under the Featherfolk Brigade; Luan is missing at sea off Baleros (7.44, 7.61, Solstice Pt. 2).
- Wistram holds about forty Earthers and has recalled its Archmages for a month-long gathering; Eldavin, Teriarch's guise, and Archmage Valeterisa are sailing to it. Wistram's news network broadcasts to every continent (7.55 E, Solstice Pt. 1, 8.04 T).

## Rhir
- The Blighted Kingdom lost its Fifth Wall on 6-1 to Silvenia, who has returned as the Death of Magic, and rebuilt it within the week; Manus's Cirille died there (7.36 C).


===== FILE: universe_world_5621-8-23.md =====
# The Wandering Inn — the world on the evening of 5621-8-23, when Erin Solstice wakes
type: universe | src: canon | last: s0000 | tags: world-state, 5621, great-plains, meeting-of-tribes, erin, izril, chandrar, terandria, baleros, rhir, wistram, khelt, ailendamus, seamwalkers

Companion to `universe.md`: how things stand on 5621-8-23, the day of the last battle of the Meeting of Tribes, and that evening, when Erin Solstice wakes. The world before: `universe_world_5621-6-32.md`. Day by day: `timeline/erin.md`.

## The day
- The Meeting of Tribes, open on the Great Plains since 6-32, broke into civil war at dusk on 8-22 after the land named Mrsha a Doombearer and Plain's Eye's theft of white Gnolls' luck came out. On 8-23 Plain's Eye and some fifty allied tribes fought Gaarh Marsh, Weatherfur, Silverfang, Woven Bladegrass, Wild Wastes and theirs; then Manus, Zeres and Fissival fell on the tribes, and Khelt's fleet came up the river (8.79, 8.83, 8.84).
- General Sserys, a ghost woken in Erin's empty body by Rags's failed ritual at Liscor on 8-21, led Liscor's army and the Free Hive's [Crusaders] against Manus; Klbkch, Wrymvr and Xrn came through a portal (8.81, 8.84).
- Khelt's ritual let the dead walk in bodies. Teriarch, revived that afternoon by Ryoka with Rhisveri's Scroll of Resurrection, finished it as a white Gnoll; Erin was drawn back into her body and the land of the dead closed. Queen Khelta and every ghost ruler of Khelt but Fetohep are gone; Kasigna, goddess of death, has remade the afterlife so that every soul that dies is hers; Emerrhain is shut in a Gnome box; Tamaroth and Norechl went into the void (8.82 Pt. 3, 8.85, Epilogue).
- Gnoll ghosts cracked Izril across the Great Plains, past Oteslia, to the sea, and raised a new land south of it joined to the Plains; Fissival's buried leyline network exploded (8.85, Epilogue).
- That evening Teriarch teleported Erin to Liscor. She wakes in her bed at the inn, legs ruined, [Magical Innkeeper] Level 46 and [Witch of Second Chances] Level 12, the Innkeeper's Quest Skills unlocked; Liscor's Council declares a holiday (Epilogue).

## Southern Izril
- The tribes: Xherw of Plain's Eye is dead by Merish's hand; Torishi of Weatherfur died in the lost Kingdom of Gnolls below the Plains, Iraz of Steelfur and Gaarh Marsh's guardian Khoteizetrough also fell; Belavierr turned every Plain's Eye Gnoll white. Feshi leads Weatherfur. Many Chieftains are dead; Khelt's ships carry Gnoll emigrants to Chandrar (8.83, 8.85, Epilogue).
- The Drakes stand down: Ilvriss of Salazsar, Luciva of Manus, First Gardener Shaerrha of Oteslia and Admiral Asale of Zeres refuse to lead their armies on, and the Four Great Companies, the Blighted Kingdom, Terandria's monarchs and Chandrar's nations back Khelt with the threat of war. Pallass held back; Sserys told Ilvriss alone where the lost Walled Cities lie (8.84, 8.85, Epilogue).
- Oteslia was besieged by Zeres from 7-16, with Liscor's own army serving Zeres under contract, until Cirediel showed himself an Earth Dragon on 8-22 and broke the siege camp; Rafaema, a Lightning Dragon, is with Teriarch, who is speaking with Manus (8.79, Epilogue).
- Liscor's war with Hectval, Luldem and Drisshia: the Second Army of Antinium [Crusaders] and volunteers marched on 7-21 under Olesm, now [Eleleu Strategos] Level 35; Manus fought for the Alliance in secret as Wytel's Spearlance under Lulv until 8-18; the Alliance holds its cities and seeks a cease-fire through Lism; no peace is signed (Interlude – Hectval Pt. 1–3; 8.84).
- At the inn: the Horns of Hammerad, all four, brought back by Fetohep; Lyonette, Mrsha, Relc, Klbkch (resigned from the Watch), Bird, Numbtongue, Rags (who can now speak, Great Chieftain of the Goblins), Calruz with the seventeen surviving Beriad, Shriekblade, Wil and his classmates. Krshia and Beilmark are back on the Council; Zevara is Watch Captain (Epilogue).
- Ryoka Griffin is missing (Epilogue).

## Northern Izril
- Tyrion Veltras is at war in Terandria with the Five Families' ships and riders; Hethon waits in Oswen with Buscrei's kin (8.40 CTV, 8.69 T). Magnolia Reinhart has spent the summer in a rented mansion in Oteslia; her pink carriage rammed Belavierr on the Plains (8.85).
- The Village of the Dead, raided by four hundred adventurers and Tyrion's army on 7-14, is held by Tolveilouka, who sends undead across Izril; a Veltras cordon surrounds it (8.18 H, 8.40 CTV).
- Riverfarm: Laken Godart, [Emperor] Level 25, saw the first Seamwalkers climb over the world's edge on 8-16 (Interlude – The Pets of Innworld, 8.81).
- Az'kerash sits in his damaged castle and holds Maviola, Belavierr's daughter; Belavierr, bound by an old coven oath, walked into the sea (8.85, Epilogue).

## Chandrar
- Reim: Nerrhavia's Grand Army besieged the capital from 8-13 and surrendered on 8-21, broken by Germina's hidden forces and Orthenon's riders; Maresar died on her tower. Flos, burned by the Djinni Drenir on 7-18, drank a Regeneration Potion on the Plains and is whole; he, Orthenon, Amerys, Gazi, Trey and the Quarass are with Khelt; Teres, Venith and Mars hold Reim (8.63 K, 8.64 K, 8.65, 8.85).
- Khelt: Fetohep's body at Medain on 7-18 was an image; he woke three Revenants, holds a quarter of Jecrass as protector of Queen Jecaina, and fights Medain, Claiven Earth and the Terandrian crusade. Medain freed King Raelt on 8-22. Khelt's legions face south toward A'ctelios Salash, a Seamwalker corpse woken on 8-22; Fetohep sails home without waiting for Erin (8.08 J, 8.32, 8.78 F, 8.81, Epilogue).
- Nerrhavia's Fallen lost a second Grand Army under Thelican at Pomle on 8-22 to Tiqr's Nsiia, Pomle's Orjin, Merr's freed slaves, Illivere and Savere, which turned on it; Yvlon fought for Tiqr (8.78 F).
- Roshal: the Deathless Czautha and Silvenia burned slaver estates and raided Lailight Scintillation on 7-23, freeing Djinni; Pisces was freed from Roshal's chains the night before (8.32, 8.38 H).

## Terandria
- Ailendamus against the Dawn Concordat: Great General Dionamella died on 8-22 at Krawlnmak's Pass, killed by Tyrion's lance after taking his levels and years; Pheislant and Noelictus declared war, Desonis closed its borders, Taimaguros stands with Ailendamus. On 8-23 a thousand ghost Kings and Queens of Terandria broke the Hydra charge on the grasslands; Eldavin, Teriarch's simulacrum and Archmage of Memory since 8-19, died there, Visophecin lost an arm, and Ryoka killed the dryad Fithea. The war stalls with the Concordat holding two border forts, Ailendamus in mourning (8.74 DR, 8.75, 8.82 Pt. 1–3, 8.83).
- Rabbiteater is [Knight of the Dawn]; Seraphel du Marquin is [Deathtouch Princess]; Sammial Veltras, freed, is on his way home (8.75, 8.82 Pt. 3).
- Wistram: Eldavin's Terras faction took Wistram into the war on 8-19; on 8-21 Earthers broke out, Amerys was freed, the Quarass killed Archmage Nailihuaile, and Rasea Zecrew's pirates sacked the halls. Feor, Viltach and Verdan remain; Galei's Ullsinoi hold the communications room (8.61, 8.64 K, 8.70 E, 8.78 F).

## Baleros and the seas
- Jungle Tails returned as a Great Company of Naga Scions and besieged Elvallian from 8-14; on 8-23 its walls began to fall until Belavierr's thread sent Niers home and he routed it. Foliana, wounded, lies sealed in a Dead Woman's Coffin; Perorn's brigade was swapped onto the Great Plains (8.77 B, 8.80).
- Talenqual: Paeth's tree teleported into the city on 8-23; Fezimet is dead and the Featherfolk Brigade broken; Quallet and Bastiom were killed; the United Nations company holds on, Luan a Courier since 7-32. The Devourer of Time aged Yoirthe and the Dyed Lands by centuries (8.51 D, 8.80).
- Drath lost Border Fleet Haes-sal at the world's edge; on 8-22 Fetohep warned the world of Seamwalkers (8.77 B, 8.78 F, 8.82 Pt. 3).

## Rhir
- The Blighted Kingdom's walls stand on alert after Fetohep's warning and report no fighting; Rhir is silent, and neither ghosts nor Seamwalkers could walk it in the land of the dead (8.78 F, 8.83, Epilogue).


===== FILE: generator/classes-and-skills.md =====
# Generator — classes and Skills
type: dossier | src: canon | last: s0000 | tags: generator, classes, skills, levels, auras, command, skill-change, class-change, rendering, izril, terandria, chandrar, baleros, rhir, wistram, examples
one-line: how class and Skill names are built, what a level means at the table, and how to invent a class or Skill that fits (how classes and Skills work: systems/classes.md, systems/skills.md; every one seen: the catalogues there; rendering: universe.md)

## Classes
- **Shape**: a class is a single noun for a trade or role, in brackets and capitals: [Baker], [Guardsman], [Hunter]. The Design gives the plain word first; nobody starts as anything grander.
- **Advanced classes** add one word in front, a specialisation or manner: [Ice Mage], [Shield Captain], [Night Baker], [Grave Ranger]. They arrive on a capstone (Levels 10, 20, 30…) when the person has lived the difference (systems/classes/levels.md).
- **Rare classes** fuse two trades or name a calling: [Spellblade], [Witch-Hunter], [Bridge Warden], [Dirge Singer]. One in a town at most.
- **Consolidation** joins two classes the person used together into one at the higher level (universe.md, Rendering).
- **Gendered forms**: [Guardsman] and [Guardswoman], [Lord] and [Lady], [King] and [Queen]; most classes are neutral.
- **Ruler and noble classes** ([Lord], [Lady], [Baron], [King]) come with land or people to answer for, and pay out through the realm (systems/classes/ruler-classes.md).
- **Invent one**: take what the person actually does each day, the one word an onlooker would use, and stop there. Add a modifier only if a capstone has passed and the life has turned a corner. Examples: [Ferryman] → [River Warden]; [Clerk] → [Ledgerkeeper]; [Scout] → [Mist Scout]; [Brewer] → [Cellarer]; [Rat Catcher] → [Sewer Warden].

## What a level looks like
| Level | At the table |
|---|---|
| 1–5 | a beginner or child; Skills are small comforts |
| 6–14 | an apprentice or a young worker; a Bronze adventurer |
| 15–22 | a competent adult; a Silver adventurer, a Watch veteran, a village's best |
| 23–30 | a master or a Gold adventurer; the best in a town |
| 31–40 | famous in a region; a Watch Captain, a guild master, a Named in the making |
| 41–50 | known across a continent; a city's treasure |
| 51–60 | a national asset; armies plan around them |
| 61+ | world-shaking; a handful alive |
A level 10 apart is a clear win in a straight fight; 20 apart is no contest unless the lower has a trick, a place or an army. Skills never reach more than twenty levels above their holder's highest class (systems/skills.md).

## Skill name forms
- **Grade prefixes**: [Lesser X] → [X] → [Greater X] → [Superior X]: [Lesser Strength], [Greater Endurance]. Basic craft Skills begin [Basic X] and upgrade to [Advanced X] or [Expert X]: [Basic Cooking], [Advanced Carpentry].
- **Manner prefixes**: [Quick X], [Precise X], [Power X], [Silent X], [Flawless X]: [Quick Draw], [Precise Cut], [Silent Step].
- **Senses**: [Sense X], [Detect X], [X Sense]: [Sense Weather], [Detect Poison], [Dangersense].
- **Strikes**: verb or weapon + noun: [Power Strike], [Shield Bash], [Lance Charge], [Arc Cleave].
- **Proficiency**: [X Proficiency], [X Mastery]: [Spear Proficiency] at low level, [Spear Mastery] high.
- **Auras**: [Aura of X]: [Aura of the Hearth], [Aura of Command], [Aura of Dread]. Held by leaders, nobles, [Knights], [Innkeepers] and some mages; pressure felt, not seen, until the holder makes it visible.
- **Army and group**: [Unit: X], [Squad: X], [Army: X] or an imperative: [Unit: Hold the Line], [Rapid March], [Volley of Arrows], [Rally the Wounded]. Scope rises with level: a squad at 20, a company at 30, an army at 40+.
- **Place Skills**: [Innkeeper] and [Lord] Skills act on the building or the land: [Wellkept Hall], [Hearth's Welcome], [Lord's Road].
- **Rare and unique**: a full phrase or image: [Light of the Last Hearth], [The Long Night Ends]. Capstone only, one in a lifetime.
- **Change**: a Skill changes when it has been pushed past itself or the class shifts: [Quick Draw → Lightning Draw], [Shield Bash → Fortress Bash]. Render the notice exactly as universe.md shows it.

## Inventing a Skill
1. Decide what the person did again and again under strain, or wanted most.
2. Choose the form above that fits and name it in two or three plain words. Concrete nouns beat abstractions: [Steady Ladle], not [Culinary Excellence].
3. Fit the power to the level: 1–10 a knack (a stew never burns), 11–20 a clear edge (a cart never loses a wheel), 21–30 a signature (a cut through a door), 31–40 a scene-changer (every hearth in the town lights), 41+ a feat others tell stories about.
4. Give it one limit: a cooldown, a cost (stamina, mana, a day's rest), a condition (only at night, only in the inn, only for the wounded) or a range.
5. Show it by its effect, never by a number (universe.md, Rendering).

## Original examples by tier
Every example is original; canon Skills are in systems/skills/catalogue.md and canon classes in systems/classes/catalogue.md.
| Tier | Skill | Class, level | What it does |
|---|---|---|---|
| 1–10 | [Basic Mending] | [Tailor] 3 | a tear closes neatly in half the time |
| 1–10 | [Sense Spoilage] | [Cook] 9 | knows a joint has turned before the smell |
| 1–10 | [Quick Feet] | [Runner] 5 | a burst of speed for a street's length |
| 1–10 | [Lesser Strength] | [Farmhand] 7 | lifts a sack that should take two |
| 1–10 | [Calm Animal] | [Stablehand] 6 | a frightened horse stands for the bridle |
| 11–20 | [Lesser Night Vision] | [Watchman] 12 | sees shapes by starlight |
| 11–20 | [Steady Wheel] | [Driver] 17 | the wagon does not tip on a bad road |
| 11–20 | [Shortcut] | [City Runner] 15 | finds a way through that saves a quarter-mile |
| 11–20 | [Detect Guilt] | [Guardsman] 14 | a guilty face itches at the edge of sight |
| 11–20 | [Haggler's Patience] | [Merchant] 19 | the other side tires first |
| 21–30 | [Unit: Spear Wall] | [Sergeant] 22 | a squad's spears set as one, and hold |
| 21–30 | [Silent Kill] | [Assassin] 26 | one strike makes no sound, once an hour |
| 21–30 | [Tempered Steel] | [Blacksmith] 28 | a blade takes an edge that holds through a battle |
| 21–30 | [Whirlwind Cleave] | [Warrior] 27 | a full circle cut that clears a ring of foes |
| 31–40 | [Hall of Rest] | [Innkeeper] 31 | sleepers in the inn wake whole from small wounds |
| 31–40 | [Aura of the Unyielding] | [Knight] 34 | those near hold their ground against fear |
| 31–40 | [Greater Harvest] | [Farmer] 38 | a field yields a third again, once a season |
| 31–40 | [Hundred-Mile Stride] | [Courier] 36 | a day's run covers a hundred miles |
| 41–50 | [Army: Second Wind] | [General] 46 | an exhausted army fights another hour |
| 41–50 | [Walls of the City Stand] | [Watch Captain] 44 | for one night the gates and walls do not break to ordinary force |
| 41–50 | [Bloodline Awakening] | [Wing Commander] 42 | an Oldblood's breath or wings wake fully |
| 51+ | [Kingdom: March of a Thousand Miles] | [King] 55 | the realm's armies march without tiring for a season |
| 51+ | [The Last Wall Holds] | [Fearless Warrior] 58 | once, the line behind them does not fall while they live |

## Worked people by region
One line each: class and level, three or four Skills; take one whole or mix. Fit the level to the place (generator/npcs.md).
- **North Izril village [Farmer], 18**: [Crop Sense], [Lesser Strength], [Sense Weather], [Plough Line].
- **North Izril city [Guardswoman], 16**: [Detect Guilt], [Loud Voice], [Shield Bash]; second class [Sergeant] 4.
- **North Izril [Lady], 29**: [Aura of Nobility], [Lord's Retinue], [Read the Room], [Speech of Command].
- **Five Family house [Maid], 34**: [Silent Service], [Hidden Blade], [Perfect Poise], [Unseen in the Room].
- **Liscor Drake [Guardsman], 24**: [Polearm Proficiency], [Sense Danger], [Arrest], [Unit: Hold the Gate].
- **Pallass [Engineer], 31**: [Precise Measurement], [Load-Bearing Insight], [Quick Construction], [Floor Plan Recall].
- **Manus [Spearmaster], 38**: [Spear Mastery], [Hundred Thrusts], [Unit: Iron Line], [Battlefield Awareness].
- **Salazsar [Gemcutter], 27**: [Flawless Cut], [Sense Flaw], [Appraise Gem].
- **Oteslia [Gardener], 25**: [Accelerated Growth], [Plant Sense], [Graft], [Bloom Out of Season].
- **Zeres [Sailor] turned [Marine], 22**: [Sea Legs], [Boarding Hook], [Swim in Armour].
- **Fissival [Scroll-Scribe], 26**: [Inscribe Spell], [Steady Ink], [Detect Errors].
- **Gnoll [Hunter] of a plains tribe, 23**: [Scent Tracking], [Long Shot], [Silent Step], [Pack Call].
- **Gnoll [Shaman], 30**: [Spirit Sight], [Bless the Hunt], [Ward Camp], [Heal Wounds].
- **Terandrian [Knight], 30**: [Charge], [Aura of the Knight], [Unhorse], [Steadfast].
- **Calanfer [Courtier], 21**: [Court Etiquette], [Perfect Recall: Faces], [Hidden Barb].
- **Kaliv [Griffin Rider], 26**: [Bond of Wing], [Dive Strike], [Sky Sense].
- **Ailendamus [Sergeant], 25**: [Disciplined Ranks], [Quick March], [Unit: Shield Overlap].
- **Avel [Archer], 28**: [Longbow Mastery], [Arrow Through the Gap], [Wind Reading].
- **Chandrar [Sand Mage], 20**: [Sand Arrow] (spell), [Lesser Mana Reserves], [Desert Endurance].
- **Chandrar [Champion], 35**: [Duel: Single Combat], [Unbreakable Stance], [Crowd's Fire].
- **Chandrar [Vizier], 33**: [Counsel], [Hidden Agenda], [Ledger of the Realm].
- **Jecrass [Rider], 24**: [Mounted Archery], [Sure-Footed Steed], [Gallop Without Tiring].
- **Khelt [Embalmer] or [Necromancer] of the crown, 30**: [Preserve Flesh], [Animate Servant], [Bind to Land].
- **Pomle [Martial Artist], 32**: [Iron Body], [Thousand Palms], [Read the Opponent].
- **Roshal [Slave Master], 38**: [Bind Will], [Value Assessment], [Slave's Obedience].
- **Balerosian [Mercenary], 19**: [Jungle Footing], [Ready Arms], [Contract Sense].
- **Forgotten Wing [Tactician], 27**: [Battlefield Map], [Read the Enemy], [Unit: Feigned Retreat].
- **Dullahan [Armoursmith], 33**: [Masterwork Plate], [Armour Fitting], [Steel Sense].
- **Lizardfolk [Diver], 15**: [Breath Hold], [Murky Sight], [Net Throw].
- **Selphid [Body-Keeper], 22**: [Preserve Body], [Body Sense], [Quick Transfer].
- **Fraerling [Tallguard], 30**: [Poison Bolt], [Unseen by Tallfolk], [Strike Above Size].
- **Minotaur [Warrior], 33**: [Axe Mastery], [Minotaur's Stubbornness], [Bull Rush].
- **Rhir [Demon Hunter], 34**: [Track Demon], [Bane Strike], [Resist Corruption].
- **Rhir [Fearless Mage], 42**: [Fearless], [Overcast], [Last Spell].
- **Wistram [Mage] student, 13**: [Lesser Mana Reserves], [Quick Casting]; spells [Light], [Flash], [Stone Dart].
- **Wistram faction [Magus], 36**: [Dual Casting], [Mana Sense], [Counterspell Reflex]; spells to Tier 4.
- **Goblin [Shaman], 18**: [Hex], [Heal Wounds], [Tribe's Ward].
- **Goblin [Chieftain] (Hob), 25**: [Tribe: Night Raid], [Aura of Fear], [Great Strength].
- **Free Hive Antinium [Crusader], 12**: [Lesser Strength], [Shield Bash], [Faith: Hold the Line].
- **Antinium Individual [Carpenter], 14**: [Steady Hands], [Measure Twice], [Basic Carpentry].

## Classes by region and people
- **Drakes**: [Soldier], [Spearmaster], [Strategist], [Wing Commander], [Watch Captain], [Wall Lord]; every citizen holds a low [Soldier] class.
- **Gnolls**: [Hunter], [Shaman], [Warrior], [Chieftain], [Merchant], [Weaver]; tribe-craft classes ([Smelter] of Demas Metal).
- **Human Izril**: [Farmer], [Guardsman], [Lord]/[Lady], [Maid], [Innkeeper], [Runner]; adventurer classes in every town.
- **Terandria**: [Knight], [Man-at-Arms], [Courtier], [Prince]/[Princess], [Herald], [Griffin Rider], [Archer].
- **Chandrar**: [Sand Mage], [Champion], [Vizier], [Rider], [Slaver], [Martial Artist], [Golem Crafter] (Illivere), [Embalmer] (Khelt).
- **Baleros**: [Mercenary], [Tactician], [Strategist], [Diver], [Ranger], [Spellsword], [Beast Tamer].
- **Rhir**: [Soldier], [Fearless Warrior], [Fearless Mage], [Demon Hunter], [Wall Engineer].
- **Antinium**: Workers unclassed until Individual; Individuals take a trade; Free Hive Soldiers take [Crusader] and faith classes (5620–21).
- **Goblins**: [Warrior], [Scout], [Shaman], [Chieftain]; Lords and Kings are a rank of class (systems/peoples/goblins.md).

## Spells
Spells are not Skills: they are learned, cast with mana, and ranked by tier (systems/magic/tiers.md). A [Mage] of 15 casts Tier 1–2 easily and Tier 3 with effort; Tier 4 marks a serious mage, Tier 6 an archmage's art. Invent a spell as [Noun] or [Adjective Noun]: [Frostbind], [Ember Darts], [Silent Room]; it does one thing.


===== FILE: generator/monsters-and-hooks.md =====
# Generator — monsters and hooks
type: dossier | src: canon | last: s0000 | tags: generator, monsters, bounties, threat-ranks, adventurers, dungeons, ruins, hooks, rumours, eras, izril, baleros, chandrar, terandria, rhir, wistram, sea
one-line: monster tables by region with rank and bounty, inventing and grading a monster, ready dungeons and ruins, and hooks and rumours by region and by era 5547–summer 5621 (how monsters are graded in canon: systems/monsters/grading-and-bounties.md; bestiaries: systems/monsters.md; what happens when: timeline.md)

## Inventing a monster
Build it from three parts:
1. **A real beast or pest, made worse**: a wolf in packs of thirty, a deer with poison horns, a fish that walks at night, an insect the size of a cart. The world's monsters are mostly animals gone large, many or magical, plus the undead, slimes and things from dungeons.
2. **One trait that makes it dangerous**: armour that turns blades, a breath, a paralysing bite, camouflage, numbers, flight, a nest that spreads.
3. **One part worth money**: horns, shells, glands, cores, pelts, eyes. Every monster the Guild lists pays out for a trophy.
Name it plainly, as people who fear it would: the creature's look + its habit or home, two words, often joined: Shalecrab, Mirefang, Glasswing Moth, Dune Leech, Ashhound, Barrow Hound. Adventurers shorten it; the Guild's bestiary uses the full name. Canon monsters first: the tables below mark them with their file.

## Danger by rank
The Guild grades a threat by the rank that can face it (systems/monsters/grading-and-bounties.md).
| Rank | What it means |
|---|---|
| Bronze | kills a lone traveller; a team handles it |
| Silver | kills a careless Bronze team; troubles a village |
| Gold | kills a Silver team; threatens a town |
| Named | kills a Gold team; threatens a city |
| Beyond | an army's or a nation's problem |
A swarm or nest counts one rank higher than its single members. Night, water, a narrow cave or a lost healer each count as a rank.

## Bounties
| Rank | One monster | Nest or pack cleared |
|---|---|---|
| Bronze | 4c–5s | 1–5g |
| Silver | 5s–5g | 10–50g |
| Gold | 10–100g | 100–1,000g |
| Named | 200–2,000g | thousands, from a city or lord |
| Beyond | a crown's reward, land or title | — |
Canon anchors: Goblin ear 1–2c, Shield Spider 11s, wolf 4s a head, Ogre 12g, Hob Chieftain 12g 14s, adult Wyvern 100–300g from a town, adult Creler 2,000g (systems/economy/prices-of-gear-and-magic.md). A nest's report pays a tenth of its clearing. Trophies sell besides: a Silver monster's parts fetch as much again from an [Alchemist] or a [Smith]. Chandrar and Baleros pay less through Guilds and more through rulers and companies; Rhir pays the wall, not the hunter.

## Monsters by region
Each row: monster | rank | bounty | trophy or note. Canon ones carry their file; the rest are original and fit the region.

### Izril: Liscor, the Floodplains, the Drake south
| Monster | Rank | Bounty | Trophy, note |
|---|---|---|---|
| Rock Crab (systems/monsters/monsters-of-izril.md) | Bronze; big ones Silver | 5s–2g | shell for armour, meat |
| Shield Spider nest (systems/monsters/monsters-of-izril.md) | Silver as a nest | 11s each | bodies 4s; armour |
| Acid Flies (systems/monsters/monsters-of-izril.md) | pest | none | Antinium eat them, a gold a jar |
| Corusdeer (systems/monsters/beasts-of-liscor-hills.md) | Silver lone, Gold herd | 2–5g | horns 12s, double in shortage |
| Razorbeak (systems/monsters/beasts-of-liscor-hills.md) | Silver | 2–4g | beak, feathers |
| Ashfire Bee hive (systems/monsters/bees-of-the-floodplains.md) | Gold | 50–200g | honey 5g a jar |
| Raskghar (canon, dungeon) | Silver each, Gold as a band | 5–20g | ears; prisoners' ransom |
| Liscor dungeon things (systems/monsters/liscor-dungeon-monsters.md) | Silver to Named | by the Guild board | artifacts |
| Bloodfields Watchertree, Gore Shambler (systems/monsters/monsters-of-the-blood-fields.md) | Gold to Named | 100g+ | seeds, sap |
| Creler nest (systems/monsters/crelers.md) | Bronze hatchlings, Gold adults, Beyond Elders | 2,000g an adult | city-wide alarm |
| Wyvern flight (systems/monsters/wyverns.md) | Gold each, Named as a flight | 100–300g | hide 25–40g |
| Mudclaw Lurker (crocodile-lizard of the floodwaters) | Silver | 3g | hide |
| Sporewalker (a dead thing walking on fungus) | Silver | 2g | spores to [Alchemists] |

### Izril: the Human north and the High Passes
| Monster | Rank | Bounty | Trophy, note |
|---|---|---|---|
| Goblins (systems/peoples/goblins.md) | Bronze each, Gold a tribe, Beyond a Lord | 1–2c an ear; 12g a Chieftain | killed on sight until 5621 |
| Carn Wolves (systems/monsters/monsters-of-the-high-passes-and-north.md) | Silver as a pack | 4s a head | pelts |
| Eater Goats (same) | Gold as a herd | 50g+ | horns; nothing else survives them |
| Ogres (same) | Silver; Gold leader | 12g, 30 a leader | hides |
| Gargoyles (same) | Silver to Gold | 10–40g | stone cores |
| Face-Eater Moths (same) | Silver as a swarm | 5g | wings to dyers |
| Griffins (Nameless Heights, 5619) | Gold each | 80–200g | feathers, eggs 2,000g+ |
| Trolls (Ryhm, 5619) | Gold | 50–150g | regenerating flesh to [Alchemists] |
| Zombie and Skeleton risings (systems/monsters/undead-kinds.md) | Bronze each, Silver as a rising | 2s a head | none; burn them |
| Draugr, Crypt Lord (systems/monsters/crypt-lords-liches-and-draugr.md) | Gold; Named | 100g; 1,000g+ | armour, grave goods |
| Barrow Hound (black hounds of old battlefields) | Silver | 3g | teeth for charms |
| Hollow Stag (a deer that will not die) | Gold | 60g | antlers, a curse |

### Terandria
| Monster | Rank | Bounty | Trophy, note |
|---|---|---|---|
| Griffins (Kaliv's are ridden, wild ones raid) | Gold | 80–200g | eggs, feathers; Kaliv hangs egg thieves |
| Mountain Wyverns (systems/monsters/wyverns.md) | Gold | 100–300g | hide |
| Wolves and Dire Wolves | Bronze to Silver | 4s–2g a head | pelts |
| Bears, cave and war-bears | Silver | 3–8g | pelts, fat |
| Fae-touched wood things (systems/peoples/fae.md) | Silver to Gold | no Guild bounty; a lord pays | never cut the wrong tree |
| Undead of old battlefields (Noelictus's tombs) | Silver to Named | lord's bounty | grave goods |
| [Witch]-made creatures (Belavierr, 5615–21) | Gold to Named | the Order of Seasons pays | thread, cursed cloth |
| Marsh Drake-eels (Desonis) | Silver | 4g | oil |
| Glasswing Moth swarm (Ailendamus's hills) | Silver | 5g | wings to glassmakers |

### Chandrar
| Monster | Rank | Bounty | Trophy, note |
|---|---|---|---|
| Manticore pride (systems/monsters/monsters-beyond-izril.md) | Gold each; Named as a pride of a hundred | 150g+ | stingers, poison |
| Grand Elephant gone wild | Gold | ruler's price | ivory |
| Djinni (systems/peoples/djinni.md) | Named to Beyond | none; bound or fled | a bound Djinni is a nation's weapon |
| Dune Leech | Silver; Gold matriarch | 4g; 80g | blood-sacs to [Alchemists] |
| Sand Scorpion, cart-sized | Silver | 5g | venom 2g a vial |
| Glass Serpent (burrows, strikes from the dunes) | Gold | 60g | glassy scales |
| Undead of the old kingdoms (not Khelt's) | Silver to Named | rulers pay | tomb gold |
| Sand Wraith (a storm with a mind) | Gold | 100g | nothing to take |
| Ashhound pack (desert dogs of embers) | Silver; Gold as a nest | 3g; 120g | ember-glands |

### Baleros
| Monster | Rank | Bounty | Trophy, note |
|---|---|---|---|
| Stelbore (systems/monsters/monsters-beyond-izril.md) | Silver | gold by the head | steel by weight |
| Spear Spiders (same) | Silver to Gold | 10–40g | legs |
| Giant serpents near Talenqual (same) | Gold | 50g+ | eyes 1g each, eggs to [Beast Tamers] |
| Armorgator (same) | Gold | 80g | hide, boats sunk |
| Scattershot Porcupine (same) | Silver | 4g | fire quills |
| Cyclops (same) | Named | 1,000g+ | eye; hunts mages first |
| Mossbears, Face-Eater Moths, carapaced mosquitoes (same) | Bronze to Silver | 1–6g | moss, wings |
| Gazers in the deep jungle (same) | Gold to Named | company price | eyes |
| Balerosian Wyverns, camouflaged (systems/monsters/wyverns.md) | Gold | 150g | hide |
| Dyed Lands mutants (places/dyed-lands-of-seequal.md) | Gold to Beyond | none; contained | do not enter |
| Fever Leech (a river leech that carries jungle fever) | Bronze | 2c | none |

### Rhir
| Monster | Rank | Bounty | Trophy, note |
|---|---|---|---|
| Demon raiders (systems/history/ages-and-wars.md) | Silver to Named | wall pay and [Demon Hunter] bounties | horns |
| Trolls (systems/peoples/other-peoples.md) | Gold | wall pay | regenerating flesh |
| Cilewalkers (systems/monsters/monsters-beyond-izril.md) | Gold | wall pay | thorned hide |
| Zavaral-swarm (same, 5621) | Beyond | none; a wall's war | — |
| Vorepillar plague (same) | pest; Beyond as a plague | burnt by the field | none |
| Skeljaw (same) | Bronze | none; kept as pets | — |
| Crelers (systems/monsters/crelers.md) | Gold to Beyond | the Kingdom's highest | burn the nest |
| Bone Behemoth (a war-construct, 5578 on) | Beyond | — | Rhir's own |

### The sea (systems/monsters/sea-monsters.md)
| Monster | Rank | Bounty | Trophy, note |
|---|---|---|---|
| Sea Serpent | Beyond | navies pay | scales, a ship-length long |
| Kraken | Beyond | none | ate the Antinium fleet (5598-13) |
| Tearwhale | Named | — | oil |
| Reefeyes, Quillfish, Nelgaunts | Bronze to Gold | 4c a quillfish; 30g a Nelgaunt | quills, eyes |
| Angler Ghouls, Phantomlight Sharks, Blackwater Jellyfish (deep sea) | Gold to Named | none | warded bubbles only |

## Dungeons and ruins
A dungeon is a ruin, crypt or cave with traps, guardians and old magic, rated by the least rank that may enter (systems/monsters/dungeons.md). Give it: who built it, what killed them, one trap, one guardian, one treasure, one reason nobody has emptied it. Canon ones first: Liscor's dungeon (places/liscors-dungeon.md), the Ruins of Albez (places/ruins-of-albez.md), the Ruins of Liscor (places/ruins-of-liscor.md), the Village of the Dead (places/zombie-village-near-invrisil.md), the Tomb of Afiele (places/tomb-of-afiele.md), Wistram's lower floors (places/evermote-study.md).
| Ruin | Region | Rank | Built by, ended by | Trap | Guardian | Treasure | Why still full |
|---|---|---|---|---|---|---|---|
| Hollow Stair | north Izril hills | Silver | a mage's school; burned in a feud | floors that fold | stone servants | low-tier spellbooks | the stair goes down further each year |
| Greaves Barrow | north Izril | Bronze to Silver | a chieftain's tomb before Humans came | collapsing ceiling | Barrow Hounds | grave gold | everyone who goes in gets lost |
| The Drowned Vault | Floodplains | Gold | a Drake city sunk by the floods | flooding rooms | Mudclaw Lurkers | Drake heirloom blades | only open in summer |
| Dwarven deep-hold | High Passes | Gold to Named | Dwarves; abandoned for the deep things | rune-traps | constructs | Dwarven steel | the doors only open to Dwarves |
| Old Knight's Crypt | Terandria, any kingdom | Silver | a forgotten order | swinging blades | a ghost [Knight] who duels | a named sword | the ghost wins |
| Sandglass Palace | Chandrar desert | Gold | a dead dynasty, buried by a sandstorm | sand that pours in | undead court | crown jewels | it moves with the dunes |
| Kheltian outer tomb | Khelt's border | Named | Khelt; still Khelt's | curse of theft | Khelt's dead | gold | robbing Khelt brings Fetohep |
| Vine Temple | Baleros jungle | Silver to Gold | a lost Lizardfolk god-cult | poison darts | serpents | jade | the jungle grows back over it each month |
| Fraerling ruin | Baleros | Gold (for its size) | Fraerlings; fell to a Tallfolk raid | tiny poisoned bolts | Fraerling Golems | Fraerling metal | Tallfolk cannot fit |
| Pre-Wall fort | Rhir | Named | the Blighted Kingdom's first wall | Demon wards turned | Demons squatting | old artifacts | it is past the wall |
| Wistram's sealed corridor | Wistram | Silver to Named | an Archmage | shifting rooms | Golems | spells | the wards answer only to the dead |

## Hooks in a line
Take one of each column, or roll a d8 for each:
| d8 | Who asks | Wants | But |
|---|---|---|---|
| 1 | a village headman | a monster cleared | it is guarding something |
| 2 | a [Merchant] | a cargo moved | the cargo is alive |
| 3 | a Guild [Receptionist] | an overdue team found | they do not want to be found |
| 4 | a [Lady]'s steward | a letter carried quietly | another party wants it first |
| 5 | a Gnoll elder | a debt collected | the debtor has a Watch friend |
| 6 | a Drake [Captain] | Goblins scouted | the Goblins want to talk |
| 7 | an [Alchemist] | a reagent from a nest | the nest is bigger than told |
| 8 | a stranger in the inn | a guide over the Passes | they are being hunted |

## Hooks by region
| Region | Hooks |
|---|---|
| Izril north | a lord's heir runs off with an adventurer; a village pays Goblins for peace and hides it; a Runner's route has a toll no one set; a Five Family [Maid] wants a body found |
| Izril south | a Drake city wants a Human to carry a grievance to another; a Gnoll tribe's shipment of Sage's Grass is stolen; Antinium are seen where the treaty says they cannot be; a [Strategist] needs a battle reenacted |
| Terandria | a [Knight] needs a second for a duel at dawn; a princess's letter must cross a border Ailendamus watches; a witch's bargain comes due; a griffin egg is for sale |
| Chandrar | a caravan's water has been sold twice; a minor king wants a Champion; a slave on Roshal's caravan is someone's lost heir; a tomb's curse follows the buyer of a ring |
| Baleros | a company's contract has a clause that kills; a Selphid wants a body nobody will miss; a Fraerling village needs a Tallfolk ally; a student of the Titan's school wants a real war |
| Rhir | a volunteer's family wants word if he lives; a Demon wants to defect; a wall section is reported as held that is not; a [Demon Hunter] needs bait |
| Wistram | a faction wants a vote bought; a lost study's map; a student's debt to an Archmage; a Golem that remembers its maker |
| The sea | a pirate's map to a wreck; a Drowned crew's sealed barrel; a Minotaur warship that will not let a ship pass; a Sea Serpent's shed skin worth a fortune |

## Hooks by era
One table per era, d8, each fitting what the timeline says is happening then. Where the timeline names a person or event, the hook points to it; play keeps canon events on their dates.

### 5547–5571: Niers's rise, the old order
| d8 | Hook |
|---|---|
| 1 | Baleros: a starting team in a Guild hall is laughed at for its tiny [Strategist]; someone bets on them (5567–70) |
| 2 | Baleros: a Fraerling village needs Tallfolk to clear a hornets' nest and drive off a herd of boar (5562 pattern) |
| 3 | Manus: Rafaema leaves the keep for the first time, watched by an army; a [Spy] is hired to watch the watchers (5548) |
| 4 | Oteslia: a strange child who never grows plays with the sweet-shop apprentices; a [Lord] wants to know whose he is (5561) |
| 5 | Izril north: the Drakle Vampires buy a ruined castle near Reizmelt; villagers swear the crypt is empty and was always empty (5561) |
| 6 | Izril north: Invrisil is still a Lord Reinhart's land; a Stitch-folk tavern needs a debt collected from a lord's son |
| 7 | Terandria: Gaiil-Drome's half-Elf villages want a lost child found who came back from a Bronze outing with a baby (5553 on) |
| 8 | Izril: an Eir Gel shortage drives alchemists mad; a convoy of it is worth its weight in silver (5571) |

### 5572–5587: the young King of Destruction
| d8 | Hook |
|---|---|
| 1 | Wistram: two students quarrel over a theft; one vows to pass Zelkyr's last test; a third is paid to make the thief disappear (5575) |
| 2 | Izril: Lizardfolk are driven out of Izril to the sea; a family needs passage before the next purge (5578) |
| 3 | Manus: Rafaema's tantrum on her eightieth birthday wrecks a district; someone must find out who deceived her (5578) |
| 4 | Wistram: the Gnolls' first [Shaman] apprentice in three centuries arrives through Pallass; someone wants her to fail (5581) |
| 5 | Terandria: a [Soothsayer] reads a [Lady]'s cup and she reads his; both want the other's reading kept secret (5581) |
| 6 | Chandrar: Pomle wins its freedom from Nerrhavia's Fallen; Nerrhavia's [Champions] are hired to try again (5585) |
| 7 | Germina: a Quarass dies by poison; a servant who saw the cup flees to a caravan (5584) |
| 8 | Chandrar: a prophet tells a desert king to kill a boy in Reim; the king wants the prophet's words confirmed by another seer (5587) |

### 5588–5595: the conquest of Chandrar
| d8 | Hook |
|---|---|
| 1 | Reim: a fourteen-year-old king rides out against Hellios's army; a merchant needs his goods out of the border town before the battle (5588-1) |
| 2 | Chandrar: a ruler hires [Champions] to duel the young Flos; one wants a second who will not run (5588–89, before Mars joins) |
| 3 | Jecrass: King Meriden pledges without a fight; the horse-lords who disagree plan to ride out on their own (5589-2) |
| 4 | Chandrar: the Order of the Black Judgment has fallen to banditry; a burned village wants revenge (5589-3) |
| 5 | Tiqr: Flos offers alliance instead of war; a rival court wants the talks to fail (5590-4) |
| 6 | Khelt: Flos learns its dead cannot be beaten on their own land; a Reim officer needs a guide who knows the borders (5592) |
| 7 | Chandrar: [Griffin Riders] from Terandria strike; a downed rider is hidden by a village that hates Reim (5594-6) |
| 8 | Chandrar: Chandrar's last Goblin Lord is loose before Flos kills him; a town wants it scouted (5595-2) |

### 5596–5599: the Seven abroad, the Antinium come
| d8 | Hook |
|---|---|
| 1 | Reim: Orthenon hires crews by the thousand for the fleet; a sailor wants to desert before it sails (5596-1) |
| 2 | Baleros: Queravia takes Zaland in a day; the Lizardfolk of the city need a message carried to a company (5596-4) |
| 3 | Zeres: Amerys's lightning batters the walls; a supply ship must run past her lines (5596-10) |
| 4 | Chandrar coast: the Terandrian landing is broken; survivors need a ship home before Gazi finds them (5596-9) |
| 5 | Terandria: Flos burns the harbours that launched the strike; a harbour-master wants the [Traitor] who warned no one found (5596-16) |
| 6 | Baleros: Niers calls every company to his banner; a small company must decide whether to answer (5597-9) |
| 7 | Rhir: the Antinium rise and take the Walls, then vanish; a soldier saw where they went (5598-8) |
| 8 | south-west Izril: patrols vanish near Nasserous; a Gold-rank [Ranger] brings back four-armed black corpses and no one believes him (5598-16 to 5599-3) |

### 5600–5601: the First Antinium War
| d8 | Hook |
|---|---|
| 1 | south Izril: Ys, Beresslars and Washaven fall in two hours; refugees carry a child whose parents were city officials (5600-3) |
| 2 | Great Plains: a hundred tribes field elites against the Antinium; a tribe wants its fallen brought home (5600-5) |
| 3 | Geir: the gates fall in the first hour; a Level 15 [Lieutenant] is leading survivors out and needs a guide (5600-6) |
| 4 | Pallass: locked in siege; a [Mage] has a plan nobody will approve (5600-8) |
| 5 | Izril north: Magnolia, sixteen, lobbies the lords; a lord's heir wants to go south against his father's will (5600-9) |
| 6 | the north pass: an army of 160,000 moves south under concealment; a village on the road must keep quiet (5600-10) |
| 7 | the Floodplains: [Geomancers] raise floodwalls; a farmer's valley is to be drowned for the war (5600-12) |
| 8 | Izril: the accord is signed; a Drake veteran wants to break it by killing an Antinium scout (5601-3) |

### 5602–5611: the years between the wars
| d8 | Hook |
|---|---|
| 1 | Drake cities: an outcast Silver team from Baleros, a Selphid leading it, needs work no Drake team will take (5602) |
| 2 | Salazsar: a Wall Lord marries a Gnoll against his family; someone wants the wedding stopped (5604) |
| 3 | Baleros: Velan the Kind's Goblin's Lament trades with Humans and Gnolls; a merchant doubts it is safe (5606–11) |
| 4 | Terandria: Ailendamus wars on Noelictus; Calanfer swears revenge and quietly hires spies (5608) |
| 5 | Pallass: a Drake jumps from the walls and lives, again; the Watch wants to know how (5610 on) |
| 6 | Chandrar: the Empire of Sands appears and swallows small nations; a court needs envoys sent before it is too late (5611) |
| 7 | Desonis: the Necromancer returns with an undead army and seizes a port; a family is trapped behind his lines (5611-10) |
| 8 | Izril: the Hives' border is forbidden; a Drake patrol vanished across the line and its families want answers |

### 5612: the Second Antinium War and the Goblin King
| d8 | Hook |
|---|---|
| 1 | Baleros: Zexil is razed in a day; a half-dead Courier carries one word, "Vengeance", and needs an escort (5612-4) |
| 2 | Jessal Highlands: a Drake army floods the Fourth Hive; a [Mage] in the kill zone deserts with a secret (5612-5-6) |
| 3 | Drake cities: the War of Sighs: Silent Antinium kill officers in their beds; a city hires a Human to guard its [Strategist] (5612-5-9) |
| 4 | Cape Heathshell: the Goblin King lands; a coastal village must flee north before the host (5612-5-20) |
| 5 | north Izril: the Necromancer's plague moves with his dead; a city's [Healer] begs for a convoy of potions |
| 6 | First Landing: the siege; the walls are broken in many places; a breach needs holding for one night |
| 7 | Wistram's waters: an Archmage dies after nine hours' duel; his apprentice wants his spellbook from the sea (5612-5-13) |
| 8 | north-west Izril: two Families gather 100,000 knights; a lord who refused to join needs his reasons defended |

### 5613–5617: after the wars
| d8 | Hook |
|---|---|
| 1 | Izril: Zel Shivertail dictates his will; a forger offers a copy for sale (5613) |
| 2 | Liscor: Antinium Workers are beaten in the streets and never fight back; a guard wants proof of who killed one (5613–14) |
| 3 | north Izril: Goblins are killed on sight; a village finds a Goblin child and cannot decide |
| 4 | Pallass: a Drake writer begins the first history of the war and needs witnesses on the record (5613-1) |
| 5 | Wistram: a scholarship is revoked and necromancy barred; a banned student needs a way off the island (5615-2) |
| 6 | Terandria: the Order of Seasons and the Hunter's Guild hunt Belavierr; a village that sold her cloth wants to hide it (5615-5) |
| 7 | Nerrhavia's Fallen: a fighter in debt enters the Coliseum of Monarchs; his family wants him bought out (5615) |
| 8 | Rhir: a [Demon Hunter] leaves her family at Monarch's Pass and does not come back; they want her found (5613-6) |

### 5618–5620: the years before Erin
| d8 | Hook |
|---|---|
| 1 | Pheislant: Ailendamus wins the war; a Pheislant knight refuses the peace and turns outlaw (5618) |
| 2 | Izril: a Selphid's team is certified Gold; a rival team wants their first Gold contract to fail (5618-4) |
| 3 | north Izril: a sewer purge in a Human town drives out Goblins; one of them carries something the town wants back (5618-10) |
| 4 | Nameless Heights: a spell against a Griffin migration goes wrong and thousands die; the team that cast it is blacklisted and hiding (5619-10) |
| 5 | Ryhm: Trolls hold the town; the Silver Swords are coming, and the town wants it done before they arrive (5619) |
| 6 | Elvallian: the Titan takes new students; a candidate's family wants him to cheat the entrance (5618–20) |
| 7 | south Izril: the Trisstral Alliance's trade dispute with Salazsar becomes war, Zel Shivertail its General; a caravan is caught between (5620-8) |
| 8 | Chandrar: the King of Destruction wakes (5620); every vassal that drifted free must choose, and a minor king hires a messenger |

### 5620-11 to summer 5621: Erin's year
| d8 | Hook |
|---|---|
| 1 | Liscor: a Human girl keeps an inn on a hill outside the city; the Watch wants to know why Goblins, Antinium and Drakes all go there (5620-11 on) |
| 2 | north Izril: the Goblin Lord's host winters south of Liscor and then marches north; Invrisil holds behind its walls and a noble wants out (5621-1) |
| 3 | north Izril: Tyrion Veltras's army hunts Goblin tribes; a village is told to give up the Goblins it trades with (5621-2) |
| 4 | Liscor: after the siege, adventurers pour into the dungeon; the Guild wants Raskghar captives back (5621-3 on) |
| 5 | north Izril: Belavierr walks Riverfarm's country; witches are hired at 400g each and one wants to quit (5621-4) |
| 6 | Liscor: Creler nests in the Bloodfields; the magic door carries teams out to burn them (5621-5) |
| 7 | Terandria: Ailendamus searches and blockades the Dawn Concordat's ships; a Pheislant captain must run a cargo past the searches (5621-6) |
| 8 | Chandrar: Tiqr has fallen to the coalition; Vasraf's remnant raids from the hills and a merchant wants supplies carried to them (5621-4 on); or Rhir: Silvenia strikes the Fourth Wall and every volunteer is called (5621-6) |

## Rumours
A rumour in the common room has one true part, one wrong part and one name. Fit the name to the era's people.
- A Silver team came back from the old mine with a ring that hums, and two of them are not speaking.
- The Mage's Guild lost a [Message] last week, and a [Lord] paid to have it not found.
- Rock Crabs are walking inland, away from the river, as if from something.
- A [Courier] crossed the bridge at midnight without stopping, going south.
- The baker's girl reached Level 10 in [Baker] overnight and nobody knows what she did.
- (5588–98) The King of Destruction eats with his soldiers and has never lost a duel; Hellios's king paid a prophet to say so.
- (5596–97) A woman in Zaland wins every dice game, and the companies are afraid to march on her.
- (5599) Something with four arms ate a patrol near Nasserous; the Walled Cities say it was Goblins.
- (5600–01) The Antinium cannot swim; someone in Pallass is building a flood.
- (5612) The Goblin King killed his own allies at Zexil; the Titan swore an oath about it.
- (5613–17) The Antinium in Liscor pay six silver of every twenty to the city and never smile.
- (5620–21) A Human [Innkeeper] serves Goblins at her table and the Watch Captain eats there anyway.
- (5621) The magic door at the inn goes to Celum, Pallass and Invrisil, and the Merchant's Guild offered six thousand for it.


===== FILE: generator/names.md =====
# Generator — names
type: dossier | src: canon | last: s0000 | tags: generator, names, naming, drakes, gnolls, humans, terandria, chandrar, baleros, rhir, wistram, antinium, goblins, dullahans, selphids, centaurs, lizardfolk, nagas, minotaurs, garuda, dwarves, half-elves, fraerlings, ships, inns, shops, adventurer-teams, mercenary-companies, nicknames
one-line: how to name anyone or anything new by people and region, 5547–5621, with sound rules and ready original names (canon forms with their refs: universe.md, Naming; real people: people/_index.md)

## How to use
Pick the people and region, take a name from its line or build one by its sound rule. A byname or epithet comes from a deed, trade, look or home, and others give it. Most people go by the first name alone; the full form comes out in introductions, Guild ledgers, court and insults. Every name below is original: none is a canon person. Never borrow a Five Family name (Reinhart, El, Terland, Veltras, Wellfar) or a canon house for a stranger. Names do not change by era; titles and fashions do (see the era notes at the end).

## Humans, northern Izril
- **Sound**: plain old-country English and Germanic names; nobles and the rich carry a house surname from a place or thing (Byres, Walchaís); commoners one name plus trade, town or parent.
- **Women**: Maren, Corra, Ysolde, Hetty, Brannagh, Wilma, Elsabet, Prue, Agnes, Dorrie, Isolt, Margit, Tamsin, Ruth, Odile, Bethan, Lenna, Gwen, Saffa, Nell, Rosamund, Hilde, Ama, Cressy.
- **Men**: Edrin, Halvic, Bram, Dunnis, Tobin, Garrick, Aldo, Wendel, Joss, Harl, Merrit, Osric, Pell, Cobb, Rand, Lucan, Geff, Stannis, Ulric, Walt, Hob, Emmet, Brannoc, Firth.
- **House surnames (lesser nobles, gentry)**: Earnswell, Ravelle, Harrowell, Tollbridge, Millward, Hedgerow, Ashgrave, Coldmere, Vantrell, Oakhallow, Pennick, Dunmarrow, Greaves, Lathe, Wyndmoor, Halloway, Brisk, Carrow, Stillwater, Fenwright, Marchbank, Elsgrove, Thorne-Ashby, Quillon.
- **Commoner bynames**: Pell the cooper, Dunnis of Esthelm, Hetty Brewer's-girl, Joss Haymaker, Old Garrick, Wendel One-Eye, Maren Millsdaughter.
- **Stitch-folk of Izril** (Invrisil's cloth district, Revi's people): Izrilian names with a cloth caste in front when they want it known: Cotton Tamsin, Silk Ravelle, Hemp Joss.

## Humans, Terandria, by kingdom
Rule for all: nobles given + du + house, or given + house in the kingdoms that drop the du; knights Ser or Dame; commoners one name and a byname. Each kingdom has a sound:
- **Calanfer** (old, formal, French-gilded): Ilsabet, Coriane, Amarette, Sidonie, Ottoline, Perrine, Aubric, Gaspard, Lucien, Thibault, Remond, Valere, Josselin, Benoit, Clarisse, Mireille, Ansel, Honore, Severine, Laurent, Eudes, Fleurine. Houses: du Castelain, du Lessard, du Morvaine, du Venhallow, du Beaumorel, du Clairvont, du Sarrance.
- **Ailendamus** (English-hard, martial, new-made nobles): Dorwin, Ashelm, Gerrit, Halvard, Mercer, Ulric, Ivor, Tedric, Wystan, Leofric, Edda, Sabeth, Margery, Ottilie, Aveline, Hester, Gwendra, Rowena, Brisa, Kendrick, Alder, Cuthwin. Houses (no du): Hollowmere, Graythorne, Ashbourne, Cresting, Vellmont, Harcastle, Rothgard. Knights of its orders: Ser Gerrit of the Thorn, Dame Edda of the Ash.
- **Pheislant** (sea and south coast, softer): Lormel, Carys, Ivette, Sorrel, Maelis, Tristan, Bevin, Corlan, Annick, Perec, Ysault, Gaelle. Houses: du Merrovel, du Sallance, du Belanne.
- **Kaliv** (griffin riders, mountain, Gaelic edge): Ailsa, Morven, Iona, Catriona, Una, Kenna, Fergal, Lachlan, Torcuil, Euan, Dughall, Seonag. Houses: Glenbrae, Corriemor, Strathallen; riders called by griffin and name: Morven of Stormfeather.
- **Noelictus** (gloomy, dusk-loving, long and dark): Morvane, Severin, Nocturna, Ilsevar, Corvia, Duskel, Ambrose, Vesperine, Lethis, Malvolio, Sabine, Orsolya. Houses: du Ombrelle, du Gravesend, du Vigil.
- **Desonis** (marsh and storm, clipped): Brenna, Sisk, Tolla, Hask, Murrow, Dacey, Rook, Fenn, Gilla, Ost, Wren, Kell. Houses: Marrowfen, Stormsedge, Bitterwade.
- **Erribathe** (Kingdom of Myth, archaic, high): Aldebrand, Elowen, Galatine, Percevel, Isembard, Melisende, Tancred, Gwenhavar, Oriabel, Leodegar. Houses: of the Old Seat, Terinloth-Valle, Corbenic.
- **Avel** (Kingdom of Bows, Welsh-sounding forest folk): Rhian, Eluned, Gwyn, Cadfael, Bryn, Ifor, Morwen, Tegwen, Dai, Owain, Nia, Emrys. Bowmen by byname: Gwyn Longshaft.
- **Cenidau** (Kingdom of Tundras, Norse): Sigrun, Ylva, Hallveig, Torvald, Eirik, Brand, Ragna, Asbjorn, Solvi, Kettil. Families by hold: of Kaldmark.
- **Commoners anywhere in Terandria**: Tobis the miller, Wenna of Gallow's Bridge, Old Rook, Jory Threadneedle, Anse the carter, Bel Fishwife, Martin Twelvetrees, Gil the lamplighter.

## Humans, Chandrar
- **North-east kingdoms** (Jecrass, Medain, Belchan, Hellios, Deimos; given + family, half Terandrian in taste): Aldric Vesse, Corin Halse, Ismay Tarrant, Feodor Lune, Gerra Askel, Hollis Marrane, Odette Vire, Pallan Rusk, Severa Domm, Tamsen Holl, Ulmer Brask, Varis Sente.
- **Reim and the central sands** (resonant, deed-titles): Semra Dunewarden, Khaddar, Tazhir the Lance, Orsana of the Wells, Mehrun Stonebreaker, Iyesha, Zaraq, Hennat, Barhim, Sulaye, Kemmet, Rashida, Oztan, Faruza, Tarvek, Nahra, Ishmun, Qadira, Selkhet, Darun, Yazmin, Hakkar.
- **Khelt** (ancient, formal, stately; the dead keep their names): Seremphet, Ankhara, Pharsane, Teruvet, Imhepta, Neferan, Khosret, Merutan, Sabrekh, Itusen; the living say "citizen" before the name.
- **Nerrhavia's Fallen and the south** (courtly, layered; Stitch-folk caste unspoken but shown in cloth): Ysaree, Pellisand, Silkhane, Aunra, Tessaly, Morrovane, Quillane, Esvarre, Delisande, Corvanne, Hallisande, Orrivet.
- **Tiqr and the east** (old, proud, animal-bound): Nkembe, Talisa, Odaru, Mbali, Kesho, Sefu, Zawadi, Abena, Juma, Imani, Rashidi, Ayo; riders add their beast: Kesho of the Grey Tusk.
- **Desert tribes and caravans**: one name + tribe or well: Ammar of Seven Wells, Lahja Saltroad, Bedra Sandmouth, Yusef Long-Water, Tirza of the Red Dunes.
- **Pomle and Strongest-lineages**: one name, earned titles: Hekh the Unbent, Saro Stillhand, Imra Ninefists.

## Humans, Baleros and the seas
- **Sound**: short, practical, often a port or company byname; contracts write one name and the company.
- **Names**: Askel, Mirra, Dov, Teague, Lis, Corran, Hesper, Ruel, Kadi, Brennick, Sava, Ulla, Petra, Joaquin, Rho, Wynn, Ilse, Marro, Anja, Tavo, Quent, Sarai, Ebbe, Lutz.
- **Bynames**: of Talenqual, of Cinfal, Sixth Company, Three-Contract, Fevered (survived jungle fever), Boatless.

## Humans, Rhir (the Blighted Kingdom)
- **Sound**: hard, short, military; families by wall or fortress; volunteers keep their home names.
- **Names**: Haldis, Corvin, Varga, Teodor, Ilka, Brannt, Sorell, Mavet, Junna, Kade, Oskar, Gerta, Viktor, Lisbet, Radomir, Edda, Torsk, Anneka, Pavol, Sena, Ruslan, Vesna.
- **Families**: of the Third Wall, Paranfer-born, Wallsdaughter, Holdfast, Grimwatch; [Demon Hunters] add their kill: Varga Hornbreaker.

## Wistram
Students keep their land's names; mages add a faction or school when it matters (Corin Vesse of the Revivalists). Nicknames run cruel and stick: the Inkstain, Two-Spell, Lightsout, the Golemkiller.

## Drakes, by city
Rule: hard sibilant given names of one or two syllables, rich in s, ss, z, x, k, l; women often end -a, -ys, -ira, -isse, men -ek, -ss, -ox, -ven. Surname: a quality or colour fused to a body word (scale, tail, claw, fang, wing, crest, spine, tongue, eye). Oldbloods favour fire, sky and metal. Each city has a surname taste:
- **Given names, any city (women)**: Ossiva, Lissira, Hessil, Isselt, Zessa, Kalsys, Vexira, Tissel, Zesska, Saxa, Lyzzia, Qessil, Nissra, Ezzra, Sylvex, Ishkra, Velisse, Taziss, Merssa, Kelsys, Zirra, Ossa, Lesk, Ilvra.
- **Given names, any city (men)**: Tervek, Zaxen, Krazz, Vellix, Ossk, Halvek, Durrsk, Tezzen, Silvox, Kesh, Ruzek, Ozzrin, Malsk, Vessk, Thaxis, Grezzt, Lorrek, Issven, Zekk, Hessk, Pazzor, Dirvox, Selk, Kazzul.
- **Liscor** (frontier, plain, tough): Saltfang, Greyscale, Mudclaw, Floodtail, Stonetongue, Wetspine, Ashtail, Hardscale.
- **Pallass** (City of Invention, stairs and floors): Highcrest, Stairscale, Brightwing, Coppertail, Sparkclaw, Gearspine, Lightfang, Tallwing.
- **Manus** (City of War): Ironspine, Warscale, Sharpfang, Blackclaw, Steelcrest, Bladetail, Spearwing, Shieldscale.
- **Salazsar** (City of Gems, Wall Lords): Opalclaw, Garnetcrest, Jadescale, Onyxwing, Rubytail, Topazfang, Amberspine, Pearlscale.
- **Oteslia** (City of Growth): Vinetail, Bloomscale, Rootclaw, Leafcrest, Thornwing, Mossfang, Seedspine, Barkscale.
- **Zeres** (City of Waves): Tidescale, Brinetail, Wavecrest, Coralclaw, Saltwing, Deepfang, Foamspine, Kelpscale.
- **Fissival** (City of Magic): Runescale, Starcrest, Glyphtail, Moonscale, Inkclaw, Spellwing, Ashglyph, Brightspine.
- **Lesser city-states** (Hectval, Drisshia, Luldem, Cellidel; proud, touchy): Redspine, Duskscale, Longtongue, Stormcrest, Thinclaw, Goldfang, Cinderscale.
- **Oldblood houses**: Flamescale, Skyreach, Emberwing, Ironcrest, Firetongue, Windspine (never the canon Oldblood lines).

## Gnolls, by tribe
Rule: one or two syllables, vowels crushed, clusters of k, r, sh, g, t, h; name + tribe, compounded (Silverfang) or "of the" + a plural. City Gnolls keep their family's tribe. Elders shorten a name; children add a sound to it.
- **Given names**: Tkrn, Ghrkta, Vrshel, Murrka, Brekh, Ishkr, Hrrne, Dekhal, Krrsk, Ulsha, Gharn, Teshk, Rrhel, Mekh, Orrsha, Kethra, Vhrn, Shrakk, Ilkha, Burrsh, Nekhtra, Hrask, Yshel, Drrk.
- **Silverfang** (merchant tribe tied to Liscor): trader names, clipped for Drakes: Krekh, Thursha, Vekhra. **Plain's Eye** (greatest tribe, Shamans): long names with honorifics: Rrhel Ghost-Eye, Ishkhava. **Steelfur** (warriors, smiths): Gharn Steelfur, Burrsh, Hrask. **Gaarh Marsh** (marsh hunters, quiet): Murrka of Gaarh Marsh, Yshel. **Woven Bladegrass** (weavers, small): Ulsha Bladegrass. **Longstalker's Fang** (trackers who hate Humans): Teshk, Drrk. **Az'muzarre** (war-tribe; apostrophes common): Kar'eth, Ur'shka, Mek'thar. **Ekhtouch** (perfectionist artisans): Ilkha, Kethra. **Demas Metal** (smelters): Shrakk, Vhrn. **Weatherfur**, **Stone Spears**, **Wild Wastes** as canon.
- **Invented tribes**: Dust Antlers, Red Reeds, Bent Horns, Tallgrass, Ironmane, Cloudpelt, Ashmuzzle, Coldwater, Greyhide, Sevenfold Hunt, Broken Bow, Saltmarsh, Bright Ears, Thorntail Pack.

## Goblins
- **Shaman-given** (one blunt word): Grell, Snag, Murk, Tusk, Brak, Gutt, Scab, Knob, Rotch, Grit, Splint, Dunk, Wort, Clag, Skrit, Bodge, Nub, Gash, Hask, Flint, Fang, Mold, Krag, Pock.
- **Nicknames** (from habit or wound): Twoknives, Burnt-Ear, Sharpwit, Stew-Spoon, Halfnose, Quickfeet, Sleepsalot, Bentspear, Nopockets, Rockthrower, Fishbones, Loudmouth, Threefingers, Mudfoot, Eats-Bugs, Shinyhat, Longarm, Twicebitten, Notalker, Crookedback.
- **Tribes**: named for a feature or a war: the Flooded Waters (canon), Mountain City (canon), Redfang (canon); invented: Broken Tooth, Ashwater, Cracked Shield, Hollow Stone, Bitter Root, Old Bridge.

## Antinium
- **Workers**: none. **Individuals**: one plain word, often an object or a word they heard and loved: Lantern, Spade, Tally, Mortar, Pebble, Hinge, Thimble, Ladle, Gravel, Ember, Kettle, Copper, Bucket, Chalk, Satchel, Lintel, Sparrow, Biscuit, Furrow, Candle, Button, Tinder.
- **Painted Soldiers**: named for their paint: Blue Stripes, Two Handprints, Orange Dots, Green Crescent, Red Zigzag, White Spiral, Black Fingers, Yellow Stars.
- **Numbered** (a Hive or unit counts them): Spade 3, Watcher 112, Digger Nine.
- **Prognugators and old Hive names**: voiced consonant strings: Krxl, Tzkrl, Vrxn, Kzrth, Pxlt, Dzrk, Hrkkt, Zxvn.

## Dullahans
One formal name, two or three syllables, hard and weighty; strangers say the trade or rank; a first name is for intimates. Women: Valdera, Imeldra, Corsanne, Hesta, Ormelde, Tavira, Brumhild, Saldra, Uthenne, Gremsa, Vellara, Dorthe. Men: Orthen, Hessmun, Corvalt, Durrovan, Malkar, Brennos, Tulvar, Gordath, Ketterl, Varnost, Hulden, Askrat. Armour-houses: of the Iron Hall, Steelhand, Brassward.

## Selphids
One name through every body, plus a family; liquid vowels and q, l. Given: Vessaya, Thelqua, Oloqua, Ulvri, Quilla, Melaqua, Ishqa, Yarrel, Selquin, Imaqua, Lovri, Teqila, Palqua, Ruvel, Aqisse, Nolqua, Viraqel, Esqui, Halaqua, Orrin, Ilqar, Sennra. Families: Orrin, Mirrit, Sennel, Pashet, Quoval, Ilsaquin, Velquar.

## Centaurs
Given + surname or road epithet. Given: Tessan, Ammelin, Duvel, Kaelis, Varra, Hollen, Bellanor, Ithric, Merrow, Saddeth, Corwyn, Rhosyn, Fenric, Oryssa, Galen, Pesk, Larrane, Dorsa, Imric, Velka, Harrow, Sunniva. Surnames: Varrock, Hoarcrest, Morrowfen, Brightfetlock, Halloran, Sennet. Epithets: Longstride, the Dustrunner, Fleetmane, Ironshod, Sure-Hoof, the Ferry (carries anyone across).

## Lizardfolk and Nagas
- **Lizardfolk**: quick, vowel-light, x, q, c, doubled l; surnames optional and chosen. Ixti, Calloq, Nessa, Pirru, Tellix, Saquo, Quillex, Coaxa, Ullix, Tepec, Xocal, Ollin, Cuix, Pallaq, Tixtli, Quessa, Iztac, Mallix, Sicco, Teqqa, Yollo, Caxi. Surnames: Umbax, Qualan, Caxtil, Tezcol, Ollamaq.
- **Nagas, Lamias, Gorgons and the evolved kin**: longer, sibilant, formal, a family surname kept with pride: Sessquila Varnhail, Ixthassa Coilmere, Hessaliq Quorrin, Tesseth Marrowhail, Vasquith, Lassarre, Quoltha, Sythiel, Oxxanta, Isshavell.

## Minotaurs
Heavy two-syllable names with v, z, r, then "of" + home isle (Minos, Keymos, Maweil and the lesser isles). Borvanz, Haddrek, Ulvane, Razzet, Teskor, Varnak, Zurrah, Morvek, Dravuz, Kezzra, Orvanz, Ghorrek, Asterath, Vozzek, Rumarr, Talgor, Brezzan, Hollek, Zevrak, Imrazz, Korvane, Delvorr. Fallen from the isles they drop the "of" or keep it in shame.

## Garuda
Short, clipped, bird-sharp, often a double consonant; tribe names among the Chandrar Garuda; scale-surnames among Drakes. Ketarri, Ashwe, Sirrik, Pellat, Kirrhe, Tovvi, Rekka, Shree, Tikkat, Vessi, Akkro, Perrit, Ziska, Hettu, Kaakir, Sweel, Ittra, Corri, Fessk, Arrow, Kesti, Tuvva. Among Drakes: Rekka Lightscale, Tovvi Quillscale.

## Dwarves
Short and hard, one or two syllables, + "of" + hold; trade titles stick and outrank names. Brakk, Ulda, Kormund, Tessa, Grum, Hild, Borrin, Dagna, Thrond, Orma, Kaddoc, Brunna, Feln, Gudrik, Ysolt, Hamm, Rikka, Dolgar, Agnar, Snorra, Belk, Tova. Surnames: Anvilborn, Deepvein, Cinderhand, Coalbeard, Stoneward; "of Deríthal-Vel" for the homeland-born.

## Half-Elves
Nature compounds; a village's families share a season or element in their surnames (Springwalker). Given: Lirenne, Tavian, Isca, Merrow, Elowyn, Faelan, Sylvie, Caradin, Iselle, Thessaly, Aerin, Lisette, Morrigan, Halcyon, Briallen, Neve, Ilaro, Calla, Oisin, Ysra, Teodric, Willa. Surnames: Fallowmere, Brightbough, Everrain, Springfoot, Mistwalker, Summerglen, Frostvale, Duskbloom, Leafwhisper.

## Fraerlings
Grand, many-syllabled names, given + long surname; they name big because they are small. Corrin Vellastorm, Ilsy Marrowvane, Tamaric Oskendrell; given: Pellorian, Astrabelle, Quintavian, Ismeralde, Thoradeon, Valentrix, Odessaire, Ambrosian, Kestriel, Lysandrine, Orrovander, Bellamorte, Seraphiel, Cassavelle, Daedric, Ottomarr, Isolande, Fenwickery, Maribelle, Taliesin; surnames: Grandoverre, Halcyondrel, Stormvellian, Ashtoragan (never Astoragon).

## Other peoples
- **Vampires**: old-court given name + val + a double family (Serafierre val Lischelle-Drakle); they change names when they move. Ilvenne val Sarrow-Desc, Corvel val Hastain, Mirielle val Orsk-Brenne.
- **Witches**: "Witch <Name>", or a craft title for the great. Witch Mavanne, Witch Odelle, the Salt Witch, the Lantern Witch, the Hedge Witch of Gallow's Bridge.
- **Drowned People and sea-folk**: land birth name + earned sea byname. Hesk Barnaclehand, Oriel Deepcall, Marra Two-Tides, Quill Brine, Sava Kelpeye, Dov Ninefathom.
- **Half-Giants** (Golaen): long, slow, two words: Haldor Highstep, Brunnhal Oldstone.
- **String People**: single names from cloth and craft, the caste unspoken: Silkhane, Aunra, Pellisand.

## Houses and surnames, quick list
- **Izril gentry**: Ashgrave, Coldmere, Vantrell, Oakhallow, Pennick, Dunmarrow, Halloway, Marchbank, Elsgrove, Carrow, Wyndmoor, Fenwright.
- **Terandrian houses**: du Castelain, du Lessard, du Morvaine, du Venhallow, du Beaumorel, du Clairvont, Hollowmere, Graythorne, Glenbrae, Marrowfen.
- **Chandrar families**: Vesse, Halse, Tarrant, Lune, Marrane, Domm; desert lines by well: of Seven Wells, of the Red Dunes.
- **Merchant houses** (any land): Coppergate, Tollan & Daughters, the Varn Concern, House Saltmark, Brask Brothers.

## Inns and taverns
"The <adjective> <beast or object>", often a joke or a story. Never a canon inn's name.
- **Northern Izril**: the Drowsy Ox, the Cracked Kettle, the Last Mile, the Ninefold Lantern, the Bent Nail, the Wet Dog, the Miller's Rest, the Broken Wheel, the Two Hens, the Hanged Goblin (old, ugly), the Warm Hearth, the Silver Bell.
- **Drake cities**: Scales and Ale, the Tipsy Wyvern, the Burning Tail, Seventh Floor (Pallass), the Iron Barracks (Manus), the Gem and Goblet (Salazsar), the Salt Claw (Zeres), the Green Spine (Oteslia), the Leaking Cauldron (Fissival).
- **Gnoll**: the Roasting Spit, Good Smells, Krrsk's Meat House, the Open Tent.
- **Terandria**: the Knight's Repose, the Laughing Griffin, the Three Crowns, the Ploughman's Bench, the Gilded Swan, the Tower and Tankard.
- **Chandrar**: caravanserais by well and road: the House of Cool Water, the Seventh Gate, the Djinn's Cup, Shade and Salt, the Oasis Lantern.
- **Baleros**: the Wet Contract, the Leaning Palm, the Selphid's Rest (spare bodies kept cold), the Dry Bunk, the Armorgator's Jaw.
- **Rhir**: the Wall's Shadow, the Last Hot Meal, the Demon's Horn, the Third Watch.

## Shops
Owner + trade, or a pun: Pell's Pottery, Hessil's Needles, Two Coins Hardware, Fine Edges (smith), the Bubbling Jar (alchemy), Third-Hand Arms, Brakk's Anvil, Ulsha's Weaves, the Inkwell (scribe), Sweet Scales (Drake pastry), Ladder & Lamp, the Honest Scale (grocer), Good Bones (Gnoll butcher), Spells by the Page (Fissival), Second Life Armour (Baleros, used).

## Ships
- **Northern Izril and Terandria**: virtues, wives, lost loves: Patient Wren, Fair Mercy, Constant Hope, Margery's Return, the Good Intent, Lady Ysolde.
- **Drake**: victories and insults: Salazsar's Reply, Burnt Tail, Zeres Remembers, the Ninth Lance, Pallass Does Not Kneel.
- **Balerosian companies**: company + number or beast: Ironside Seventh, Wing Courier Twelve, the Armorgator, Vanguard Hull Four.
- **Chandrar**: sand-runners and river barges by wind and star: Hot Wind, Star of Hellios, the Long Thirst.
- **Pirates**: threats: Red Debt, No Quarter Asked, Tidewidow, the Hungry Sister, Bones Tomorrow.
- **Minotaur**: grim single words: Resolve, Penance, Keymos.

## Adventurer teams
"<object> of <home>", "the <adjective><noun>s", a beast with a verb, or a joke that stuck. Lances of Ocre, the Gravelwalkers, Wyvern's Due, Three Coins Short, the Silent Bells, Ashfire Hunt, the Mudlarks, Iron Pennies, Pallass Climbers, the Second Chance, Moth and Candle, the Gutter Kings, Bright Answer, the Fourth Watch, Hammers of Filk, the Drowned Rats, Seven Steps, the Last Laugh, Crowsfoot, the Long Shot.

## Mercenary companies
"The <colour or metal> <weapon or body>" or "<noun> Company"; Balerosian ones name their founder or a battle. The Rustwater Company, the Ninth Spear, Copper Shields, the Bloodroot Irregulars, Varrun's Hundred, the Grey Pikes, Second Bridge Company, the Bitter Tail (Drake), Halse's Lances (Chandrar), the Fever Walkers (Baleros), the Weeping Banner, Askel's Bastards.

## Nicknames and epithets
Given by others, from a deed, look or failing: Halfhand, the Wall, Ninefingers, Saltbeard, the Weeping Sergeant, Two-Potions, Lucky Hess, the Bridge, Bonebreaker, Quickstep, Coinbiter, the Goblin's Friend (an insult in the north), Slowfuse, Old Iron, Mudtail, Stormbringer, the Widowmaker, Pricklespine, Lantern-Jaw, Dawnwalker. Couriers and famous Runners get one each (the Pegasus Runner, Silver Arrow pattern).

## Era notes
- **5547–5587**: the old fashions: Terandrian du-names at their height; Chandrar under many small crowns, each with court titles; few Antinium names exist outside Rhir.
- **5588–5598** (the conquest): Reim's soldiers take Reim as a byname ("Tazhir of Reim"); "of the Seven" is the highest epithet in Chandrar.
- **5600–5612** (the Antinium Wars): Drake and Gnoll veterans carry battle-bynames (Mudclaw of the Floodwalls, Gharn Geir-Survivor); Antinium Individuals are not named in public yet.
- **5613–5621**: Free Hive Individuals and Painted Soldiers are new in Liscor; Earthers arrive with strange names (Earther names: systems/peoples/earthers.md); Goblin nicknames spread among Rags's and Garen's tribes.


===== FILE: generator/npcs.md =====
# Generator — stock NPCs
type: dossier | src: canon | last: s0000 | tags: generator, npcs, watch, guards, innkeepers, merchants, runners, couriers, adventurers, soldiers, armies, mages, wistram, knights, nobility, servants, farmers, sailors, mercenaries, bandits, gnolls, drakes, antinium, goblins, terandria, chandrar, baleros, rhir, eras
one-line: ready stock people for any scene across Izril, Terandria, Chandrar, Baleros, Rhir and Wistram, 5547–5621: class and level range, two Skills, look and want, with era notes (levels by what they mean: systems/classes/level-thresholds.md; Skills seen in canon: systems/skills/catalogue.md; real people: people/_index.md)

## How to use
Pick the line, set the level inside the range by place (a village at the bottom, a Walled City or a Great Company at the top), name them (generator/names.md), and keep one physical detail and one want. Level stays hidden unless the person says it; it shows in how they move and what their Skills do. Most adults have one main class near Level 15–25 and maybe a low second one. A canon person who fits the role and place beats a stock one. Era column or note: use the line as written unless the era says otherwise.

Each table row: who | class and levels | two Skills | look | want.

## Watch and guards
| Who | Class, levels | Skills | Look | Want |
|---|---|---|---|---|
| Human town guard, north Izril | [Guardsman]/[Guardswoman] 8–18 | [Enhanced Strength], [Detect Guilt] | padded jerkin, spear and cudgel, city tabard | no trouble on the shift; resents adventurers |
| Human city Watch sergeant | [Sergeant] or [Guardsman] 18–26 | [Loud Voice], [Arrest] | chain, a whistle, ink-stained ledger | a quiet district and a bribe nobody can prove |
| Drake city guard | [Guardsman] or [Spearmaster] 15–28, often a second [Soldier] | [Polearm Proficiency], [Sense Danger] | breastplate, tail twitching | the city's honour; scorns Human Watches |
| Drake Senior Guardsman | [Senior Guardsman] 24–32 | [Unit: Shield Wall], [Detect Lie] | scarred snout, a spear that has seen war | to be Watch Captain one day |
| Gnoll guard in a Drake city | [Guardsman] 12–22 | [Scent Tracking], [Grappling Hold] | fur clipped short under the helmet | to be trusted on a patrol alone |
| Walled City gate guard | [Guardsman] 20–30 | [Detect Magic], [Inspector's Eye] | enchanted half-plate, a truth stone at the belt | papers in order; hates Humans with forged ones |
| Terandrian [Man-at-Arms] | [Man-at-Arms] 10–22 | [Shield Bash], [Steady Stance] | lord's colours, kettle helm | the lord's favour and a pension |
| Chandrar city guard | [Spearman] or [Guard] 10–20 | [Heat Endurance], [Spear Thrust] | white wrap, lamellar, a curved sword | to avoid the ruler's eye |
| Balerosian company guard | [Soldier] 12–24 | [Jungle Footing], [Ready Arms] | rusted mail, insect-bitten, company badge | the contract's end, alive |
| Rhir wall sentry | [Soldier] 18–30 | [Night Vision], [Stand Fast] | grey-faced, a horn always in reach | to see the sun come up |

## Inns and taverns
| Who | Class, levels | Skills | Look | Want |
|---|---|---|---|---|
| Village [Innkeeper], north Izril | [Innkeeper] 8–18 | [Basic Cooking], [Barkeep's Memory] | apron, forearms like hams | the bill paid, no blood on the floor |
| City [Innkeeper] | [Innkeeper] 18–32 | [Ominous Presence], [Hearth's Welcome] | rings on every finger, eye on the door | the best adventurers in town as regulars |
| Drake bar owner | [Barkeep] 15–25 | [Tavern Brawler], [Quick Pour] | singed scales, a bottle in each claw | to outdrink the Watch Captain |
| Gnoll tavern cook | [Cook] 12–24 | [Scent of Spoilage], [Hearty Portions] | fur tied back, gravy on the apron | Drakes who come back for seconds |
| Terandrian [Innkeeper] | [Innkeeper] 15–28 | [Aura of Hospitality], [Grand Table] | starched collar, keys on a chain | a noble's patronage, a crest on the sign |
| Chandrar caravanserai master | [Innkeeper] or [Host] 16–30 | [Cool Shade], [Guest-Right] | robes, a ledger of every caravan | water bills paid; no blood under his roof |
| Balerosian innkeeper | [Innkeeper] 10–22 | [Pest Ward], [Hammock Weaving] | sweat-dark shirt, Lizardfolk cook in back | Selphid guests to pay for the cold room |
| [Barmaid] or [Server] | [Barmaid] 4–14 | [Quick Hands], [Balanced Tray] | knows every rumour, sells the good ones | out of town with anyone heading south |

## Trade and craft
| Who | Class, levels | Skills | Look | Want |
|---|---|---|---|---|
| Travelling [Merchant] | [Merchant] 12–30 | [Appraisal], [Secure Wagon] | good boots, purse under the shirt, hired guards | a cargo past a rival's toll |
| Market [Shopkeeper] | [Shopkeeper] 8–22 | [Shopkeeper's Eye], [Unwelcome Customer] | spectacles, a broom by the door | the thief who keeps coming back |
| Gnoll trader | [Merchant] 15–28 | [Scent of Lies], [Haggler's Patience] | tribe beads in braided fur | a Drake family's debt to the tribe |
| Drake [Merchant] | [Merchant] 18–32 | [Silver Tongue], [Sense Fake Coin] | jewelled tail-band, a clerk behind | a Walled City contract |
| Terandrian wine factor | [Merchant] 15–26 | [Vintner's Nose], [Ledger Recall] | velvet, a sample case | a cargo through Ailendamus's searches (5621) |
| Chandrar caravan master | [Caravan Leader] 20–35 | [Desert Path], [Water Rationing] | sun-black, a dozen camels | safe roads; in the conquest, to sell to both sides |
| [Slaver] of Roshal | [Slaver] or [Slave Master] 18–40 | [Bind Will], [Value Assessment] | silk and courtesy, a guard of bought soldiers | war captives at a good price |
| Balerosian reagent dealer | [Trader] 10–22 | [Ingredient Sense], [Poison Resistance] | gloves always on | a Gold-rank monster's gland |
| [Smith] | [Smith] or [Blacksmith] 12–30 | [Basic Smithing], [Tempered Steel] | burn-scarred, a leather apron | iron at last year's price |
| Dwarven master smith | [Smith] 30–50 | [Masterwork], [Heart of the Forge] | beard singed, a hammer with a name | an apprentice worth teaching |
| [Carpenter] or [Builder] | [Carpenter] 10–25 | [Steady Hands], [Measure Twice] | sawdust, a pencil behind the ear | to be paid before the roof goes on |
| [Alchemist] | [Alchemist] 12–30 | [Potion Brewing], [Ingredient Sense] | stained fingers, singed brows | a rare reagent; no questions |
| [Healer] | [Healer] 10–25 | [Steady Hands], [Detect Sickness] | rolled sleeves, smells of vinegar | patients who listen |
| [Scribe] or [Clerk] | [Scribe] 6–18 | [Neat Hand], [Copy] | ink to the wrist | a patron who pays by the page |
| Guild [Receptionist] | [Receptionist] 10–20 | [Calm Voice], [Ledger Recall] | neat, tired, a quill behind the ear | adventurers who file reports |
| [Miner] | [Miner] 10–24 | [Tunnel Sense], [Lesser Strength] | grey dust in every line | a vein of something better than iron |

## Runners and word
| Who | Class, levels | Skills | Look | Want |
|---|---|---|---|---|
| Street Runner | [Runner] 3–12 | [Quick Feet], [Shortcut] | thin, worn sandals | to stop reading the letters |
| City Runner | [City Runner] 15–28 | [Double Step], [Sure Footing] | lean, light pack, Guild seal | the next mile paid; a byname |
| Centaur Runner | [City Runner] 18–30 | [Long Gallop], [Burden Carrier] | saddlebags, braided tail | heavy cargo nobody else can carry |
| Garuda Runner | [City Runner] or [Messenger] 15–28 | [Updraft], [Keen Eye] | feathers bound for speed | cliffs and rooftops no one else uses |
| Courier | [Courier] 30–45 | [Hundred-Mile Stride], [Evasion] | famous, always about to leave | one night's hiding before a secret run |
| Guild [Mage] for [Message] | [Mage] 18–28 | [Message], [Detect Magic] | bored, reads every letter | to stop sending other people's mail |
| Royal [Herald] | [Herald] 12–25 | [Carrying Voice], [Proclamation] | tabard, a scroll case | to be heard to the back of the crowd |

## Adventurers by rank
| Who | Class, levels | Skills | Look | Want |
|---|---|---|---|---|
| Bronze, any land | [Warrior], [Rogue], [Archer], [Mage] 5–15 | [Power Strike], [Dangersense] | patched leather, a used sword, debts | to reach Silver before the money runs out |
| Silver | two classes, 15–23 | [Flawless Dodge], [Precise Shot] | mended chain, two potions, a scar | a contract that pays and a Guild that believes them |
| Gold | 24–35 | a signature Skill ([Whirlwind Cleave]), [Battle Sense] | enchanted gear, calm | one monster for one reason; sworn to defend a city in need |
| Named | 35–55 | a legend Skill, a famous artifact | known on sight; a crowd follows | something money cannot buy |
| Drake Gold team member | [Spearmaster] or [Wing Captain] 25–34 | [Aerial Strike], [Formation Step] | team colours on the scales | glory for the city's name |
| Balerosian adventurer | [Ranger] or [Spellsword] 15–28 | [Jungle Sense], [Poison Coat] | half-armour, a Selphid partner | an Eyes of Baleros contract no one else will take |
| Terandrian adventurer (rare) | [Knight-Errant] or [Hunter] 15–28 | [Lance Charge], [Tracking] | a lord's hand-me-down armour | to be noticed by a crown |

## Soldiers, by army
| Who | Class, levels | Skills | Look | Want |
|---|---|---|---|---|
| Drake city [Soldier] | [Soldier] or [Sergeant] 12–25 | [Shield Wall], [Steady Advance] | spear, shield, city colours | the city's grudge settled |
| Walled City elite (Manus, Pallass) | [Spearmaster] or [Elite Soldier] 25–38 | [Unit: Unbreakable Line], [Charge Breaker] | matched enchanted kit | to be named in the High Command's reports |
| Oldblood [Wing Commander] | [Wing Commander] 28–40 | [Aerial Dive], [Breath of Flame] | real wings, a sense of destiny | the Dragon's blood proven in battle |
| Army of Liscor mercenary | [Soldier] or [Lieutenant] 18–30 | [Formation Step], [March Without Rest] | Liscor badge, contract-tanned | pay home to Liscor; the next contract |
| Gnoll tribal warrior | [Warrior] or [Hunter] 14–28 | [Scent of Blood], [Pack Tactics] | painted fur, a spear and a bow | honour for the tribe at the Meeting |
| Human lord's levy, north Izril | [Levy] or [Soldier] 4–14 | [Lesser Endurance], [Hold Pike] | a farmer in a helmet | to be home for harvest |
| Five Family house soldier | [Soldier] or [Lancer] 15–28 | [Lance Charge], [Mounted Formation] | House livery, a good horse | the House's honour; in 5621, a war worth fighting |
| Terandrian [Knight] | [Knight] 20–35 | [Charge], [Aura of the Knight] | plate, a horse worth a house, a vow | a challenge, a cause, a lady's favour |
| Order knight (Seasons, Thorn) | [Knight] 25–40 | [Season's Blessing], [Unbroken Vow] | order tabard, season colours | the order's quarry; Belavierr (5615–21) |
| Ailendamus soldier | [Soldier] or [Sergeant] 14–26 | [Disciplined Ranks], [Quick March] | new kit, the crown's glass-and-gold badge | land in conquered country |
| Kaliv [Griffin Rider] | [Griffin Rider] 18–32 | [Dive Strike], [Bond of Wing] | scarred leathers, feathers in the hair | revenge for 5594 and 5596 |
| Reim soldier, the conquest | [Soldier] 15–30 | [Unit: King's March], [Unbreakable Morale] | patchwork armour, sunburned, grinning | to follow the King anywhere |
| Reim soldier, 5620–21 | [Soldier] or old [Veteran] 20–40 | [Rally], [Remembered Glory] | old armour polished for the King's return | the old days back |
| Jecrass [Rider] | [Rider] or [Horselord] 15–30 | [Mounted Archery], [Sure-Footed Steed] | fine horse, light armour | Jecrass free of Reim and the coalition |
| Kheltian undead soldier | animated, Level by maker | none; tireless, fearless | bone and bronze, a royal crest | none; obeys |
| Living Kheltian volunteer | [Soldier] 18–32 | [Desert March], [Ancestor's Guard] | fine armour, old-fashioned | an honoured place in death |
| Empire of Sands soldier | [Soldier] or [Sandwalker] 12–26 | [Sand Step], [Shield of Sand] | uniform of the new empire | land and pay the old crowns never gave |
| Tiqr beast-rider | [Rider] or [Beast Rider] 18–34 | [Elephant Charge], [Bond of Beasts] | feathered headdress, a war-elephant | Tiqr free again (after 5621-4-15) |
| Forgotten Wing soldier | [Soldier] 15–30 | [Disguise Formation], [Strategic Retreat] | plain grey, a small badge | the Titan's notice; a place at Elvallian |
| Iron Vanguard Dullahan | [Soldier] or [Knight] 20–38 | [Armour of Iron], [Unit: Steel Wall] | full plate, head carried at the hip | the Vanguard's honour, debts repaid |
| Maelstrom's Howling raider | [Raider] or [Lancer] 15–30 | [Ride the Storm], [Howl] | Centaur or Human, wild colours | the next charge |
| Eyes of Baleros scout | [Scout] or [Spy] 18–32 | [Unseen], [Jungle Whisper] | dark leaf-cloth, never in daylight | secrecy kept |
| Minotaur legionnaire | [Warrior] or [Legionnaire] 20–36 | [Axe Mastery], [Minotaur's Stubbornness] | horns capped in bronze, a war-axe | Minos's honour; no retreat |
| Blighted Kingdom soldier | [Soldier] 20–35 | [Demon Slayer], [Hold the Wall] | grey steel, ash in the creases | to rotate off the wall |
| [Fearless] of Rhir | [Fearless Warrior] or [Fearless Mage] 30–50 | [Fearless], [Last Stand] | marked, silent, honoured | a death that buys a wall |
| [Demon Hunter] | [Demon Hunter] 25–40 | [Track Demon], [Bane Strike] | trophies of horn, a heavy crossbow | the Demon that killed their family |
| Goblin warrior | [Warrior] or [Scout] 5–15; Hobs 15–25 | [Ambush], [Mountain Climber] | stolen gear, red eyes | to eat this winter |
| Goblin Lord's soldier (5620–21) | [Soldier] 10–20 | [Formation Step], [Night March] | rusted armour, drilled | to be more than a Goblin |
| Antinium Soldier | unclassed; Free Hive [Soldier] or [Crusader] 5–20 | [Lesser Strength], [Shield Bash] (classed) | four-armed, silent, painted (Free Hive) | to protect the Hive; to believe |

## Wistram
| Who | Class, levels | Skills and spells | Look | Want |
|---|---|---|---|---|
| First-year student | [Mage] 6–14 | [Lesser Mana Reserves]; [Light], [Flash] | robes too clean, a short wand | a faction's notice and no debts |
| Senior student | [Mage] or [Ice Mage] 14–24 | [Quick Casting]; [Ice Spike], [Stone Dart] | robes too stained | a secret worth trading |
| Faction mage (Libertarian, Revivalist, Isolationist, Centrist, Terras) | [Mage] 22–35 | [Mana Sense]; a Tier 3–4 specialty | faction pin, polite and measuring | the faction's vote; your secret |
| Teacher | [Mage] or [Magus] 30–45 | [Lecture], [Dual Casting] | old robes, a famous lecture | students who listen, a lost spell |
| Golem guard | construct | none | stone and runes | none; obeys the wards |
| Wistram News Network crew | [Mage] or [Journalist] 15–28 | [Scrying], [Recording] | orb in hand | the next broadcast's scoop (5621) |

## Nobles and their households
| Who | Class, levels | Skills | Look | Want |
|---|---|---|---|---|
| Northern Izril [Lord]/[Lady] | [Lord]/[Lady] 20–40 | [Aura of Command], [Lord's Retinue] | riding leather or silk | an alliance, a marriage, a debt called |
| Five Family scion | [Lord]/[Lady] 25–45 | [Aura of Nobility], [House's Due] | family colours, a [Maid] at the shoulder | the House's place; to be more than a scion |
| Drake Wall Lord or Lady | [Wall Lord] 30–45 | [Aura of the Wall], [Glittering Wealth] | gem-studded scales | the city's gem trade; an old grudge |
| Oldblood Drake | [Lord] or [Soldier] 20–40 | [Breath of Fire], [Wings] | true wings or breath | to be believed rare and needed |
| Terandrian court noble | [Lord]/[Lady] or [Courtier] 18–35 | [Court Etiquette], [Read Intentions] | gloves, a fan or a cane | precedence at court |
| Terandrian royal (minor) | [Prince]/[Princess] 15–30 | [Royal Bearing], [Diplomatic Immunity] | crown-pin, bodyguards | escape, or a throne |
| Chandrar ruler's vizier | [Vizier] or [Steward] 25–40 | [Counsel], [Hidden Agenda] | robes heavy with gold thread | the throne's survival, and his own |
| Chandrar minor [King]/[Queen] | [King]/[Queen] 25–40 | [Royal Decree], [Kingdom's Strength] | crown, guards, an anxious court | to survive Reim, or the coalition |
| [Steward] | [Steward] 15–30 | [Household Management], [Perfect Recall] | keys, a ledger, a cough | accounts that balance |
| [Maid] or [Butler] | [Maid]/[Butler] 10–30 | [Silent Service], [Clean Sweep] | spotless; in Magnolia's house, armed | the house in order; in 5621, the master safe |
| Page or [Squire] | [Squire] 3–12 | [Polish], [Hold Steady] | a boy or girl in borrowed livery | knighthood |

## Common folk
| Who | Class, levels | Skills | Look | Want |
|---|---|---|---|---|
| [Farmer], north Izril | [Farmer] 10–25 | [Crop Sense], [Sense Weather] | sunburnt, heavy-handed | rain at the right time; no adventurers |
| [Farmer], Chandrar oasis | [Farmer] 12–28 | [Water Finder], [Irrigation] | headcloth, cracked hands | the spring to last |
| [Shepherd] or [Herder] | [Shepherd] 8–20 | [Flock Call], [Sense Predator] | crook, dog at heel | the missing ewes found |
| [Fisher] | [Fisher] 8–20 | [Net Mending], [Sense Weather] | salt-cracked, smells of it | a good season; the sea quiet |
| [Hunter] or [Trapper] | [Hunter] 10–22 | [Tracking], [Silent Step] | furs, a bow | tracks no bestiary names |
| [Witch] (rare) | [Witch] 20–45 | a Craft, a hat | a hat, a cat, a garden | to be left alone; a debt kept (systems/magic/witchcraft.md) |
| Antinium Worker | unclassed, or [Worker] 1–10 | [Lesser Strength] | silent, polite, tireless | to serve; one has begun to paint |

## The sea
| Who | Class, levels | Skills | Look | Want |
|---|---|---|---|---|
| [Sailor] | [Sailor] 8–22 | [Sea Legs], [Knot-Tying] | tarred hands, a knife | the ship sails with them aboard |
| Ship's [Captain] | [Captain] 22–38 | [Favourable Wind], [Sense Storm] | weathered coat, a spyglass | anything carried for double |
| Drake navy officer (Zeres) | [Captain] or [Admiral] 25–40 | [Fleet Command], [Ram] | salt-crusted scales | pirate heads; Zeres's pride |
| [Pirate] | [Pirate] 12–28 | [Boarding], [Plunder Sense] | mismatched finery | a prize ship and no navy in sight |
| Drowned crew member | [Sailor] or [Diver] 15–30 | [Water Breathing], [Pressure Endurance] | grafted sea-parts | land-folk who don't stare |

## Mercenaries and the wrong side of the law
| Who | Class, levels | Skills | Look | Want |
|---|---|---|---|---|
| Hired sword, any land | [Mercenary] 12–24 | [Battle Sense], [Lesser Endurance] | gear that has been sold twice | pay up front |
| Mercenary captain | [Captain] or [Mercenary Captain] 22–35 | [Unit: Hold], [Contract Sense] | good boots, a contract case | a contract with an exit |
| [Bandit] | [Bandit] 8–20 | [Ambush], [Intimidate] | mismatched armour, missing tooth | coin before blood |
| [Bandit Leader] | [Bandit Leader] 20–28 | [Concealment], [Gang's Loyalty] | a lord's cloak, stolen | a pardon or a castle |
| Deserter turned bandit (5598–99, 5613) | [Soldier] 15–25 | [Shield Wall], [Scavenge] | old army badge filed off | to go home and not be hanged |
| [Thug] | [Thug] 6–16 | [Brawler], [Loom] | big, bored | the inn's back room on rest days |
| [Thief] | [Thief] or [Rogue] 10–25 | [Pickpocket], [Silent Step] | forgettable | the job that lets them retire |
| [Assassin] (Assassin's Guild, Germina) | [Assassin] 20–40 | [Silent Kill], [Disguise] | nobody you remember | the contract filled; no witnesses |
| [Gladiator] (Coliseum of Monarchs) | [Gladiator] 18–35 | [Crowd Pleaser], [Arena Footing] | oiled, scarred, famous locally | freedom, or the debt paid |
| [Smuggler] | [Smuggler] 12–24 | [Hidden Compartment], [Fast Talk] | sea boots, honest face | one more run before the Watch catches on |

## Era notes
- **5547–5587**: fewer Earth-born ideas, no Antinium on Izril; Gnoll tribes freer of the cities; Chandrar's guards serve many small crowns.
- **5588–5598**: Chandrar's people are Reim's soldiers, enemies or vassals; Terandrian knights and [Griffin Riders] fight Flos; Balerosian companies fight Queravia (5596–97).
- **5599–5612**: Drake and Gnoll soldiers are veterans of the Antinium Wars; Human north levies served in 5600 under the Families; in 5612 every northern guard has faced the Goblin King or the Necromancer's dead.
- **5613–5621**: Free Hive Antinium and Painted Soldiers in Liscor; Goblins killed on sight; Reim's old soldiers wake with their King (5620); Earthers appear in odd jobs and odd classes (systems/peoples/earthers.md).


===== FILE: generator/prices.md =====
# Generator — prices
type: dossier | src: canon | last: s0000 | tags: generator, prices, money, food, drink, lodging, rent, clothing, tools, travel, runners, message, ships, gear, weapons, armour, potions, magic-items, horses, slaves, wages, soldiers-pay, mercenaries, bounties, guild-fees, tolls, taxes, wartime, eras, izril, terandria, chandrar, baleros, rhir, wistram
one-line: one price list for play, base prices in Izril coin with regional, wartime and era shifts, built on the canon figures (every canon price with its source: systems/economy/prices.md, systems/economy/prices-of-gear-and-magic.md; coins and wages: systems/economy/money.md)

## How to use
Coin: 10 copper = 1 silver, 20 silver = 1 gold (universe.md). Base prices below are a fair price in a northern Izril town in a mild season, 5547–5621; then apply in order: region (Regions), season and war (Wartime and season), era (Eras). A stranger is quoted up to double; a regular or a haggler gets a tenth off; a Skill such as [Discount] or [Bargain] moves it further. Every hundred miles from the source adds a tenth to bulk goods; far enough, distance multiplies (a 26-gold yew bow sells for 400 in the far north, 4.18). Gold passes everywhere; local copper and silver differ in weight and stamp, and a money-changer takes 1 in 20. Abbreviations: c, s, g. A canon price for the place and year beats this list.

## Food and staples
| Item | Price |
|---|---|
| Bowl of stew and bread, common inn | 3–5c (inn meal 2–5c, 1.06) |
| Good hot meal with meat | 1s; a silver buys a pretty good meal (6.25) |
| Feast for one at a fine city inn | 5s–1g |
| Loaf of bread | 2–4c in the north; Liscor in 5621 1s 5c (10.23) |
| Street skewer, pastry, Nali-stick | 1–3c (Nali-stick 1c, 6.05 D) |
| Dozen eggs | 6c; cheap in Liscor (6.08) |
| Cheese, a pound | 3–6c plain; Peppermort up to 8s (4.47) |
| Butter, a pound | 5c |
| Meat, a pound | mutton 4c, pork 5c, beef 6c, monster meat 2–8c by kind |
| Fish, a pound | 2–4c at the coast, 8c inland |
| Sack of flour or grain (100 lb) | 6–10s |
| Salt, a pound | 3c on the coast, 1s far inland |
| Sugar, a pound | 3–5s; Balerosian, always dear (2.13, 6.08) |
| Honey, a jar | 1s; Ashfire honey 5g a jar to an [Alchemist] (2.44) |
| Pepper and common spice, an ounce | 2–6s |
| Saffron, a pinch | 1g (6.64) |
| Week's food for one, bought raw | 1g; small company in Baleros 4g 3s (6.05 D) |
| Iron rations for a week | 6s |

## Drink
| Item | Price |
|---|---|
| Mug of ale or cider | 2–4c; a jug 1s |
| Cup of wine | 4c–1s; a bottle of good Terandrian 1–3g |
| Shot of Drake spirits (Firebreath) | 5c–1s; the cheapest strong drink at the Wandering Inn (7.17 S) |
| Blue fruit juice | 2c a glass in 5620; 6c a cup in 5621 (1.22, 6.28) |
| Cask of ale (40 gallons) | 2g |
| Barrel of water delivered in a city | 2s (4.14 L) |
| Water in the deep desert | 1c a cup at a well, 1s a cup a day from one, a skin's worth of silver in a drought |
| Good brandy or Dwarven spirit | 5s a cup; 4–10g a bottle |

## Rooms and rent
| Item | Price |
|---|---|
| Floor or common-room bench | 2–5c |
| Shared room, one bed | 5c–1s |
| Decent private room | 1s 2c in Reizmelt (6.25); 2s; good bed 2–3s (1.20 R) |
| Pricey inn in Pallass | 1s 8c a night (7.11) |
| Best room in a city inn | 1–3g |
| Stabling and feed | 5c a night |
| Bathhouse | 5c (1.22) |
| Laundry | 2–4c a load (3.15) |
| Rent, one room, city | 1–3s a week; Liscor caps in 5621: 2s a month low districts, 1g high (prices.md) |
| Rent, a house in a town | 1–3g a month |
| Shop lease in a Walled City | 20g a term for two (5.02) |
| Good new house | 200g; a glass window 8g (4.12) |
| Farmland, an acre in the north | 3–6g; Terandria 8–15g; Drake south 10g+ |

## Clothing and tools
| Item | Price |
|---|---|
| Plain shirt and trousers | 4–8s |
| Wool cloak | 1g; oiled travelling cloak 1g 10s |
| Boots | 1–2g; Runner's boots 3–5g |
| Fine noble's outfit | 10–50g; a court gown 100g+ |
| Bolt of cloth | 14s (6.27 M); silk 5–20g |
| Hammer, saw, spade or sickle | 3–8s |
| Plough | 2–3g |
| Lantern | 6s; oil a flask 2c |
| Candles, a dozen tallow; beeswax | 4c; 3s |
| Box of matches | 1s (3.39) |
| Rope, fifty feet | 5s |
| Lockpicks | 2g, and questions |
| Paper, ten sheets; ink | 5s; 3s a pot |
| Book | 1.5–3g; a history 2g 6s (1.18, 4.17) |
| Map of a region; a Courier's map of the south | 1–3g; 2g (2.18) |

## Travel and word
| Service | Price |
|---|---|
| Seat on a caravan wagon | 1s per 10 miles; guarding it pays the fare instead |
| Coach seat between cities | 1s per 6 miles; overnight coach 1.5× |
| Hire a horse for a day; a cart and driver | 4s; 8s |
| Ferry or toll bridge | 1–4c a head, 1s a wagon |
| River barge, passenger | 3s a day |
| Street Runner, across town | 3–5c; across a city 2s (1.18) |
| City Runner, letter or small parcel | 1s per 5 miles; 2–5g for a day's run; a priority letter through a marsh 16s (5621-3) |
| City Runner, heavy or dangerous | ore 1g per 50-pound pack (1.20 R); double on danger |
| Courier | 40g a run (2.17); Invrisil–Liscor 6g 8s on the way (7.18 M); High Passes 80g (1.43 R); across a dangerous continent 350–800g (2.14) |
| [Message] | a copper per ten words plus a sending fee of 1–5s; 3–18s a message; long ones 2g+; with image 1–20g; Celum–Liscor 3–8g (1.38, 2.40, 7.37) |
| [Message] across a sea | 2–5× the land rate |
| Letter by ship, no hurry | 2s; by a traveller 1–2c (1.38) |
| Deck passage, coastal leg | 5s–1g a day, food included |
| Deck passage across a sea (Izril–Baleros, Terandria–Izril, Chandrar–Terandria) | 4–8g; a cabin 20–40g |
| Passage to Wistram | 25–40g; Liscor to Wistram with a guard 60g+ (1.46) |
| Cargo by sea | 1–3g a ton, double in war or pirate season |
| Griffin or Pegasus flight (Kaliv, rich houses) | 50–200g a trip, if they agree at all |
| Magic door, Wandering Inn, 5621 | 6s a head each way Invrisil–Liscor; 1s suggested to Pallass (7.23 LM, 7.57) |
| Teleport by a Mage's Guild | hundreds of gold a leap; a person 500g+ |

## Weapons and armour
| Item | Price |
|---|---|
| Dagger or knife | 4s–1g; kitchen knife under 10g (6.13 K) |
| Steel shortsword | 2g 3s (1.41) |
| Longsword | 4–6g; Pallassian or Dwarven 20–60g |
| Used steel sword, Baleros | 8g+ (6.04 D) |
| Spear | 8s–1g 10s |
| Pike or halberd | 1–2g |
| Axe, war or wood | 1–3g |
| Mace or warhammer | 2–4g |
| Bow, hunting; yew recurve | 1–3g; 26g in materials (4.18) |
| Crossbow | 4–8g; wooden in Baleros 2–3g, metal 16g+; Minotaur or Noelictus make 20g+ (6.04 D, 1.41) |
| Arrows or bolts, twenty | 4–8s |
| Buckler; shield | 1g 17s (1.41); 2–4g |
| Leather armour; Shield Spider armour | 3–6g; cheaper than Pallassian steel (1.18) |
| Chainmail | 25–50g |
| Breastplate | 30–80g |
| Full plate, plain | 200–500g; enchanted matched plate 10,000+ (4.10) |
| Dullahan-made armour, a set | 400–2,000g |
| Backpack, bedroll, rope, lantern, oil | 1g for the lot |
| Tent for four | 2g |
| Team supplies for a trip | 6–15g (2.32 H) |
| Caltrops; smoke bag | Prall's 37g; 2g 3s (6.01, 5.15) |

## Potions, alchemy and healing
| Item | Price |
|---|---|
| Weak healing potion | 5s–1g; Octavia's cheapest 11s 4c in 5621 (6.03) |
| Good healing potion | 1–2g and up (2.08) |
| High-grade healing potion | hundreds to thousands (1.32 R) |
| Stamina potion | 12s–2g (2.08, 6.17 S) |
| Antidote, common poisons | 1–3g |
| Mana potion | 3–10g |
| Tonic; scale balm | 4s; 11s a tin (6.62 L, 6.63 P) |
| Bark Potion | 17g (4.07) |
| Potion of Revitalization | 80g (7.46 K) |
| [Healer], set a broken leg | 5g; mage-healed 40g; full restoration 200–4,000g (2.07, 1.33 R) |
| [Healer], stitch a cut, a fever, a birth | 2–8s; 1g; 1–2g |
| Alchemist's commission | 8g (2.15) |

## Magic and enchantment
| Item | Price |
|---|---|
| Household enchantment (warming stone, cooling box) | 1–5g; cooling stone 1g 1s in Esthelm, double in Celum (7.00) |
| Preservation runes | 20–60g a cupboard (1.29) |
| Charm, one weak effect | 10–50g; a ring that stops one arrow 10–20g (2.27) |
| Truth stone | 50g (1.18) |
| Scroll, Tier 1–2 spell | 10–60g |
| Scroll, Tier 3 | 150–500g |
| Scroll, Tier 4–5 | 1,000–20,000g |
| Tier 6 scroll | 100,000g (6.65) |
| Wand, one spell | 100g cheap; good 1,000g+ (4.10, 1.57 H) |
| Spellbook, low tiers | hundreds to thousands; Tier 3 with a Tier 4 or two 300–4,000g (1.54, 4.10) |
| Enchanted robe | a few hundred (4.10) |
| Bag of holding | 600–800g; one sold at 660g (6.17 S) |
| Self-renewing artifact | 575–800g at the cheap end (2.08, 3.03) |
| Ring of one [Fireball] a day | 3,000–4,000g (2.08) |
| Gold-rank enchanted weapon | 3,000g (4.10) |
| Artifact appraisal | 80g; a dungeon artifact sells 800–2,000g (5.24 L) |
| Stone Golem, cheapest repairable; a servant Golem | 1,000g+; up to 10,000g (7.38, Wistram Days Pt. 6) |
| Month at Wistram | 20g; 100g keeps a student years (Wistram Days Pt. 1, 1.46) |
| Wistram secret | small secrets trade for favours, great ones for spells; never coin alone (Wistram Days Pt. 2) |

## Animals
| Animal | Price |
|---|---|
| Horse | 30g at least (2.44); a draft horse 20–30g |
| Warhorse | 150–400g; a Jecrass warhorse 500g+ |
| Pony or mule | 10–15g |
| Yellat or camel (Chandrar) | 15–25g |
| Ox; cow | 12g; 8g |
| Pig; goat or sheep | 2g; 1g |
| Hen | 3c |
| Guard dog; hunting hound | 2g; 5g |
| Trained hunting hawk | 5–10g |
| Griffin, trained (Kaliv) | not sold; a stolen egg 2,000g+ |
| Riding lizard (south Izril, Baleros) | 20–40g |

## Slaves (Chandrar, Roshal's caravans, some Balerosian ports)
Never sold openly in Izril's cities or Terandria; Drakes and Gnolls hate the trade.
| Kind | Price |
|---|---|
| Unskilled labourer | 15–40g |
| Skilled worker, a class of 15+ | 60–300g |
| [Soldier] or [Warrior] of 20+ | 300–1,000g |
| Mage or rare class | 1,000g+; Roshal's [Slave Masters] buy captives of war by the tent (5620-14) |

## Wages and labour
| Work | Pay |
|---|---|
| Labourer | 3–4s a day (1.20 R) |
| Hauling | 1s an hour (6.00) |
| Inn help | 1s 2c–1s 6c an hour (4.12, 5.24 L) |
| Farmhand at harvest | 2s a day and meals |
| Servant in a noble house | 1–3g a month and keep |
| Skilled craftsman | 1g a day; carpentry apprentice in Baleros 7s 2c (6.04 D) |
| Merchant or shopkeeper, net | 1g a day (1.26 R) |
| Good City Runner | 1g 10s a day (1.42) |
| [Scribe] | 2c a page; a clerk 3s a day |
| [Guardsman], town Watch | 3–5s a day; a Drake Watch 6–8s |
| Guard, Bronze-level | 8s a day (1.41) |
| [Mage] for hire, Guild rate | 2–5g a day |
| [Healer] on contract | 1–3g a day |
| Miner, Adamantium signing | 20g for a year (7.33 I) |

## Soldiers and mercenaries
| Force | Pay |
|---|---|
| Northern Izril levy | 1–2s a day while called, food found |
| Human noble's [Man-at-Arms] | 3s a day and keep |
| Drake city [Soldier] | 4–6s a day; veterans and [Sergeants] 1g |
| Drake army officer; [Strategist] | 3–10g a day; a [Strategist] 20g+ |
| Terandrian [Man-at-Arms]; [Knight] in service | 3s; 2–5g a day and a horse kept |
| Terandrian war tent of soldiers | 100g keeps one a year (Interlude – The Innkeeper's [Knight]) |
| Chandrar crown soldier | 2–4s a day; Reim pays in food, glory and loot in the conquest |
| Balerosian mercenary | 8s a combat day, 1s otherwise (1.00 D) |
| Balerosian Great Company line | 1g a combat day; company scrip spends in company towns |
| Hired Gold-rank team for a war | 200–1,000g a week |
| Rhir volunteer | 2s a day, food, a wall bunk and honour; [Demon Hunters] bounty-paid |
| Liscor's mercenary army, by contract | thousands of gold a month to the hiring city |
| Ransom of a noble officer | 100–5,000g by rank; artifacts ransomed apart, 200g each quoted |

## Adventurers, bounties and fees
Registration 2s (9.64 BH); yearly dues 1g at Bronze, 5g at Silver, 20g at Gold; the Guild takes 10% of jobs and dungeon spoils, and cities tax dungeon loot (5.27, 5.52). Bronze earn 4–8s a day, Silver 1–5g, Gold 10–100g+ (1.41, 2.16). Contract rates: a Bronze job 1–3g for the team; a Silver escort or clearing 10–40g; a Gold job 100–1,000g; a Named Adventurer names a price. Bounties: Goblin ear 1–2c (1.12), wolf 4s a head (6.18 H), Shield Spider 11s (1.30), Ogre 12g a head, 30 a leader (6.27 M), Hob Chieftain 12g 14s (1.17), adult Wyvern 100–300g from a town (systems/monsters/wyverns.md), adult Creler 2,000g (4.27 H); a nest's report pays a tenth of its clearing. Monster rates by rank: generator/monsters-and-hooks.md. Canon board: places/liscor-adventurers-guild/bounties.md.

## Tolls, taxes and fines
| Item | Price |
|---|---|
| City gate toll | 1–2c a walker, 5c a rider, 1s a wagon; goods taxed at the gate (Celum: 4s a jar of honey, 2.44) |
| Road or bridge toll on a lord's land | 2–5c a head; a noble's [Trade War] can triple it for chosen Houses (7.07) |
| Street-vendor licence, Liscor | 5s (2.13) |
| Brawl fine; striking a Drake lord | 1g; 4g (4.10) |
| A [Magistrate]'s hearing | 5s–2g |
| Merchant's Guild deposit fee | 1 in 50 a year; a small vault 800g, a safe one 2,000–4,000g (6.17 S) |
| Runner's Guild cut | 5% of a delivery (4.12) |

## Wartime and season
Apply on top of the region. A besieged or cut-off place takes the worst line that fits.
| Condition | Effect |
|---|---|
| Winter | grain, meat, wood and milk +50%, then more by season's end; deliveries stop (2.09, 4.33) |
| Spring flood around Liscor | food +25–50%, cut off from the south for weeks (5.03) |
| Army marching through | bread and ale double; horses, carts and boots vanish; lodgings taken |
| Siege, first month | food ×2–3, wood ×2, potions ×2; coin worthless, food and arrows the currency |
| Siege, long | food ×5+, rats and horses eaten; healing potions unobtainable |
| Blockade or pirate season | sea goods ×2; sugar, wine, spice ×3; passage refused |
| Monster season on the road (Goblin raids, Wyvern migration) | caravan fares and guard pay double; Runner fees +50% |
| War levy | a crown or city takes one horse in five, a tenth of grain, and every smith's output |
| After a war | weapons and armour half price (looted gear floods in); horses dear for a year; labour cheap |
| Plague or a Creler scare | healing and antidotes ×3; inns empty; gate tolls doubled to keep strangers out |
| [Trade War] or embargo on a House | iron, salt, sugar and fruit ×2–3 for those targeted (7.07, 7.11) |

## Regions
- **Liscor and the Drake south**: steel and meat cheap, bread and Human goods dear; Pallass dearest for luxuries and cheapest for steel; Salazsar cheap for gems, dear for food; Zeres cheap for fish and sea goods; Oteslia cheap for fruit, flowers and herbs; Manus cheap for arms, dear for luxuries; Fissival cheap for scrolls and spell components, dear for food; sugar from Baleros always dear (6.08).
- **North Izril towns and villages**: food a third cheaper; magic and potions dearer and scarce; villages trade in kind.
- **Invrisil and First Landing**: everything adventurers buy costs a quarter more, everything they sell a quarter less; First Landing dearest for land and wine.
- **Gnoll Great Plains**: no coin needed among tribes; gifts and barter; metalwork and potions dear, meat and hides cheap.
- **Terandria**: cloth, wine and horses cheap; plate and knights' gear the best and dearest; coin thinner but richer (10.01). Ailendamus cheap for iron and glassware; Calanfer dear for everything courtly; Kaliv for griffin feathers and mountain wool; Pheislant for fish and salt; Noelictus for crossbows and candles; Avel for bows.
- **Chandrar**: water and shade cost money in the desert; slaves, spice and dyes cheap at source; steel good in the smith-cities; Khelt's undead-farmed food cheap and plentiful; Germina's poisons and secrets dear; Illivere's Golems the best and dearest; Jecrass horses the finest; Roshal's markets cheap for people and dear for conscience.
- **Baleros**: food and lodging cheap, steel dear (a used sword 8g+, 6.04 D), mercenary labour everywhere; alchemical reagents cheap; Fraerling goods dear and tiny; Lizardfolk ports cheap for fish and fruit.
- **Rhir**: everything imported dear (×2–3), food rationed, Demon meat cheap and grey (1.02 C); weapons and potions sold at cost to the wall, dear to anyone else; Antinium never trade.
- **Wistram**: a month's keep 20g (Wistram Days Pt. 1); secrets and favours buy what coin cannot; spell lessons from a teacher 5–50g a session.
- **Drath and the far isles**: everything paid in favour and form; foreign coin weighed, not counted.

## Eras
Base prices hold through 5547–5621; these are the shifts each era brings, in the theatre named.
| Years | Where | Shift |
|---|---|---|
| 5547–5587 | everywhere | the base list; Chandrar's many small crowns tax every border, so goods crossing it cost +50% |
| 5588–5595 | Chandrar (the conquest) | horses, steel and grain ×2 in the warring realms; slaves cheap after every battle; Reim's soldiers paid in loot; mercenaries and [Champions] dear until Mars joins Flos (5589) |
| 5596–5598 | Baleros, Terandria, Izril (the Seven's invasions) | coastal Terandria and Izril's west raise sea goods ×2; levies called, labour scarce, mercenary pay doubles; Izril horses dear under the armies' requisition |
| 5598–5599 | Chandrar after Flos stops | soldiers flood home: weapons half price, labour cheap, bandits on every road, caravan guards double |
| 5599–5601 | southern Izril (First Antinium War) | south of Liscor food ×2–4; refugees fill Human cities and rent doubles; [Message] across the south ×3; iron and arrows dear across the continent; Gnoll tribes trade meat for steel |
| 5602–5611 | Izril | the long peace: base prices; Drake garrisons rebuilt, steel cheap in the south; Goblin's Lament trade (5606–5611) brings Balerosian goods cheap to its partners |
| 5612 | Izril and Baleros (Second War, Goblin King) | north Izril: siege prices in every city on the Goblin King's road, bread ×3, wood ×2; Baleros's east ports gone, sea trade ×2; the south: Antinium war prices again; [Mages] hired at any price |
| 5613–5617 | Izril | rebuilding: timber, stone and labour dear (×1.5) in the north for three years; arms cheap from the dead; Goblin bounties paid freely |
| 5618–5620 | everywhere | base list; Terandria's wars (Ailendamus–Pheislant 5618) raise southern Terandrian horse and grain ×1.5; the Trisstral–Salazsar war (5620) makes gems dear and Pallass's steel dearer |
| 5620-11 to 5621-2 | Liscor and north Izril | winter, the Goblin Lord's march: Invrisil and the road towns under siege prices; Esthelm taken (5620-14); Liscor's food +50%, then more |
| 5621-3 to 5621-4 | Liscor | after the siege, rent nearly doubles as adventurers crowd in (6.08); Liscor pays wage charts and insurance and draws Human workers (7.00); Magnolia's [Trade War] doubles iron, salt, sugar and oranges for targeted Houses (7.07) |
| 5621-5 to 5621-8 | Liscor; Terandria; Chandrar; Rhir | Liscor's food steady through the door trade, Creler scare raises healing ×2 in 5621-5; Ailendamus's searches and blockade of the Dawn Concordat raise sea goods and wine ×2–3 in Pheislant, Calanfer and Kaliv; Tiqr fallen (5621-4-15) and Reim's border war raise horses and grain ×2 in eastern Chandrar; Rhir's Fifth Wall war consumes every potion shipped south |


===== FILE: generator/settlements.md =====
# Generator — settlements
type: dossier | src: canon | last: s0000 | tags: generator, settlements, villages, towns, cities, walled-cities, gnoll-camps, castle-towns, city-states, jungle-towns, fortresses, izril, drakes, gnolls, terandria, chandrar, baleros, rhir, wistram, watch, guilds, inns, markets, eras
one-line: what a settlement of each region holds, a ready set of invented ones with leader, watch, guilds, inns and a problem for each era 5547–5621, and a five-line method for a new one (law by region: systems/law-and-rule/law.md; real places: places/_index.md)

## How to use
Canon places first: when the scene is in or near a real place, use its card (places/). For anywhere else, take a ready settlement below and give it the problem of the era being played, or build one with the method. Every ready settlement is original and may be placed anywhere its region fits; once used in play it is fixed.

## Making one
Five lines, in this order:
1. **Size**: hamlet (under 100), village (100–800), town (800–8,000), city (8,000–60,000), great city (more).
2. **Who rules**: a lord, a council, a Watch Captain, a chieftain, a company, a crown's [Governor].
3. **What it lives on**: one trade or crop, one thing it imports.
4. **Trouble**: take the era's line from Trouble by era, or a monster nest, a feud, a debt, a drought, a stranger.
5. **One sensory mark**: a smell, a sound, a colour every visitor notices.
Then name it (generator/names.md), give it its inns (Inns by size), and put one stock NPC in the inn (generator/npcs.md).

Guild rule of thumb: the Runner's Guild and the Adventurer's Guild keep a hall in nearly every town, the Mage's Guild in every city and some towns, the Merchant's Guild in cities and on the great roads. A village has none and sends for them. Chandrar and Baleros have fewer Adventurer's Guilds (armies and companies do the work); Rhir has none that matter.

## Kinds, in brief
- **Human village, north Izril**: 100–600, a palisade or none, a headman or a lord's steward; justice is a beating, the pillory or exile. One inn that is tavern and post. A few [Farmers] with spears and a [Hunter]. Market every eight days on rest days. Canon: Riverfarm, Ambault, Cimin, Embrie.
- **Human town, north Izril**: 1,000–6,000, wooden or low stone wall, a Watch of Level 5–15 [Guardsmen] under a Captain; Adventurer's and Runner's halls, sometimes a duty [Mage]; three to eight inns; a mayor or council under a lord's charter. Canon: Esthelm, Gec, Filk, Remendia.
- **Human city, north Izril**: 10,000–50,000, stone walls, gate tax, a Watch of hundreds that resents adventurers, every guild, dozens of inns, tolerated crime; a council or a Five Family's appointee. Canon: Celum, Invrisil, Reizmelt, Walta, First Landing (great city).
- **Drake city**: 10,000–40,000; high walls always; a strong, higher-levelled Watch whose Captain sits on the Council and commands in war; every citizen trains as a [Soldier]; a [Strategist] the law requires; all four guilds; ten to forty inns. Canon: Liscor, Hectval, Cellidel, Vaunt.
- **Walled City**: hundreds of thousands behind three hundred feet of enchanted wall, floors and districts like towns; councils and military ranks; a Walled City's Watch is an army (texture/the-walled-cities.md). Canon: Pallass, Manus, Salazsar, Oteslia, Zeres, Fissival.
- **Gnoll camp**: 200–3,000 in hide tents in rings, chieftain's and [Shaman]'s at the centre, herds outside; no walls, only scouts and noses; order is the chieftain's word; no guilds, trade by gift and barter. Canon: the Great Plains tribes.
- **Terandrian castle town**: 2,000–10,000 under a lord's keep on the hill; stone wall; the lord's [Men-at-Arms] as Watch, a [Knight] or two in residence; Runner's and Adventurer's halls, a Mage's Guild in the larger; five to fifteen inns; a herald reads the crown's notices on market day.
- **Chandrar city-state**: 5,000–30,000 round a water source; sandstone or mudbrick walls; the ruler's guard keeps order and duels settle insults; water rationed or sold; all guilds on a trade route; caravanserais by the gates; a slave market in many realms. Canon: Reim, Germina, Hellios, Pomle, Inamress of Jecrass.
- **Balerosian jungle town**: 500–5,000 on a river or a company road, wooden palisade and watchtowers; the controlling company's soldiers keep order and contract is law; a company recruiting hall in place of half the guilds; inns with cold rooms for Selphid bodies and stands for Dullahan armour. Canon: Talenqual (a port, 43,000), Bolandus, Daquin, Elvallian.
- **Rhir fortress**: a wall-fort or a fortified village between the Blighted Kingdom's walls; everyone serves; a [Commander] rules, the garrison is the Watch, a quartermaster the market; one mess hall for an inn. Canon: the First to Fifth Walls (places/fourth-wall.md).
- **Wistram**: one island citadel; ruled by Archmages and factions, guarded by Golems and wards; no outside guilds; food and lodging by the month; secrets trade as coin (texture/wistram.md).

## The ready set
Each line: name, kind and size | leader | watch | guilds | inns | problem by era (the era nearest the one in play).

### Izril, Human north
- **Brindle Ford**, village 300 on the north road; smells of malt in autumn | Lord Halvic Earnswell's steward, Dorrie Pennick | six [Farmers] with spears, a [Hunter] | none | the Cracked Kettle | 5580s: a lord's feud burns the toll bridge; 5612: the Goblin King's stragglers in the old mill; 5621: Goblins in the mill want to trade cabbages.
- **Hollowmere**, village 450 in sheep country; bells on every ewe | headman Bram Hedgerow | a palisade and the shepherds' dogs | none | the Wet Dog | 5600: half its young men gone south with the levy; 5612: the plague out of the north reaches the well; 5621: something eats the sheep and leaves the wool.
- **Tollan's Cross**, town 2,400 at two roads; ringing smithies | Mayor Corra Millward under a Reinhart charter | 12 [Guardsmen], Captain Harl Greaves, Level 19 | Runner's, Adventurer's halls | the Drowsy Ox, the Broken Wheel, the Two Hens, the Bent Nail | 5596–97: sells grain south to the Walled Cities' armies before Zeres and grows fat on it; 5612: walls burned by the Goblin King, rebuilt plain; 5621: the Goblin Lord's march fills it with refugees from Esthelm's road.
- **Marchbank**, town 5,000, wool and dye; the river runs blue below the dye vats | council of four guildmasters | 40 [Guardsmen], Captain Wendel One-Eye | Runner's, Adventurer's, Merchant's; one duty [Mage] for [Message] | six inns, best the Silver Bell | 5550s: dye-house strike; 5613–17: a Five Family House buys its debts; 5621: [Trade War] doubles salt and iron here and the council blames Liscor.
- **Ashgrave**, city 22,000 on the coast road; tar and fish smoke | a council with a Wellfar-appointed [Governor] | 300 [Guardsmen], Watch Captain Ysolde Ravelle, Level 31 | all four guilds, a Thieves' Guild everyone knows | 30 inns, the Ninefold Lantern for adventurers | 5598: the Seven's ships raid the harbour; 5612: holds the Goblin King's siege for nine days; 5620–21: smugglers sell Goblin ears by the barrel and the Watch is paid not to ask.

### Izril, Drake south and the Gnolls
- **Saltfang Ford**, Drake town 3,000 on a river crossing; wet stone and fish | Council of five, Watch Captain Tervek Mudclaw sits on it | 80 Watch, all trained [Soldiers], plus every citizen | Runner's, Adventurer's, a Mage's Guild post | Scales and Ale, the Burning Tail, a Gnoll tavern | 5560s: a border war with a rival city over the ford tolls; 5600: Antinium tunnels under the river; 5621: Hectval's agents buy its grain.
- **Vessk's Wall**, Drake city 18,000, quarry walls the colour of rust | Council and Strategist Lissira Duskscale | 600 Watch, Captain Isselt Ironspine, Level 34 | all four | 22 inns and bars | 5580s: owes Pallass for its walls; 5600: half its army dies at Geir; 5612: its army marches on the Fourth Hive and comes back a third; 5620–21: its mercenaries are hired out to Oteslia's quarrel with Zeres and the city feels thin.
- **A Walled City district (any)**: a floor or quarter of 30,000 | a district [Commander] under the Walled City's council | district Watch, 400, with [Mage] squads | every guild, a Walled City's specialist guilds (Pallass engineers, Fissival scrolls, Salazsar gem-cutters) | 50+ inns and bars | 5600–01: under siege by the Antinium, rationed; 5612: sends an army to the Jessal Highlands; 5621: politics of the Dragonspeaker, Oldbloods and Wall Lords spill into the street.
- **Krrsk's Camp**, Gnoll camp 900 of the Tallgrass tribe; drying meat and sage smoke | Chieftain Murrka Tallgrass and Shaman Ishkr | scouts, dogs and every adult with a spear | none | the guest-fire | 5600: sends warriors to the 20,000 who rout the Antinium (5600-5-10); 5601: travels to the Meeting of Tribes; 5621: prepares for the Meeting of Tribes and argues over the white-Gnoll rumours.

### Terandria
- **Castelain-sur-Lesse** (Calanfer), castle town 6,000 under a white keep; bells for every hour | Lady Coriane du Castelain | 60 [Men-at-Arms], Ser Aubric of the household | Runner's, Adventurer's, Merchant's, a Mage's Guild | ten inns, the Gilded Swan for the court | 5580s: Calanfer's Chandrar colony takes its younger sons; 5608: swears vengeance on Ailendamus with the crown; 5621: Ailendamus's searches stop its wine ships and the town drinks its own stock.
- **Graythorne Mill** (Ailendamus), castle town 4,000 on the border; iron and new stone | Lord Halvard Graythorne, made a lord by the war | 120 [Men-at-Arms], a [Knight] of the Thorn | Runner's, Adventurer's, Merchant's | seven inns, the Tower and Tankard | 5601–20: grows on land taken from Pheislant and Noelictus; 5618: a staging town for the Pheislant war; 5621: hosts a [Knight] order's camp for the Dawn Concordat war.
- **Glenbrae** (Kaliv), mountain castle town 2,500; griffin cries at dawn | Laird Fergal Glenbrae | the castle's [Griffin Riders], 20 | Runner's, a small Adventurer's hall | three inns, the Laughing Griffin | 5594: its riders fly south with Terandria's strike at Flos and few come home; 5621: Ailendamus raids the passes and griffin eggs go missing.
- **Gallow's Bridge**, village 400 in any kingdom; a hanging tree no one cuts | the lord's reeve, Anse the carter's cousin | the reeve and four sergeants | none | the Ploughman's Bench | any era: a [Knight] errant demands a duel at the bridge; the Hunter's Guild hunts a witch in the wood (5615 on).

### Chandrar
- **Seven Wells**, Chandrar city-state 12,000 round seven wells; date palms and dust | King Barhim of Seven Wells | the royal guard, 400 [Spearmen] | Runner's, Merchant's, Mage's Guild | 14 caravanserais, the House of Cool Water | 5580s: pays tribute to a stronger neighbour; 5588–95: bends to Flos and sends 600 soldiers; 5598: those soldiers come home as bandits; 5621: Reim's border war and the Empire of Sands both ask for its spears.
- **Halse's Gate**, city 25,000 in the north-east, Jecrass-style horse country | the [Governor] Pallan Rusk for the crown | city guard, 500, mounted | all four | 20 inns | 5589: becomes a vassal without a fight; 5598–5620: Jecrass pays Reim's reparations and the city pays most; 5621: the coalition's armies march through and requisition every horse.
- **Red Dune Market**, caravan town 3,000 on the Zeikhal's edge; spice and camel dung | a council of caravan masters | hired desert riders | Merchant's, Runner's | six caravanserais | 5590s: Reim's quartermasters buy all its grain; 5611 on: the Empire of Sands' riders raid its routes; 5621: Takhatres's Garuda burn the Empire's villages nearby and refugees arrive.
- **Oasis of Tears**, village 200 round a single spring | the spring-keeper Nahra | the village's spears | none | a tent that sells tea | any era: a Djinn bound in the spring; a lord's knights bar the water (canon parallel: Pomle, 5621-3).

### Baleros
- **Calloq's Landing**, jungle river town 2,000; rot, rain and cooking oil | the Bloodroot Irregulars' [Commander] Tessan Varrock | company soldiers, 150 | Runner's, a company recruiting hall, Merchant's post | five inns, the Leaning Palm | 5560s: changes companies three times in a decade; 5596–98: the Seven's army lands and the town hires out to both sides; 5612: Velan's army burns ports to the east and the town fills with sailors; 5621: Goblin tribes hide in the hills and the company pays for their ears.
- **Varnost Fort**, Dullahan company fort 1,500; forges at every hour | Iron Vanguard [Captain] Valdera | the garrison, 600 | Runner's, a Vanguard armoury in place of a smith's guild | two inns, the Dry Bunk | any era: a contract dispute with a Lizardfolk city; 5612: braces for Velan; 5621: Vanguard drilling against the Forgotten Wing.
- **Umbax**, Lizardfolk port 9,000 on stilts; fish markets at dawn | a merchant council, three elders | harbour guard, 200 | all four | 18 inns | 5547–71: a Fraerling Tallguard post nearby is burned; 5600s: hires Centaur hauliers to beat a rival; 5621: the Titan's students pass through on summer exercises.
- **A Fraerling village** (any, hidden in a tree or under a hill): 300 tiny folk | an elected [Mayor] and a Tallguard captain | the Tallguard with poison bolts | none for Tallfolk | one | any era: a Tallfolk has seen the gate.

### Rhir
- **Grimwatch**, fortress 4,000 between the Third and Fourth Walls; smoke and wet iron | [Commander] Haldis Holdfast | the garrison is the Watch | quartermaster's market, a Mage's Guild relay | the mess and the Last Hot Meal | 5550s: Demon raids at every dusk; 5598: overrun by the rising Antinium, who break its garrison and then vanish; 5600s: volunteers from Izril and Terandria come and few go home; 5612: Rhir's Antinium hold Hell shut and no one speaks of them; 5621: Fifth Wall war; Grimwatch sends half its garrison south.
- **Wallsdaughter**, fortified village 600 behind the Second Wall; children drill with spears | the village [Captain] Ilka | every adult | none | the Wall's Shadow | any era: the Vorepillar's descendants in the fields; a Deathless is said to have walked past at night.

### Wistram and the seas
- **Wistram**: see places/wistram-academy.md; any era: a faction war over a student; a lost study found; a bounty on a renegade.
- **Bones Tomorrow**, pirate port 1,500 on a reef isle; rum and rot | Captain Marra Two-Tides | her crews | none, a fence for each | four taverns | any era: a Bloodtear or Minotaur fleet coming; 5621: a Drowned crew wants passage for something in a sealed barrel.

## Trouble by era
Use the line for the settlement's region and the year in play. Fit it to the canon timeline (timeline.md and timeline/).
| Era | Izril north | Izril south | Terandria | Chandrar | Baleros | Rhir |
|---|---|---|---|---|---|---|
| 5547–5587 | noble feuds and Goblin tribes on the passes | Drake city-state border wars; Gnoll–Drake grudges | small kingdoms' wars and knight duels | many crowns, border taxes, a boy king in Reim | company wars, Fraerlings hunted | Demon raids, the Walls held |
| 5588–5595 | merchants profit from Chandrar's war | as before | [Griffin Riders] and knights sent at Flos (5594) | Flos's conquest: levies, sieges, vassalage, [Champions] | Niers rises; Perorn's class wins | as before |
| 5596–5599 | grain and arms sold south; the Families dismiss the southern rumours (5599) | Amerys besieges Zeres (5596–97); Rhir's army lands (5597-8); villages vanish in the south-west (5599-6) | the strike on Chandrar fails; Flos burns the southern harbours (5596-16) | the fleets sail; Flos stops (5598); soldiers come home as bandits | Queravia holds Zaland until Niers kills her (5597-14) | the expedition sails (5597-3); the Antinium take the Walls and leave (5598-8); Perorn on the walls (5599–5602) |
| 5600–5601 | levy for the south; refugees | First Antinium War: cities fall, floodwalls, refugees | sends volunteers and sells arms | the slumber; vassals drift free | Forgotten Wing formed (5601) | the Antinium hold Hell |
| 5602–5611 | peace; Goblin bounties low | rebuilding, the Hives' border forbidden | Ailendamus grows (5601 on), war on Noelictus (5608) | Empire of Sands rises (5611) | Goblin's Lament trades (5606–11) | attrition |
| 5612 | the Goblin King and the Necromancer: sieges, plague | Second Antinium War: Jessal Highlands, the War of Sighs | aid sent late | Empire of Sands takes the north-west | Zexil razed; ports lost | as before |
| 5613–5617 | walls patched, Goblins killed on sight | Antinium in Liscor, Workers beaten | Order of Seasons hunts Belavierr (5615) | Pomle's Strongest, Coliseum duels | company wars | Demon Hunters at Monarch's Pass |
| 5618–5620 | Griffin Plague (5619); Trolls freed at Ryhm | Trisstral–Salazsar war (5620) | Ailendamus beats Pheislant (5618) | Flos wakes (5620); coalition war on Reim | Titan's school; Goblins hide | attrition, Bazeth's raids |
| 5621 to summer | the Goblin Lord's march, Invrisil, the Trade War, Tyrion's army | Liscor's siege, election, Crelers, Hectval's quarrel, Meeting of Tribes | Ailendamus against the Dawn Concordat; Belavierr | Tiqr falls (5621-4-15); Reim's border war with the Empire of Sands | Goblin tribes hunted underground | Silvenia strikes; the Fifth Wall war |

## Inns by size
| Settlement | Inns and taverns |
|---|---|
| Hamlet | none; a farmhouse takes lodgers |
| Village | 1 |
| Town | 3–8 |
| City | 15–60 |
| Walled City or great city | hundreds |
| Gnoll camp | none; the guest-fire |
| Rhir fortress | the mess, and one or two that sell drink |

## Market day in brief
Every market has: a food row, a livestock corner, a smith or tinker, a potion seller, a Runner waiting for a job, a Watch pair walking it, one argument over a price, one rumour worth following. Add by region: Drake (Gnoll stalls, Pallassian steel, last month's novelty), Terandria (a herald, horses and hawks), Chandrar (water-sellers, spice, slaves), Baleros (Centaur hauliers, used arms, reagents), Rhir (quartermaster's tally, Demon meat).


===== FILE: texture/_index.md =====
# Index — texture
type: index | src: canon | last: s0000 | tags: texture, daily-life, regions, peoples
<!-- one line per entry: file | aliases | one-line summary | tags | last:sNNNN -->
adventurers-and-runners.md | Adventurer's Guild life, adventurer teams, dungeons, bounties, Balerosian adventurers | the working culture of adventurers: fees, halls, salvage, bounties, oaths, funerals, dungeons and adventuring in Baleros | adventurers, guilds, bounties, dungeons, crelers, funerals, oaths | last:s0000
ailendamus.md | Ailendamus, Wrmeriye, Ailendamus palace, Court of Masks, Order of the Hydra, Thirsting Veil, Order of Drell, House Shoel, Lucifen, Agelum | the Kingdom of Glass and Glory: its capital and palace, gardens, theatre and Court of Masks, holidays and policies, Lucifen law, its three knight orders and House Shoel | ailendamus, terandria, wrmeriye, palace, knights, order-of-the-hydra, thirsting-veil, drell, house-shoel, lucifen, agelum, court-of-masks, law | last:s0000
antinium.md | the Free Hive, Hive life, Painted Soldiers, Antinium food, the Hivelands | life in the Hive: tunnels, cubbies, paste and honey, trades, the Painted Soldiers, faith and Hive customs | antinium, free-hive, hivelands, painted-soldiers, food, pay, faith | last:s0000
baleros-cities-and-the-titans-school.md | Talenqual, Daquin, Cinfal, Elvallian, the Titan's school, Moxy, Whitewash Channel, Balerosian companies | Baleros's port cities and Elvallian, life at the Titan's school, Moxy and the Whitewash Channel, and the companies at war in 5621 | baleros, talenqual, daquin, cinfal, elvallian, titans-school, forgotten-wing, moxy, whitewash-channel, jungle-tails, companies | last:s0000
baleros-peoples.md | Lizardfolk, Nagas, Quexal, Centaurs, Dullahans, War Walkers, Selphids, Fraerlings | the peoples of Baleros and their manners: Lizardfolk and their evolutions, Centaurs, Dullahans, Selphids, Trolls, Beastkin, Fraerlings and Garuda | baleros, lizardfolk, centaurs, dullahans, selphids, fraerlings, garuda, manners | last:s0000
baleros.md | Baleros, the mercenary companies, Balerosian food, mercenary pay | Baleros's weather, land and monsters, food and drink, mercenary pay and prices, sights of the war and company customs | baleros, mercenary-companies, jungle, food, drink, pay, monsters, bathing | last:s0000
celum-and-the-human-north.md | Celum, Esthelm, Wales, Remendia, Ocre, Lancrel, Ambault, the Frenzied Hare | the southern Human cities below the High Passes: food, prices, inns, pastimes, weather, dress, customs and the country beyond the walls | celum, esthelm, wales, remendia, ocre, human-north, inns, prices, crime | last:s0000
celum-streets-and-guilds.md | Celum's streets, Celum's gates, Celum guilds, Celum Mages Guild | Celum's streets and gates, its guilds and trades, and its building materials | celum, human-north, gates, guilds, runners, alchemists, trades, materials | last:s0000
chandrar-nations.md | Germina, Hellios, Jecrass, Belchan, Medain, Pomle, Tiqr, Kilalle, Nerrhavia's Fallen, String People, Illivere, Savere, Empire of Sands | the nations of Chandrar one by one: their land, capitals, armies, peoples and ways | chandrar, germina, hellios, jecrass, pomle, tiqr, nerrhavias-fallen, string-people, illivere, savere | last:s0000
chandrar.md | Chandrar, Reim, the Zeikhal, the Jerios Bazaar, yellats | Chandrar's weather and water, food, Reim, materials and trades, slavery, dress, and its customs of war and justice | chandrar, reim, zeikhal, desert, yellats, slavery, smiths, auctions | last:s0000
drakes.md | Drake customs, Drake food, Drake oaths, Drake insults, Drake law, Oldblood ailments, Drake villages | Drake bodies and Oldblood ailments, food and drink, dress, oaths and sayings, insults, law, war, customs and villages | drakes, oldblood, food, drink, dress, oaths, insults, law, war, funerals, villages | last:s0000
gnolls.md | Gnoll tribes, City Gnolls, Great Plains camps, Meeting of Tribes, silkap | Gnoll food, trades, dress, camps, senses, speech, omens, debts, gifts, courting, mourning and City Gnoll ways | gnolls, great-plains, tribes, city-gnolls, food, senses, customs, mourning, gifts, meeting-of-tribes | last:s0000
goblins.md | Goblin tribes, Goblin camps, Goblin food, Redfang customs, Dwarfhalls Rest, Goblinhome, Cave Goblins | how Goblins camp, arm, mine, cook, name and mark themselves, mourn and meet, and how others treat them | goblins, tribes, redfang, cave-goblins, mining, food, gear, customs, bounties | last:s0000
hectval.md | Hectval, Luldem, Drisshia, Yolden, Hectval Alliance, Seventeen Fingers, Lookout Lookout Hill, Liscor's war camp | the red hills south of the Bloodfields, the three Alliance cities and Yolden, Alliance rations and ways of war, and life in Liscor's camp in 5621 | hectval, luldem, drisshia, yolden, drakes, hectval-alliance, liscor, army, antinium, crusaders, food, war | last:s0000
humans-of-izril.md | northern nobility, Five Families, First Landing, Vaunt, Nonelmar, House Byres, Knights of the Petal | Izril's Human north: looks and dress, noble houses and tables, its towns and houses, the flower code, manners and customs | humans, izril, nobility, five-families, first-landing, vaunt, knights, manners | last:s0000
invrisil.md | Invrisil, City of Adventurers, the Crag Pig, Invrisil street food | the City of Adventurers: street food, tall painted streets, markets and guilds, inns, theatre, crowds and manners, crime and blizzards | invrisil, human-north, adventurers, markets, street-food, theatre, gangs | last:s0000
khelt.md | Khelt, Koirezune, the undead kingdom, Khelt's Revenants, Sand at Sea | Khelt, where the dead labour for the living: its land, palace, food, water and customs, free daily life in Koirezune, its Revenants and its ways of war | khelt, chandrar, necrocracy, undead, palace, revenants, sand-at-sea, war | last:s0000
liscor-new-districts.md | The Wandering Inn — texture: Liscor's new districts |  | texture, liscor, expansion, building, humans, antinium, architect, roads, summer-5621 | last:s0000
liscor-seasons-and-customs.md | Liscor seasons and customs, Winter Solstice in Liscor | Liscor's winter, flood, sounds and customs, the Winter Solstice night among them | texture, liscor, winter, solstice, customs | last:s0000
liscor-streets-and-law.md | Liscor's districts, Liscor rent, Liscor Council, Liscor election, Liscor Watch | Liscor's streets and districts, trade and money, rent, its Council and first election, and its Watch and law | liscor, drakes, gnolls, streets, trade, rent, council, election, watch, law | last:s0000
liscor.md | Liscor, Market Street, the Tailless Thief, Wishdrinks, Liscor's bathhouses | daily life in Liscor: meat and street food, potions and goods, inns, taverns, drink and pastimes, and its baths | liscor, drakes, gnolls, market-street, inns, taverns, food, drink, prices, bathhouses, pastimes | last:s0000
meeting-of-tribes.md | Meeting of Tribes, Meeting of Chieftains, the Great Plains gathering, Plain's Eye, Az'muzarre, Gaarh Marsh, Ekhtouch | the Gnoll gathering of 5621 on the Great Plains: the camp's layout, food and prices, games, customs and the Meeting of Chieftains, and how the great tribes appear | gnolls, meeting-of-tribes, great-plains, tribes, chieftains, shamans, plains-eye, silverfang, ekhtouch, gaarh-marsh, azmuzarre, food, games, customs | last:s0000
oteslia.md | Oteslia, City of Growth, the Great Tree, Oteslian Druids, Treewatch, Earthtenders, siege of Oteslia | the City of Growth: its tree, lake, terraces and streets, food and drink, Druids, Treewatch and gangs, ballroom manners, and the siege of 5621 | oteslia, walled-cities, drakes, gnolls, great-tree, druids, treewatch, pegasi, gardens, food, drink, ballrooms, gangs, siege | last:s0000
pallass-floors-and-walls.md | The Wandering Inn — texture: Pallass floors and walls |  | texture, pallass, walled-cities, drakes, floors, districts, watch, defences, cage-of-pallass, armies, garuda, dullahans | last:s0000
pallass-food-and-drink.md | Tails and Scales, Pallass bars, Melinni's, Lasica's cooking | Pallass's bars, kitchens and shops: drinks, cocktails, ice and sugar | pallass, tails-and-scales, bars, food, drink, cocktails | last:s0000
pallass.md | Pallass, City of Invention, Pallass lifts, the Blacksmith's Quarter | Pallass's floors, lifts and staircases, trades and prices, pastimes, people and manners, weather and the day | pallass, walled-cities, drakes, inventions, lifts, smiths, prices | last:s0000
reizmelt-walta-and-the-northern-towns.md | Reizmelt, Blaiseford's Lookout, Gilliel Swamplands, Walta, Walchaís lands, Ulta, Sovvex, Lellisdam | the northern towns of Volume 6: Reizmelt's Runners and inns, the swamplands, the Walchaís lands, roads and kennels, the Ulta lands and the road south | human-north, reizmelt, walta, walchais, ulta, sovvex, runners, inns, prices, dogs | last:s0000
rhir.md | Rhir, the Blighted Kingdom, Paranfer, Demon meat | Rhir's tainted weather and land, food, Paranfer's streets and palace, court life and the customs of a kingdom at war | rhir, blighted-kingdom, paranfer, demons, court | last:s0000
riverfarm-and-the-countryside.md | Riverfarm, Filk, northern villages, farms, Bells | village and farm life in the Human north: food, money and work, hygiene and houses, weather, justice and village customs | riverfarm, villages, farms, countryside, human-north, justice, drought, fae | last:s0000
runners-and-couriers.md | Runners' Guild life, Couriers, City Runners, Street Runners, Openers | the Runner trade: ranks, seals, pay and prices, the Guild and Runner customs | runners, couriers, openers, runners-guild, seals, prices | last:s0000
terandria.md | Terandria, Calanfer, Kaliv, Pheislant, Menorome, Noelictus, Order of Seasons, half-Elves | Terandria's land, Kaliv and Pheislant, Calanfer, Menorome and Noelictus, trades, courts and knights, and how it treats strangers | terandria, calanfer, kaliv, menorome, noelictus, order-of-seasons, knights, half-elves | last:s0000
the-fae.md | Frost Faeries, Winter Sprites, Spring fae, faerie rules | the fae and the seasons they bring, the rules for living beside them, their feasts and manners | fae, faeries, winter, weather, iron, gifts | last:s0000
the-floodplains-and-the-road.md | Floodplains, Amentus fruit, the north road, Bloodfields, High Passes | the land round Liscor through the seasons, its plants, game and hunters, sounds, the road north, the Bloodfields and the High Passes | floodplains, liscor, blood-fields, high-passes, road, seasons, monsters | last:s0000
the-seas.md | sea crossings, House of Minos, Minotaurs, Drath, Drowned Folk, the Last Tide | crossings and pirates, Minotaur isles and manners, Drath, the Drowned Folk and the edge of the world | seas, pirates, minotaurs, drath, drowned-people, edge-of-the-world | last:s0000
the-walled-cities.md | the Six, Salazsar, Zeres, Oteslia, Fissival, Manus | what the Walled Cities share, and the daily life, colours, trades and customs of Salazsar, Zeres, Oteslia, Fissival and Manus | walled-cities, drakes, salazsar, zeres, oteslia, fissival, manus, war, mines | last:s0000
vampires.md | Vampires, the Drakle family, Drakle castle | the Drakle household near Reizmelt, and how vampires live, feed, sicken and keep their secret | vampires, drakle, reizmelt, house-byres, blood, sun, silver | last:s0000
wistram.md | Wistram Academy, the great hall, Wistram's secrets trade, Wistram factions, Terras | the crossing to Wistram, life inside the citadel, its food and drink, money, dress and manners, its hidden rooms and factions, and Eldavin's Wistram in summer 5621 | wistram, academy, mages, golems, secrets, factions, terras, eldavin | last:s0000
witches.md | Witches, covens, witch hats, the Stitch Witch, the Tea Witch | witch hats and dress, greetings and etiquette, crafts and power, trade and danger, and covens and names | witches, covens, hats, crafts, curses, riverfarm, terandria, customs | last:s0000


===== FILE: texture/adventurers-and-runners.md =====
# The Wandering Inn — texture: Adventurers
type: universe | src: canon | last: s0000 | tags: texture, adventurers, guilds, izril, baleros, bounties, dungeons, crelers, inns, funerals, oaths, greetings, prices, customs

Adventurers live from bounty to dungeon, drink in their own bars, tip in gold when lucky and burn their dead stripped of gear. Their Guild halls keep the boards, the ranks and the records; their own unwritten rules decide who picks the loot first, who answers for a botched hunt, and who stays Silver forever.

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/runners-and-couriers.md, texture/celum-and-the-human-north.md, texture/invrisil.md, texture/liscor.md.

## Adventurers
- Registration two silver for a name in the book and a Bronze token; a rank above Bronze needs references; Gold-ranks are usually Level 30 and up (wiki).
- A full startup kit for a team about 15 gold, 6 at the least (2.32 H).
- Lowest-level Guild adventurers hire out as guards at 8 silver a day each in Liscor (1.41).
- A Guild hall: a lobby for requests and bounties, a small shop, a mess hall with an open kitchen and long tables, rooms for rent, a sparring yard where only training bouts are allowed; Liscor's keeps a few small rooms for teams down on their luck (1.47 R, 1.48 R, 2.32 H).
- Salvage: the highest rank or whoever did most work picks first; dungeon loot pooled, assigned by merit, then bid for and drawn by lottery (2.32 H, 5.45).
- Bounties posted at Liscor: Quillfish, Shield Spider shells, Raskghar, Lurkersnatch Fish, slime cores, Dropbat teeth, Corusdeer horns, Goblin ears (5.27).
- Gold-rank adventurers tip lavishly, sometimes a gold coin (4.14 L); adventurers prefer artifacts to gold, since artifacts gain value (5.49).
- Gold-ranks swear an oath not to run when a city is at stake (5.08). Drake adventurers serve their home city as militia in a crisis, and a city may demand defence aid from any team, with compensation (5.27; wiki).
- Funerals: Gold-rank adventurers are stripped of gear before cremation against grave robbing; at the pyre their allies fire spells, arrows and alchemicals skyward (4.31).
- The Ruins of Albez near Celum are a Silver-rank rite of passage (3.08 H).
- Invrisil holds more active and retired adventurers than anywhere on the continent; teams perform in its plaza for contracts (3.01 E, 3.36).
- Some teams take monster jobs without fee and live on gratitude (wiki).
- They greet one another "Gold and glory" and answer "Silver and steel" (6.42 E, 6.56).
- Most teams are four or five strong, rarely more than a dozen (Interlude – The Titan's Question).
- Guilds rank threats by individual danger and share monthly reports; Gold-rank teams are trusted to finish a job without confirmation; large bounties are shared with the Merchant's and Runners' Guilds; no Guild pays for a Human's or Drake's head; a receptionist may open the vaults when the Guildmaster is away; private warnings sit on a team's record (6.16, 6.19 H, 6.48 T).
- In Pallass a high mage or a Gold-rank team can recommend someone for Gold-rank, and a Gold-rank may join its army as a [Captain] (6.39, 6.48 T).
- Bounties on Silver-rank heads run from a few hundred to a few thousand gold, on Gold-ranks tens of thousands (6.59). Killing bandits and selling their gear is normal work; a band of thirty with two [Mages] carried 20 gold 16 silver (6.18 H, 6.36 E).
- Rich adventurers are sent merchants' catalogues, the merchants paying the Courier (6.48 T).
- A team that bungles a shared hunt and gets another killed may face the dead team's friends (6.21 D).
- Crelers carry every bounty at once, local, Guild and the Blighted Kingdom's worldwide one, and the Blighted King honours by decree anyone who kills an Adult; when an adventurer dies the Guild passes his things to family or his will, and teammates may buy his gear at market price; promotions are announced to other Guilds (6.67).
- Those who ran from a fight that others held are said to stay Silver forever (6.67).

## Dungeons
- Liscor's dungeon in 5621: safe zones walled with metal palisades, a claim system for work areas, horn calls, three blasts to retreat and one long for the Facestealer; Liscor asked a few copper an entry (6.17 S, 6.48 T).

## Baleros
- Balerosian teams are smaller than companies and work mostly at monster extermination; contracts go first come first served, with etiquette expected (6.04 D).
- Its Guilds post bounties no other continent would: maiming, disfigurement, branding at extra cost, humiliation, property damage and beatings short of death (6.24 D).


===== FILE: texture/ailendamus.md =====
# The Wandering Inn — texture: Ailendamus
type: universe | src: canon | last: s0000 | tags: texture, ailendamus, terandria, wrmeriye, palace, knights, order-of-the-hydra, thirsting-veil, drell, house-shoel, lucifen, agelum, court-of-masks, law, customs

Ailendamus, the Kingdom of Glass and Glory, is the largest power in Terandria, as big as Nerrhavia's Fallen and twice the Dawn Concordat's four nations together. Two centuries of conquest under four kings made it; behind its throne sit the last immortals of Terandria, led by the Wyrm Rhisveri, who trade it their gifts for sanctuary. Its people are fed, its knights mostly commoners, its courts honest and its armies feared.

Companions: texture/terandria.md.

## The capital and the palace
- Wrmeriye, the Capital of Glass and Steel, lies near the old border with Kaliv's north, not at the kingdom's centre, with half-Elf forests nearby; its main road is thousands of feet wide; its air in late summer is crisp (8.71, 8.82 Pt. 1).
- The palace, about two hundred years old, stands on a leyline over older sites: spiral towers and coloured tiles; halls and corridors big enough for half-Giants and for a Wyrm; a dome painted with Itorin I's victory; a royal wing barred to guests; libraries, a banquet hall for guests' children; gardens with gazebos, a rowing lake, a menagerie and hedges; catacombs below with a crumbled stone fae gateway. It is normally warded against ghosts (8.36 H, 8.41, 8.75).
- The Royal Gardens: an arched entry hall posting the rules (no littering, no plucking, stay on the paths, no animals, beware the [Druids]); a false bright sky under dimensional magic; humid air, giant redwoods, an Amentus tree, glowing plants, a sunflower maze, carnivorous plants; entry by permission only (8.68).
- Sophridel's Tenniath Wing theatre, built in two months, seats 6,000 in a wide semicircle, its magic bringing sight, sound and smell close to every seat; illusions, a chandelier, a rosewood floor (8.68).
- The Court of Masks: a warded chamber with one dark entrance where nobles pick masks off pillows and debate in illusory rooms, a night lake, a desert court, without faces and without retribution for what is said; minors only with a parent (8.41, 8.71).
- The immortals' Estexil Wing: Golem sentries, a library, a greenhouse, a dimensional lake; Fithea's sanctuary of wood, water and sunlight (8.50, Interlude – Songs and Stories).

## The realm
- Colours purple and black with light green or silver, or light green and rich purple; the Hydra its emblem; its anthem sings of lance-arrows and the Kingdom of Glass and Glory; its salute is a touch under the dominant eye (8.36 H, 8.41, 8.59 H).
- Forty-one holidays, six of them for [Farmers]; collective farms and a no-starvation policy; subsidised Song Crystals; debate taught in school; [Toymakers] and travelling troupes; foundries advanced enough to build wheelchairs; noble titles given often, on merit (8.41, 8.50, 8.68).
- Ailendamus keeps its own count of months, naming one Weris; its weekdays run one off the Zekol count (8.36 H).
- Vegetarian sausages, Sugarfish syrup; the crown's spice powder carries alchemical supplements (8.50, 8.68).

## Law
- The Lucifen of House Shoel hold all law under their pact with Rhisveri. Trials are public, in a courtroom with stands, under [Detect Truth]; there are no prison sentences, and the condemned are eaten by the Lucifen, who are known as impartial and unbribable. [Judges] and [Arbiters] sit in other courts (8.50, 8.68).
- A competent Ministry of Intelligence under a [Spymaster] who once blew off her own arm to protect a letter; the [Servant of Intrigue] class (8.68).

## Knights and war
- Three orders: the Order of the Hydra, the largest in the world, commoner foot-knights of many species in purple mass-enchanted steel, in legions of two thousand, who march rather than ride, fight by duel and accept a yield, and give the Third Serpent salute; the Order of the Thirsting Veil, the smallest, women trained from eight in sealed dark armour, invisible and poisoned, harvesting Amentus pits; the Order of Drell, glass-armoured water knights on Kelpie-bred horses who will not surrender (8.36 H, 8.41, 8.46 G, 8.56, 8.69 T, 8.82 Pt. 1).
- Greatbows throwing lance-arrows some two thousand feet; Armored Graen; many [Mages]; Great Knights and Great Generals are true classes (8.06 RT, 8.24, 8.36 H).
- After Dionamella's death on 5621-8-22 the capital flew black mourning flags, the king mourned in public, and Rhisveri declared a year of mourning (8.75, 8.82 Pt. 1).

## House Shoel
- A few dozen Lucifen and fewer Agelum. Lucifen: grey skin, short horns, tails, red or many-faceted eyes, a scent of brimstone or metal and oil, no shadow; they step into a black-skied ash realm of their own at will and teach their children deadly defensive magic. Agelum, their fair cousins, lie bedridden and childless, live on mortal happiness, train Ailendamus's elite knights and make escape-feather rings (8.50, Interlude – Conversations, 8.60, 8.70 E).
- Their manor, far from the capital: bright colours, reliefs, fruit trees, a pet cemetery with a statue of the Sariant Lamb knight Ser Tubeliges, a flock of Sariant Lambs, and servants who are the best paid in the nation, with potions, holidays and large families (Interlude – Conversations, 8.56, 8.60).


===== FILE: texture/antinium.md =====
# The Wandering Inn — texture: Antinium
type: universe | src: canon | last: s0000 | tags: texture, antinium, free-hive, hive, liscor, hivelands, workers, soldiers, painted-soldiers, listeners, food, drink, pay, customs, faith

Antinium life is the Hive's: dark tunnels, shared bowls and cubbies, silent traffic that never collides, and no day or night. Workers labour and sweep, Soldiers wait in the walls, and Liscor above treats them as a necessary danger. In the Free Hive something new has begun, with Individuals who play chess, Painted Soldiers who read and dance, and a Worker who prays.

Companions: texture/liscor.md.

## The Free Hive under Liscor
- Packed-dirt walls where other Hives are stone (4.07); dark, lit every twenty feet or so by strips of glowing green fungus or orange cultivated mould (1.23 A, 1.25, 5.26 L).
- Entrance a slope where a Liscor street turns to dirt; Soldiers in wall alcoves; trespassers killed (3.27 M, 5.03, 5.39). Tunnels eight abreast, silent traffic flowing without rails, giving way by rank; drainage tunnels against the rain (5.03, 5.25 L).
- A visitor smells sawdust and quick-drying resin where Antinium build (4.29).
- Coin vaults reinforced for the weight, artifact chambers, a cavern for testing traps (6.29). Where the Hive meets the dungeon's breaches, trapped corridors end in a kill-box of rockfalls and spikes with alcoves for Worker archers; hundreds or thousands of Soldiers go into the dungeon now and then to kill and map at great cost (6.29, 6.48 T, 6.62 L).
- Paste vats take any organic matter, used paperwork included (6.29).

## The Hivelands
- Five Hives far to the west of Liscor in southern Izril, hard to leave overland in secret (5.33 B).
- The Grand Queen's chamber is carved stone with many tunnels leading off, the Queen resting on a huge dais (4.49).
- The Armored Hive works metal and arms its Soldiers in steel; the Twisted Hive keeps its Antinium from other species' sight (wiki).

## Living
- No personal quarters; shifts sharing thin dirt cubbyholes; mess halls of long dirt tables and wooden bowls; a break room with a chess table for Individuals (1.29, 3.21 L).
- Storerooms doorless and unguarded; treasury rooms holding tens of thousands of gold in neat stacks, a parchment for every withdrawal (2.33, 3.23 L).
- Workers sit to sleep and cannot lie down (1.29). Antinium do not weep (1.15).
- Workers clicking mandibles in a rhythm like a song; Workers cannot sing, and Bird can (1.23 A, 5.33 B).
- Soldiers have no language; they talk by body and through the Queen's link (6.30). Behind the mandibles is a true mouth with incisors (6.19 H).
- Listeners, a kind that hears talk five miles off, die young of the noise (6.29).
- Most Soldiers fight with their bodies, only the Armored Antinium with weapons; Workers may take bows; Antinium can ride (6.18 H, 6.19 H).

## Food
- Ground meat paste, a bowl of brown or brown-yellow paste with small bones, eaten in fifteen minutes; Soldiers' grey-green mush of mixed rotting ingredients (2.43, 3.22 L, 3.23 L, 6.62 L).
- They cannot digest bread or gluten; a Soldier can eat wheat and regret it later (Interlude – Numbtongue Pt. 2, 6.62 L). Pawn's [Create Bread] makes real bread, shared out crumb by crumb (6.62 L).
- Soldiers' soup of butter, fat, insect parts and meat, undrinkable to Humans; kills collected as food; the dead taken away for processing as food (3.22 L, 4.13 L).
- Loved: honey, bee grubs, Ashfire Bees, de-acided Acid Flies, a staple; Klbkch longs for Corusdeer (1.06, 1.24, 2.44; Interlude – Numbtongue Pt. 2). Painted Soldiers took to macaroni and cheese with Acid Flies stirred in (Interlude – Numbtongue Pt. 2). Warm milk and honey is Pawn's drink (5.25 L).
- Pretzels and sweet-potato bread stand in for wheat; a Shield Spider abdomen deep-fried and stuffed with lentils and egg (5.33 B; Interlude – Pebblesnatch and Garry).
- Garry's Antinium Edibles sells at one copper an item (wiki).
- They pay for food in silver, never run a tab, and will not eat without leave (4.29, 5.25 L).
- Alcohol and most poisons barely touch them; only Klbkch's liquor, Rxlvn, makes one drunk (6.19 H, 6.29; Interlude – Numbtongue Pt. 2).

## Trades
- Building in fast-drying resin; they hold Liscor's construction trade; an inn wing 328 gold (4.12, 4.29). They dug the city's sewers (2.09).
- Workers sweep the streets and are given a wide berth (1.17).
- Liscor takes 6 silver of every 20 they earn (4.12). A Worker roofs with copper nails (6.38).
- From spring 5621 every Soldier and Worker drew a stipend of 4 silver 6 copper, and fifty Soldiers were above ground at any hour by rotation; Painted Soldiers pool their pay for potions (6.30; Interlude – Numbtongue Pt. 2).

## Painted Soldiers
- Soldiers paint their shells, yellow splatters, purple slashes, eyes on shoulders; a white bird painted in the barracks; a memorial wall for their fallen; Soldiers reading books by lanterns (3.22 L, 4.13 L, 5.26 L, 5.33 B; Interlude – Pebblesnatch and Garry).
- Their pastimes: leather balls, chess, knitting, wet clay for pottery, a waltz taught without music (5.25 L, 5.26 L). They eat stew from special tankards (5.12).
- Each takes a name from his paint: Yellow Splatters, Falling Snow, Zebras, Twisted Vines, Firestones, Azure Clouds (6.30; Interlude – Numbtongue Pt. 1).
- Their barracks became a wing of the Hive, some seven hundred strong in 5621: high ceilings and colour, a memorial wall, a hall of packed-dirt seats for meals and sermons, boxing rings, a book corner, a paints corner, an alphabet on the wall, sleeping cubicles in rows (6.29, 6.62 L).

## Faith
- Pawn prays with a thurible of cinnamon and coals; he speaks of a Heaven with no pain, good food, no fighting and no orders, and plans a communion of bread and honey with prayer beads (3.06 L, 4.14 L, 4.15 L).
- His mass on the walls: censer in hand, each dead Soldier named, the Soldiers snapping mandibles together in unison (5.12). His prayer and touch heal wounded Soldiers (6.30).
- The dead "go into the Hive" (3.06 L).

## Customs
- Workers bow together and offer ritual condolences for a wound (1.30).
- Liscor ignores them, gives Workers simple orders, sometimes throws stones; "Ant" is the insult (1.06, 1.23 A).


===== FILE: texture/baleros-cities-and-the-titans-school.md =====
# The Wandering Inn — texture: Baleros's cities and the Titan's school
type: universe | src: canon | last: s0000 | tags: texture, baleros, talenqual, daquin, cinfal, elvallian, forgotten-wing, titans-school, featherfolk-brigade, ports, lizardfolk, centaurs, dullahans, war-games, customs, moxy, whitewash-channel, jungle-tails, companies, paeth

The port cities of Baleros are Lizardfolk towns of wood, mud brick and magicked stone, built with ramps for Centaurs and kept by whichever company holds them. Elvallian is the greatest of them, the Forgotten Wing's capital, and above it the Titan's citadel trains strategists who fail, again and again, until they do not.

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/baleros.md, texture/baleros-peoples.md.

## Port cities
- Talenqual, on the lower south-eastern coast, held by no Great Company and guarded by the Featherfolk Brigade from a six-storey castle in its centre: Lizardfolk most of the people, Centaurs, Dullahans, Humans and Nagas besides; wood and mud brick, few buildings over three storeys, stone and magic-strengthened ones at the centre; the richer districts near the docks; Centaurs keep to the middle of the street, and steps are built for them; many adventuring teams, a Gold-rank [Mage] heading the Mage's Guild (6.05 D, 6.06 D, 6.20 D).
- Daquin, a Lizardfolk port over a hundred miles from Elvallian, "sea and surf": a bowl-shaped harbour for eight warships behind a closing sea gate and outer watchtowers, stone from a nearby quarry, narrow streets and doors between buildings, an eighty-foot watchtower; no sewers, communal pits under the apartment blocks emptied by [Scourers] and [Nightmen]; tens of thousands of people under a council of four Lizardfolk and two Dullahans; sailors brawl at a Dullahan-kept inn near the docks (6.21 D, 6.22 D, 6.23 D).
- Elvallian, the Forgotten Wing's capital, three times Daquin's size: a trading hub of spires built up before the citadel; an upscale brothel there takes reservations only, smells of strawberries and keeps soundproof rooms and staff of many species (6.22 D, 6.24 D; Interlude – Foliana).

## The Titan's school at Elvallian
- A former palace with Fraer-ways, small glazed walkways and tunnels for Fraerlings throughout; ramps and doors for Centaurs and Nagas; clever magical rats steal candles from the woodwork (4.25 N, 6.07 D; Interlude – Foliana).
- Some eight hundred would-be strategists in classes of up to a hundred on the lowest floors, the upper floors barred to them; a town below lives off them with lodgings, inns and paper; failure is common, and holidays fall in summer, winter and company wars (6.21 D; Interlude – The Titan's Question).
- Mock battles with hired [Soldiers], [Actors] and over a thousand troops and Bronze adventurers, padded or blunted weapons, yellow helmets near real blades, crossbow bolts tipped with powdered paint, horses in headgear, the townsfolk watching from stands and wagering (4.25 N, 6.21 D).
- Each year's hide-and-seek: students and recent graduates hide for a day while seniors hunt them with clubs and nets, no blades or deadly magic, the rules changed yearly; crowds come from all Baleros, recruiters watch, and the winner may ask the Titan one question (6.21 D, 6.22 D, 6.23 D).
- A yearly fundraiser: Terandrian lace and Lizardfolk silks, a ballroom with sapphires melted into its marble, enchanted silk at the windows (4.25 N).


## More cities and waters, 5621
- Elvallian was a half-Elven city; five trade roads run through the forest to it, and its enchantments are the best on Baleros. Fraer-ways run through it with lockdowns, air control and movable walls. From 5621-8-14 Jungle Tails besieged it; Niers's twenty-seven Chesstowers, fireproof walking towers carried by hundreds of Lizardfolk, some shaped as chess pieces, blocked its roads, and Foliana's traps ringed it ten miles out (8.76 B, 8.77 B).
- Talenqual has no stone roads and jungle on every side, and lives off the forest; under Fezimet's Featherfolk Brigade in the weeks before 5621-8-23 it knew curfews, smoke and protests marked in yellow paint. On 5621-8-23 Paeth's tree, a Fraerling city of over 700,000 inside one giant redwood, teleported into it (8.35, 8.76 B, 8.77 B, 8.80).
- Hemglass, a paved-stone port just north of Talenqual; Looxe, half a day from it, with a Mage's Guild under a Dullahan from Wistram; Ysai, a river city of cultivated oyster beds and Purewater Pearls (8.51 D, 8.77 B).
- Moxy, a neutral Lizardfolk trade port inland up the Whitewash Channel, raised behind water locks against monsoon waves; a Centaur [Governor], the largest Drake population on Baleros, and the place to hire mercenaries. Onous, a Dullahan port about sixty miles north (8.77 B).
- The Whitewash Channel crosses Baleros from east to west, thousands of feet wide, its water chalky white, its tides reversing and surging; legend says a Tier 8 spell carved it; it is bridged, and boats keep left (8.77 B).
- Vaunth is an Iron Vanguard port; Invictel, an Iron Vanguard city, has a Dragonward Bell; the Iron Vanguard sails two Krakenbane Destroyers, low metal sea fortresses that can submerge (8.77 B, 8.78 F).

## Companies, 5621
- The Forgotten Wing holds fifty-two hotspots with its Pale Divisions; its Fraerling staff are mostly young; its 300,000 drilled Lizardfolk, the Marshwalkers, are trained to kill Nagas (8.76 B, 8.77 B).
- Jungle Tails, a Great Company Niers once toppled, returned openly by 5621-8-14 under Nagatine Scions, the Dragontouched, Wyrmgraced and Serpentborn, with Medusae, Lamias, Gorgons and Quexals, and gunner classes armed with Earth guns taken from dead Earthers; the Featherfolk Brigade, the Silscale Company and the Tailtail Army marched with it (8.76 B, 8.77 B).
- Smaller companies: Gravetender's Fist, about ten thousand, crossbows, two War Walkers, Centaur archers; the Grasgil Blockade, cold northern Dullahans; the Torum Legion; Stormhooves; the Sandskim Company; the Sea Shepherds, a [Druid] fleet that claims no ship can catch it; the Bodies of Fellden, the only Selphid company; and Kismet Securities, four of the Titan's students selling strategy for hire (8.15, 8.40 CTV, 8.51 D, 8.76 B, 8.77 B).
- Nineteen companies signed a declaration condemning Jungle Tails's attack on Paeth as a war crime (8.77 B).


===== FILE: texture/baleros-peoples.md =====
# The Wandering Inn — texture: the peoples of Baleros
type: universe | src: canon | last: s0000 | tags: texture, baleros, lizardfolk, nagas, quexal, lamia, gorgons, centaurs, dullahans, war-walkers, selphids, trolls, beastkin, fraerlings, garuda, gazers, customs, manners

Baleros is the one continent where Humans are a minority among many. Lizardfolk fill its marshes and ports, Centaurs run its plains, Dullahans keep the cold north in armour that tells their rank, Selphids wear the dead, and Fraerlings hide their villages under everyone's feet. Each people has its manners, and a stranger who reads a Centaur's grin or a Dullahan's bow wrongly learns them fast.

Companions: texture/baleros.md, texture/baleros-cities-and-the-titans-school.md.

## Lizardfolk
- The most numerous people of Baleros, in its marshes, ports and southern jungle; smaller, thinner and more colourful than the mostly one-coloured Drakes, with neck frills that rise when excited (6.05 D, 6.21 D, 6.35, 6.58).
- Friendly and social, open about sex, quick to breed; they lay eggs, their babies born with sharp teeth, and give no milk; they love rain and pranks and hate the cold (6.04 D, 6.05 D, 6.20 D; Interlude – Foliana).
- Rarely one evolves: Nagas, a man's body on a serpent's tail with two hearts, vain about it; Lamias, Gorgons, Medusae; Quexal, rarest, with feathered wing-arms and no hands, the fastest of them, most knowing magic, leaping and gliding; the evolved may gain warm blood (6.04 D, 6.05 D, 6.07 D, 6.20 D; Interlude – Foliana).
- They stood against the Dragons beside the Dullahans; Drakes despise them for the likeness (6.58). Fertility spells let Lizardfolk and Humans have children, with quirks (Interlude – The Titan's Question).

## Centaurs
- Commonest in the middle of the continent, rare in Izril for the ocean crossing (6.35).
- They hate cramped rooms, stairs, the sea and boats, so Balerosian buildings have ramps and wide rooms; they hate being ridden except by trusted friends; they are not horses, though they feel a kinship with them (6.05 D, 6.21 D, 6.22 D, 6.24 D; 6.35).
- They prize ceremony and small talk, chat while running, and can work each half independently; a wide toothy smile reads to them as a threat (6.05 D, 6.35, 6.41 E).
- They revere and protect mothers; they do not kill women outside battle nor execute female prisoners; births are hard; a foal stands within minutes and walks within an hour, speaks by about eight months, after a pregnancy of a year or more (6.05 D, 6.06 D; Interlude – Foliana).
- Troublemakers are cast out, and outcasts turn bandit (6.05 D).
- Legendary drinkers; they eat less meat than other peoples; their withers sweat (6.22 D, 6.24 D, 6.64). They pull Baleros's carriages, wagons and rickshaws (6.05 D).

## Dullahans
- The cold north is theirs, with capitals at Invictel, the largest, cold and ramparted and little changed in four hundred years, and Cephalium; a community lives in Pallass, but few on Izril (6.09, 6.32, 6.55 K).
- Armour is their body and their rank: decorated wood or metal for rich civilians, iron or steel for warriors, crudely painted wood for the poor; they grow to fit it; coloured mist rises from the neck; heads ride in baskets or slings (6.05 D, 6.31).
- The best-armoured speaks first and is greeted first; looking at the armour is respect, at the head intimacy; to bow, a Dullahan lifts off his head and holds it up, and a smith of renown is honoured so; they are reserved, a first name meaning closeness (1.03 D, 6.04 D, 6.31; Interlude – Wistram Days Pt. 7).
- Their faces show little; heads turn half round, can be thrown, and the body acts by instinct when the head is away; too heavy to climb trees; a baby's head may come off at birth, and they are careful with the young (6.09, 6.20 D, 6.23 D, 6.31; Interlude – Numbtongue Pt. 2).
- They wait until marriage (Interlude – Foliana). They punish by taking heads (6.05 D). They call Lizardfolk and Centaurs hasty (6.04 D).
- A big meal before battle; a [Cellist] in white-and-green ceramic armour plays at a Pallass bar (1.03 D, 6.10).
- War Walkers, huge Dullahans, cannot have children and treasure babies (6.23 D, 6.31).
- Dullahans and Drakes were enemies in the age of Dragons (6.31).

## Selphids
- They live in corpses and treat bodies as disposable, surviving even a head wound in one; a Selphid's name brings other Selphids to help; a Balerosian inn could rent space to their spare bodies (6.06 D, 6.10, 6.38, 6.57).
- Selphids bow instead of fighting each other (1.03 D).

## Others
- Trolls do not level and do not care about insults; some tribes serve in Baleros's monster regiments, from which Goblins are barred (6.40 E, 6.41 E).
- Beastkin are rare even here, their home: a Cat tribe among them; Squirrel Beastkin are born deaf and blind (6.05 D; Interlude – Foliana).
- Gazers live deep in the southern jungles (6.05 D, 6.35).
- Fraerlings hide their villages and ban cats wherever they live; rats are like bulls to them and some ants the size of dogs; an adult lifts many times his weight, but a [Warrior] is wasted on them, since a Level 60 can kill a Griffin and still die under a boot, and their magic is limited by their mass (Interlude – The Titan's Question; Interlude – Foliana).
- Garuda fight on the ground as well as in the air, are lightweights who like fruit drinks, and are as close in size between the sexes as Gnolls and Minotaurs (6.22 D, 6.57; Interlude – Rufelt).


===== FILE: texture/baleros.md =====
# The Wandering Inn — texture: Baleros
type: universe | src: canon | last: s0000 | tags: texture, baleros, mercenary-companies, forgotten-wing, jungle, food, drink, pay, prices, customs, bathing, monsters

Baleros is green, wet and hot, a continent of jungle and plain where war is the ordinary business of life. Mercenary companies own its towns and fight every season, villages keep recruiting grounds beside their markets, and armies of Centaurs, Dullahans, Lizardfolk and Selphids in borrowed bodies march under banners that must always fly. There are rules to the war, and breaking them costs more than losing. After Rhir it is counted, with Chandrar, the most dangerous place in the world (6.06 D).

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/baleros-peoples.md, texture/baleros-cities-and-the-titans-school.md, texture/the-seas.md.

## Weather and land
- Hot and humid even in winter; stinging insects and big carapaced mosquitoes; monsoons, forecast by [Weather Mages] and Skills, the smoke of company fires spoiling the forecasts (1.02 D, 6.05 D, 6.06 D). Every vivid bloom is poisonous (wiki).
- Shaped somewhat like the Americas: a great southern jungle of Lizardfolk, Humans and Gazers, Centaur plains in the middle, Selphids deep in the jungles, and a hammer-shaped cold north of Dullahans, the only part with lasting snow (6.05 D, 6.06 D, 6.35; Interlude – Foliana). Snow fell even elsewhere in the rare winter of 5620 (2.39).
- Trade roads kept clear for centuries; big Lizardfolk cities with towers of magicked stone (6.06 D). Centaur-drawn carriages, wagons and rickshaws carry most traffic (6.05 D).
- Rice paddies, nali-stick fields, orchards and pastures round the port towns; Lizardfolk fishing villages of canoes and white beaches where jungle streams meet the sea (1.06 D, 6.04 D, 6.05 D, 6.20 D).
- Old buried dungeons surface as the land shifts; a rain can wash one open (6.05 D).
- Monsters: twelve-foot Spear Spiders on stilt legs and Shield Spiders; Stelbore, pig-sized boars plated in steel, whose bounty pays in gold and whose steel the Guild buys by weight; giant constrictors fast as horses whose eyes sell as a delicacy for about a gold each; Armorgators over twenty feet that sink boats; Mossbears; Scattershot Porcupines with burning quills; Cyclopes that hunt mages first (6.04 D, 6.05 D, 6.20 D, 6.21 D).

## Food and drink
- Orange, frothy, sour beer sold by war vendors (1.03 D).
- Nali-sticks, thin sweet fibrous sugar stalks, a copper each; boiled, they make sugar water; sugar is its chief export, cheap at home and dear everywhere else (1.20 R, 5.00, 6.05 D; wiki).
- Rice grows best here, in water, and Lizardfolk love it; corn, blue tubers and red yellats; oranges and lemons are its natives; chocolate, newly made by a Balerosian [Chef], and peanut-butter mud bites go north (6.05 D, 6.09, 6.10, 6.30, 6.55 K, 6.64).
- Xelca meat in long strips from Lizardfolk vendors, three copper a stick (1.01 D, 6.05 D, 6.06 D).
- Drunken shrimp, live and marinated in alcohol, a Lizardfolk favourite; yellat chips; buttered corn bread (Interlude – The Titan's Question).
- Damcli Noodles with meatballs and Lizardfolk ink sauce, a Dullahan favourite; raw fish with sea urchin (6.55 K; Interlude – Niers).
- Roasted fish with salt and hot pepper at the fishing ports; Daquin is known for fine prawns (1.06 D, 6.21 D).
- A Talenqual pub serves Calian lager, dry Seamaster's Gin and sautéed prawns, with Lizardgirl and Centaur servers (6.20 D). Rum is the common spirit (6.06 D).
- Energy beans, chewed or brewed to keep awake; dreamleaf to smoke, about ten leaves a silver (6.61 L; Interlude – Embria).
- Company fare: grit food and corn with meat; breakfast soup and dry bread; field rations from bags of holding, sourdough, cheese, Picta-fruit and warm water (1.00 D, 1.02 D).
- Flies swarm meat and lay eggs in it, so a good butcher's meat is clean meat; a bill after a meal is a rare idea (6.20 D).
- Firebreath Whiskey imported from Izril; a breakfast of bananas, porridge and fruit with cinnamon in a glass-walled room cooled by spells (4.25 N).

## Pay and prices
- A mercenary 8 silver a combat day, 1 otherwise, a nightly meal and loot; a corpse-burner 1 silver a fighting night, 4 copper idle; a rotten recruiting booth 5 silver (1.00 D, 1.02 D).
- An apprentice [Carpenter]'s day 7 silver 2 copper; a wooden crossbow 2 to 3 gold, a metal one at least 16; a used steel sword at least 8 gold; a week's food for a crowded household of Earthers and adventurers 4 gold 3 silver; a dock fee 4 silver a night; a gold coin is a generous tip to a Centaur runner (6.04 D, 6.05 D, 6.07 D).
- A student's month of rent and food in Elvallian, about two gold and twenty silver (6.21 D).

## Sounds and sights
- Recruiting squares of booths and drums (1.00 D).
- A suppression company's banner of a fist bursting from soil, shining in the dark; its corpse piles, guarded by lantern soldiers, burned before dawn; workers recalled by horn at sunrise (1.03 D).
- A white flag carries a parley across a valley (1.05 D).
- Naga war vendors display wares by telekinesis from spiral couches, jewelled and guarded by Lizardmen (1.05 D).
- In Cinfal, a Dullahan [Harbormistress] directs the harbour traffic, her head in a sling, and the Inked Scale tattoos (6.07 D).

## Customs
- Every company flies its banner; attacking a neutral, a merchant or a doctor marks a company for good; suppression companies and war vendors work from neutral zones (1.02 D, 1.06 D).
- Deserters caught are beheaded; wrongful killing pays blood price (1.04 D). Bounties can be cancelled with coin (6.59).
- Six of ten raw recruits die in the first year (1.02 D). Potions go to officers and veterans first (1.01 D). [Doctors] are thought limb-sawers close to [Necromancers] (6.24 D).
- Species keep to their own fires and units (1.00 D, 1.03 D).
- Mixed nude bathing in scalding water against leeches; a hot bath on coming home from war (Interlude – Niers).
- The war merchants say liking tips the scales, but gold and blood weigh more (8.66).
- Soldiers give the Great Companies popular names: the Iron Vanguard is "the Iron Legion", Maelstrom's Howling "the Flowing Wind Company" (1.00 D).
- The hand game of three throws is sword-wand-shield, sword an open palm and wand two fingers; Lizardfolk call it sword-scroll-catapult (Interlude – The Titan's Question; Interlude – Foliana).


===== FILE: texture/celum-and-the-human-north.md =====
# The Wandering Inn — texture: Celum and the Human north
type: universe | src: canon | last: s0000 | tags: texture, celum, esthelm, wales, remendia, ocre, lancrel, ambault, humpbacker-hills, human-north, izril, inns, runners, alchemists, watch, crime, food, prices, weather, customs

The southern Human cities below the High Passes are working towns, smaller and poorer than the great ports of the far north: grey walls, cobbled main streets, a Runners' Guild that sets the pace, a Watch that is hard on the poor, and inns that are the evening's whole entertainment. Celum is their hub, about a hundred miles and a day and a half's hard run from Liscor, with Wales, Remendia and Ocre a run away and Esthelm the last Human city on the road south. Strangers who are not Human are noticed and seldom welcomed.

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/celum-streets-and-guilds.md, texture/invrisil.md, texture/reizmelt-walta-and-the-northern-towns.md, texture/humans-of-izril.md, texture/riverfarm-and-the-countryside.md, texture/adventurers-and-runners.md.

## Food and drink
- Late-autumn inns serve spiced potatoes and gristly stew, vegetables being scarce after harvest (1.44 R).
- The Frenzied Hare: beef with potatoes as meal of the day, mild ale and a strong local drink, Firebird (2.47, 3.09); crepes copied by every inn within a week (3.16).
- Wales: chicken with mashed potatoes and gravy at an inn (1.20 R). Walesian Red wine (5.07).
- Esthelm's Guild breakfast: sausage, barley bread, vegetable soup, a weak minty drink (1.47 R).
- Ale by the keg (2.17). Fries came to Celum's inns in spring 5621, copied from Erin Solstice: The Drunken Swordsman serves them salted, thicker than hers, with ketchup (6.18 H). Ocre's best inn serves real steak in winter and garlic bread (3.08 H).
- Amentus wine, distilled from the poison fruit and sold in red crystal bottles, is a noble's drink (1.19 R).

## Prices
- Good bed 2–3 silver; Wales bed and board 3 silver; a worker's day 3–4 silver, a shopkeeper's about 20 silver; six water barrels delivered 12 silver; temporary inn help 1 silver 2 copper an hour (1.20 R, 4.14 L, 5.24 L).
- Gate tax 4 silver a jar of honey, 7 a jar of Ashfire Bees; a horse 30 gold at least; books several gold, a history 2 gold 6 silver (1.32 R, 2.44; Interlude – The Antinium Wars Pt. 1).
- Celum Runners' Guild rulebook 15 silver, refunded on return; a [Message] to Liscor a couple of gold (2.08; wiki).
- A low-level [Washer] scrubs clothes for bronze coins with lye soap (3.15).
- A wolf bounty 4 silver a head; Sage's Grass a copper a pound (6.18 H). Matches at Quelm's 6 silver for a box of twenty, up from 2 silver for twenty-four (Interlude – Numbtongue Pt. 1).
- Horses are rented against a large deposit, and stable handlers, who remember every face, report horse thieves across the continent; one refused to rent to an Antinium (6.19 H).

## Inns
- Celum: the Frenzied Hare, small, cheap, a fire always going, a curtained stage; The Drunken Swordsman, counted among the finest; Blazehound, an adventurers' bar; The Rat's Tail; The Bloody Tankard; city inns keep [Tavern Toughs] (1.32 R, 1.33 R, 1.54, 3.24, 4.18).
- Ocre's The Nobleman's Disgrace, with a sumptuous private dining room and bouncers (3.08 H).

## Pastimes
- For fun: a pint, dancing, a [Shepherd] playing flute in an inn, gambling, shopping, travelling [Troubadours], [Bards] and [Tumblers] (3.15).
- Plays were unknown until the Players of Celum, who now sell autographs and tour Remendia, Ocre and Lellisdam; their storehouse theatre has a practice stage, seats, wigs, costumes, fake weapons, a writers' corner and two hired guards at the door (3.16, 5.04, 5.14, 6.08).
- Ocre parades its heroes with drums, flags and coloured flour thrown in the air (3.10).

## Weather
- Often sunny while Liscor rains, with flower fields by the walls in spring and a meadow past the north gate (5.24 L, 5.45).
- Cold winters over farmland and forest (6.06 D); Winter Sprites and Frost Faeries drive shopkeepers indoors (3.03).

## Looks and dress
- Mostly fair-skinned, hair red to brown; a darker-skinned stranger is stared at in Wales (1.20 R, 3.03).

## Customs
- Drakes are disliked ("there's history"); two or three live in Celum; Gnolls and Antinium are rare and met with hostility, the Watch reaching for weapons at Antinium (3.15, 3.41, 5.45).
- The Watch beats prisoners and lashes or exiles thieves; it settles a brawl by blaming one side and making it pay, resents adventurers, and checks faces against wanted pictures at the gate; the jail's shared cells have iron bars, a stone floor, a hole to the sewer and a stink (2.44, 3.15, 6.18 H, 6.19 H; Interlude – Numbtongue Pt. 1).
- Northern cities tolerate organised crime under Rogue's Law and blood promises; Quelm squeezed a rival shop for 12 silver a day, and the Sisters of Chell know their own by phrases such as "by serendipity" and "Chell's girls" (6.42 E; Interlude – Numbtongue Pt. 1, Pt. 2).
- Celum answers to a council of merchants and guild leaders with a mayor, owing fealty to no noble; Remendia and Ocre elect their leaders (3.30; wiki).
- In winter 5620 Celum, Wales and Remendia kept their supplies home and would not send them to ruined Esthelm (3.32).
- Esthelm honours its saviour with a plaque, and a flower-heaped grave for a girl and her Goblins stands at its centre (3.32). In 5621 it was poor, its people thinned and shaken after the Goblin Lord (6.50 I).

## Beyond the walls
- The Humpbacker Hills, tall hills before the mountains a good ride south-west of Celum, short of the High Passes; bandits camp in their valleys (6.19 H).
- Ambault, a village on the north road beyond Celum; Orefell, south and west of it near the High Passes, suffers Gargoyle and Eater Goat attacks (6.16).


===== FILE: texture/celum-streets-and-guilds.md =====
# The Wandering Inn — texture: Celum's streets and guilds
type: universe | src: canon | last: s0000 | tags: texture, celum, remendia, wales, esthelm, human-north, izril, gates, guilds, runners, adventurers, alchemists, mages-guild, trades, materials

Celum is a working Human city behind grey walls: a gate that weighs and taxes every wagon, stone in the centre and unglazed wood at the edges, and its business done through Guilds, an innkeepers' association and a handful of [Alchemists] who undercut one another. Remendia, Wales and Esthelm keep the same trades on a smaller scale.

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/celum-and-the-human-north.md, texture/adventurers-and-runners.md.

## Streets, trades and materials
- Celum: grey walls about twenty feet, built in the Drake style, round a city of ten thousand at most; spearmen and archers in the towers; a gate with a winch, scales, wagon searches, duty by weight and value, stamped papers; Runners skip the queue (1.19 R, 2.44, 3.09; Interlude – Numbtongue Pt. 1).
- Stone in the centre, unglazed wooden houses in the poor quarter, huts of orphans by the walls; most people in suburbs and farms outside (2.44, 3.03, 3.15).
- Cobbled main street with sidewalks and wooden street signs (1.19 R). No library; books bought at market (1.32 R). Magic-item sellers rare and mostly travelling (3.03).
- Runner's Guild built with iron nails against faeries (3.03). The [Message] office under a winged-wand sign, heating runes and mage lights, price board on the wall, replies held a week (2.47).
- Octavia's Stitchworks: stamina potions, pepper potions, smoke bags, tripvine bags, a stink potion the Watch banned; a bakery café across the street (2.07, 3.03; Interlude – Numbtongue Pt. 2). Four [Alchemists] in Celum in spring 5621, Octavia, Quelm, Mabel the Magnificent and Jeffil, two of them left by its end (3.30, 6.02, 6.39). Quelm's Bazaar of Alchemies has glass windows and sells matches, Tripvine bags and low-level potions (Interlude – Numbtongue Pt. 1).
- The Adventurer's Guild: two storeys, worn, an old faded sign, open shutters and no glass, nearly twice the size of Liscor's and holding some eighty; no food or drink sold, emergency potions only; three boards, for open jobs, taken assignments and exclusive contracts, each listing difficulty, level, class wanted, place, pay and urgency; the Mage's Guild stands close by for convenience (6.18 H, 6.19 H).
- Remendia's Runners' Guild is a former tavern with wall maps pinned for every Goblin band, monster and bandit (1.20 R).
- Wales has good inns and public bathhouses with attendants (1.20 R).
- Innkeepers keep an association, not a Guild (4.18); barmaids take their lunch break in the middle of the rush by custom of the trade (4.14 L, 4.15 L).
- An [Innkeeper] of a decade may stand only at Level 18, her husband holding the cooking Skills (4.12).
- Esthelm mines ore and sends it north and across the Bloodfields to Pallass (1.37, 1.45).


===== FILE: texture/chandrar-nations.md =====
# The Wandering Inn — texture: the nations of Chandrar
type: universe | src: canon | last: s0000 | tags: texture, chandrar, germina, hellios, jecrass, belchan, medain, pomle, tiqr, kilalle, nerrhavias-fallen, stitch-folk, string-people, illivere, savere, deimos, empire-of-sands, golems, water, customs

Chandrar's nations are as different as continents: an ancient Shield Kingdom round a sacred oasis, a mountain capital of stone, a horse realm whose nobles guard the rivers, a republic with a parliament, a nation with no government at all, a savanna empire of elephants and Garuda, a kingdom of String People ranked by the cloth of their bodies, a league that runs on Golems, a pirate coast, and Khelt, where the dead do the work so the living need not (texture/khelt.md).

Companions: texture/chandrar.md, texture/khelt.md, texture/the-seas.md.

## Germina
- An arid near-desert kingdom of the north-east on the edge of the great desert, landlocked, one of four Shield Kingdoms left, founded thousands of years ago by the first Quarass (6.12 K, 6.14 K).
- Ger is built round an oasis reservoir, its sacred Oasis, that feeds the city's wells; mud-brick streets and houses painted with pigments from insect shells and plants in motifs of birds and mythic beasts; the Seat of Ger, the palace, stands tallest on the slope above the water (6.12 K, 6.54 K; Interlude – Flos; wiki).
- No [Lords] or [Ladies]: [Highborn], [Councilors] and [First Warriors], who stand where knights stand elsewhere, under the Quarass (6.12 K; wiki).
- Known for [Assassins] trained and sold abroad; it grows tough yellats (6.12 K, 6.14 K; wiki).

## Hellios
- North-east of Germina and more fertile; a proud people who hate Flos of Reim; known for [Knights], stonework and iron mines (6.12 K, 6.13 K, 6.14 K).
- Blalevault, its capital, is set into a mountainside behind thick-cut stone walls, its stone houses roofed in colours; the main street runs straight to a keep cut into the mountain and enlarged by each generation; it exports stone (6.12 K).

## Jecrass, Belchan and the north
- Jecrass, a small Human realm north of Hellios and Germina: flat and better watered, plains of sheep, cows and goats, famous for horses of every kind, warhorse, racer and plough; its nobles are River Wardens who control the water (6.15 K).
- Its palace is small for a palace, every corridor named; the throne is metal and cold; the Sunset Corridor opens on sloping balconies over the plains, where nothing may be built (6.15 K).
- Belchan, a republic with a parliament of parties under an elected [Prime Minister], richer in water and fields, with a small gold mine and one of Chandrar's [Mage] schools (6.12 K, 6.15 K, 6.21 D).
- Medain, a thalassocracy and nation of adventurers with three vast magical dungeons explored for centuries; Claiven Earth in the north-west; both hate Flos (6.14 K, 6.15 K).

## Pomle
- A tiny, nearly circular nation where four others meet, the newest in Chandrar: no government, no taxes, no treasury; one oasis, the watering grounds, among orange-red plateaus and date palms; its people live in tents or in the open, martial artists, hermits, outcasts, refugees and criminals (6.15 K, 6.53 K).
- Murder is not tolerated; whoever beats the Strongest of Pomle becomes the Strongest; it welcomes anyone who wishes to train, and keeps about a hundred warriors at its canyon gap, where a border of coloured stones runs between the walls (6.15 K, 6.52 K).

## Tiqr and Kilalle
- Tiqr, an empire of savanna and oases with food enough: Garuda, zebra cavalry, hyenas, lions and Grand Elephants for war; allied with [Druid] circles (6.15 K, 6.52 K).
- Oliphant, its capital, on one of the region's few natural rivers: sprawling sandstone, ramps and few walls, some four hundred thousand people before the war, an open ivory throne room that animals may enter (6.52 K, 6.53 K).
- Kilalle to the west is led by Garuda, its steppes home to Garuda tribes; it is militarily weak (6.52 K, 6.54 K).

## Nerrhavia's Fallen and the String People
- South of Reim, one of the largest, richest and most populous nations, a kingdom of String People that was once a slave-state itself; its elites have bodies of silk; Silk ranks are officers and mages, Hemp the infantry; its army fights from chariots (6.14 K, 6.15 K, 6.52 K, 6.54 K).
- String People take off, reattach and redesign their limbs, and their bodies wear and flaw; silk, satin and Griffinfeather cloth are prized, and one of rough plant fibre is an outcast among silk; they fear fire (6.02; Interlude – Numbtongue Pt. 2; 6.52 K).

## Illivere, Savere and the south-west
- Illivere, a league of smaller states rich from industry, artisans and exports of cut stone, food and ore; its people are craftsmen and scholars; it is one of the few nations that make Golems, and its army is slow and strong; it elects a Magus-Crafter yearly, and its leaders must pass through its schooling, which teaches everything (6.15 K, 6.21 D, 6.52 K).
- Savere, prosperous, wild and lawless to its neighbours, seafaring, full of Drowned People, its ports a sanctuary for [Pirates] who raid other continents, [Pirates] and [Bandits] in its armies; its Siren walks under a rain she calls (6.14 K, 6.15 K, 6.52 K).
- Deimos, under a [King], fields camel riders and slaves; Xern's royals wear gold circlets and its soldiers ride camels; Lamult's heavily armoured [Knights] ride horses (6.15 K, 6.52 K).

## The west
- The Empire of Sands lies across the desert west past Khelt, with audience halls of black marble and districts placed by their wells (5.02, 6.14 K).


===== FILE: texture/chandrar.md =====
# The Wandering Inn — texture: Chandrar
type: universe | src: canon | last: s0000 | tags: texture, chandrar, reim, zeikhal, jerios-bazaar, desert, yellats, water, slavery, food, dress, smiths, auctions, customs, war

Chandrar is the largest continent and the driest, a land of sun-hard days and cold nights round the vast Zeikhal desert, which cuts its kingdoms off from one another for thousands of miles; they cluster on their wells, the rich ones on the southern coasts, and water is prized like gold. Most of its people are Human, with String People and Garuda among them and Drakes rare (6.12 K, 6.15 K). They wrap themselves in long robes against sand and wind, eat yellats because little else grows, and take insults seriously. War and the slave trade are as ordinary as the markets.

Companions: texture/chandrar-nations.md (Germina, Hellios, Jecrass, Pomle, Tiqr, Nerrhavia's Fallen, Illivere, Savere and the rest), texture/khelt.md, texture/the-seas.md, texture/wistram.md.

## Weather, land and water
- The Great Desert, the Zeikhal, is larger than any continent of Earth and has swallowed many kingdoms (7.09 K).
- Hot days, freezing nights; blue skies even in winter, snow only briefly in the desert or, once in a while, over a city as winter turns (2.22 K, 4.05 K, 4.06 KM, 6.12 K).
- No rain falls on the Zeikhal; [Hydromancers] who pull water from the air only dry the land further, and desalted seawater is better; a ruler whose Skill makes water or rain is precious, and a guaranteed rainfall is a wonder there (6.14 K, 6.55 K).
- Water prized like gold (Interlude – Flos).

## Food and drink
- Yellats, the staple: spicy and stringy like sweet potato, a root horrible raw that takes seventy days to grow on little water and survives drought better than potatoes; best fried; poor man's food to other kings; dried into cheap flakes (1.49, 4.00 K, 6.53 K; Interlude – King Edition; Interlude – Flos).
- Yellat-and-grain soup; lizard eggs as meat (Interlude – Flos).
- Hot spiced crescents of fried dough round Reim; bacon rolls at the palace (4.00 K, 4.01 K). Crimson sugar from the desert (1.27 R).
- Oranges are a delicacy, though common in Baleros; saffron comes from Chandrar, worth gold by the pinch; Chandrarian grapes travel abroad (6.17 S, 6.55 K, 6.64).
- The Sand Tumbler: lime-and-lemon liquor, salt on the rim (Interlude – Wistram Days Pt. 4).
- Germina is known for fermentation, spice, pottery and alchemical ingredients (wiki).

## Reim
- A circular city ringed by sixteen towers on a thirty-foot wall like a crown; sun-bleached cracked marble and eroded stone, once-painted streets torn up, rotting yellats in the stalls, food lines at volunteers' wagons; poor and underfed but bustling (2.22 K, 6.12 K; Interlude – King Edition).
- A small dry landlocked kingdom on the edge of the great desert, Germina to the north, Hellios to the north-east, Khelt to the west across a dried river valley that serves as a moat, poor petty states to the south (6.14 K, 6.54 K).
- The palace has many unused wings, a guest wing with its own indoor well, cotton bedding and drapes, bare walls, no carpets and unglazed windows; the banquet hall holds over a thousand and feeds soldiers, the king's table in the middle; servants and guards eat together off wooden platters, the king off silver with a gold-and-porcelain gravy boat (4.00 K, 6.13 K, 6.14 K).
- In corridors keep right, the centre for haste or bulky loads; no secret passages (4.01 K, 4.03 K).
- Its one working forge stands in the open on a rise inside an inner wall, a parapet looking over the city and the north road (6.13 K).
- Reim's banner: black, edged in gold, a flame of gold, silver, white and purple (4.01 K).
- Its people punch a stranger who calls their king a failure, and servants throw beer at him (4.01 K). Villagers bring wagons of food to a marching king, who measures distance in days of march rather than miles (4.03 K, 6.12 K).
- In slavery there, slaves may not be mistreated, and a criminal may choose slavery over execution (Interlude – Flos).

## Materials and trades
- Sandstone and mud brick; flat roofs where people climb to watch (Interlude – Flos; wiki). Roads are worn by sand (Interlude – Talia).
- As many horses as camels, and the camels spit (Interlude – Flos).
- The Jerios Bazaar, yearly round an oasis: magic tents larger inside, rows of weapons and working forges, djinni servants, elephants, flying carpets, turbaned stallholders, scrying orbs at 8,000 gold; no armies; thieves killed on sight by bystanders (Interlude – Flos).
- Chandrar's auctions are private and timed, with a price to buy outright; a marble-floored bazaar sells slaves and artifacts (6.51 A).
- Level 40 [Blacksmiths] are commoner here and in Terandria than elsewhere; the desert tribes forge masterpieces in small numbers; Clan Tannousin's Naq-Alrama steel; their women may not forge blades, and the tribes and many northern lands do not accept women smiths; the Tannousin banned slaves two decades ago (6.11, 6.13 K; Interlude – Flos).
- Its [Alchemists], unlike others, share their recipes (6.39).
- Roshal holds the largest slave trade; every nation keeps slaves or sells captives and criminals to it, and Chandrar exports more slaves than anywhere (4.06 KM; Interlude – Flos).
- Arenas keep [Gladiators] (6.00).

## Dress
- Long robes covering the skin; in Germina light white or grey, a coloured border on women's clothes (6.12 K; wiki).
- The Serpent Hunters, veiled String People in dark green armour, stitch-marks on their limbs; the Parasol Stroll's robed mages with enchanted parasols (4.06 KM; Interlude – Flos).

## Customs
- War is declared by sealed scroll (Xar), by a heart sent in a box, an animal's now (Elmvett), or by a rider shooting a flaming arrow into the wall under a dark blue banner of a white bird clutching a flaming arrow (Ultea) (4.04 K).
- Prisoners of war are ransomed, and those no one ransoms become slaves; a conquered land may be held as a slave-state, sending goods to its master under a garrison (6.12 K, 6.54 K).
- Guest-right is granted by the sands, with water, wine and sanctuary; among the desert clans a woman does not speak to a man in public at work (6.13 K).
- Oaths are sworn in blood with a dagger, or by a king's crown, his Seven and his soil (6.12 K, 6.54 K).
- The Black Judgment, black-armoured and veiled under silver scales, punishes debtors and lawbreakers, king or beggar (4.02 K).
- Garuda nomads cross the Zeikhal by its oases (4.00 K). Grand Elephants, up to twice an ordinary elephant's size, wander vast distances for food and are rare even here (6.15 K, 6.52 K).
- Insults are answered with steel, most of all by the Desert Clans (wiki).
- Cheap healing potions stink (4.01 K).
- Legend says the Jinn, a dead people of Chandrar, granted twisted wishes; the [Bandit Queen] class, which once ruled kingdoms, is returning (6.54 K, 6.55 K).


===== FILE: texture/drakes.md =====
# The Wandering Inn — texture: Drakes
type: universe | src: canon | last: s0000 | tags: texture, drakes, izril, south, oldblood, food, drink, dress, oaths, insults, law, customs, funerals, villages

Drakes live by pride and by their cities: every Drake belongs to a city first, quarrels with the next one over, and closes ranks against Humans. Daily life is meat, strong drink and loud talk, scales of one dominant colour and tails that give away a mood, and an old memory of Dragons and of wars won. A Drake village is quieter than a city but no less proud.

Companions: texture/liscor.md, texture/liscor-streets-and-law.md, texture/pallass.md, texture/the-walled-cities.md.

## Body and blood
- Mammals who bear live young, though they call their children hatchlings; seventy to eighty years, magic stretching it to about 120 and potions and artifacts to 140 (6.50 I, 6.57, 6.64).
- Moods show in the tail; touching a Drake's tail is a crude flirtation (6.17 S, 6.64). They grin with bared teeth, which only Humans find frightening (Interlude – Two Rats).
- Oldbloods have wings or a breath of smoke, fire, frost, lightning or acid; True Oldbloods have both, a winged acid-breather rarest of all; three-coloured scales are rare; fliers and breathers argue over which is better; an Oldblood may smell faintly of smoke (6.09, 6.11, 6.33 E, 6.48 T).
- Oldblood ailments: a misfiring breath brings coughing and breathlessness, fire and frost lines overheat or freeze, lightning lines suffer fits of the heart, acid lines ulcers and lost pregnancies; old scales rot (6.61 L).
- Cross-species fertility spells let Drakes and Gnolls have children (Interlude – Embria).
- Drakes hoard treasures of every kind, and their children hoard too (6.17 S; Interlude – Foliana). Public crying is unbearable to them (6.02).

## Food and drink
- Near carnivores who eat little bread; their sandwiches are meat with cheese and a mustard-like sauce; they like meat well done and dislike vegetables (1.36, 2.13).
- Ssarish, meat sliced thin, raw or cooked (4.09). Meat skewers and kebabs, a Drake dish loved across Izril (3.35). Fried meat dumplings (3.42).
- Fireshot, a spicy drink; Firebreath Whiskey, glowing orange, exported as far as Baleros; Drakes drink fiery spirits at every chance (4.09, 4.25 N, 4.36 O, 6.68).
- A shot of spirits comes before any other drink, even wine; a guest of rank is poured his whiskey first, and his steak comes well done and very hot with spice (4.36 O, 5.24 L).
- Great houses guard new dishes as banquet politics (5.00).
- No tipping: service is priced in (6.64).

## Dress and looks
- Toga- or robe-like clothes, some women in sarongs, rings on tails (1.11, 1.21, 2.17).
- Puffers, things to smoke lit by magic or a Drake's own fire breath, are the rage in the south and too dear to import often to Liscor (6.49).
- One main scale colour, green and blue commonest; noble lines show it: flame colours in Zeres, midnight black in Pallass (1.11, 5.13).

## Oaths and sayings
- "Dead gods" (2.20); "Ancestors bite me" (1.06); "rotscale" (1.12).
- "A long way to Rhir" for anywhere far (1.15).
- Two Drakes will fight over dust, but unite against a richer third (5.16 S, 6.49).
- One Drake is trouble, two a fight, three burn your house down, four is war (wiki).
- Drakes do not run, a soldiers' saying (4.47).
- Drakes say they would sooner take a serpent to bed than a Reinhart (1.27 R).

## Insults
- "Lizard," a grave insult from anyone else; to be likened to Lizardfolk, whom Drakes despise for the resemblance, is worse (1.06, 6.33 E, 6.49, 6.58). "Humans," muttered (1.11).
- "Turnscale," a slur for a Drake who loves his own sex (5.16 S; Interlude – Embria).
- "Furball" for a Gnoll, from the days when Drakes skinned them (6.30).
- Setting a gift beside a richer one (wiki).
- Public insult and protest are a Drake's right (5.34).

## Law and order
- Drake law fines small offences at triple damages and exiles for graver ones, sometimes with a hand or tail taken; thieves lose a hand; an exile who returns dies (6.08, 6.32, 6.37 E). It is harsher than the Human north's, which tolerates organised crime (6.42 E).
- Fines and bounties can be cleared with coin; some felons convicted in Human lands may still enter, Human crimes not being shared except for major threats; Zeres admits [Pirates] who have paid off their bounty (6.59; Interlude – Rufelt).
- A Drake city treats its Watch as part of its standing army and funds it heavily; Watches collect payments for a small fee (6.17 S, 6.19 H).
- Rank without servitude: a [Housekeeper] or [Cleaner] is an employee, and there are no [Butlers] or [Servants] (6.50 I).
- Auctions are public spectacles of open bidding (6.51 A).

## War
- Drakes win with standing armies and [Generals], and hold a Drake soldier worth one and a half Humans (6.11). A notable without rank must obey any [Lieutenant], so notables are given ranks (6.38).
- Drake companies serve a year on Rhir for experience (1.02 C). Drake adventurers owe their home city and serve as its militia in a crisis (wiki).
- Dullahans and Drakes were enemies in the age of Dragons, though some Drakes now call Dullahans old allies (6.31).

## Customs
- A military pyre asks who will avenge the dead (5.17 S). Drakes usually cremate, stone burial being costly (1.59 H, 4.31).
- Magic counts as dishonourable, so Drake [Mages] are few (Interlude – The Antinium Wars Pt. 4).
- Large cities read; villages do not; their script can be learned in a week (4.46, 6.63 P).
- Children hear of the Spear of Kissle and of Hessca the [Dragonslayer] (5.17 S).
- Chess sets in Liscor are carved in Drake and Gnoll figures, a robed [Mage] for the bishop, a Drake with buckler and scimitar for the knight (1.17).

## Villages
- Upland Drake farming villages north of Liscor keep herds of pigs, sheep and horses and sell cream and sugar to the city (1.24, 2.21).
- Sasil, a Drake village south of the Bloodfields, makes wine (5.07).


===== FILE: texture/gnolls.md =====
# The Wandering Inn — texture: Gnolls
type: universe | src: canon | last: s0000 | tags: texture, gnolls, great-plains, tribes, city-gnolls, liscor, silverfang, stone-spears, food, drink, senses, customs, mourning, gifts, meeting-of-tribes

Gnolls live by nose, tribe and debt. On the Great Plains a tribe is a ring of hide tents that moves with its herds; in Liscor and the Drake cities the City Gnolls keep their own districts and councils and pass word from home to home faster than any proclamation. A Gnoll smells a stranger's fear before the stranger speaks, says plainly what it means, and pays back what it owes to the coin.

Companions: texture/liscor.md, texture/drakes.md, texture/meeting-of-tribes.md.

## Food
- Raw meat cubes, safely prepared; a finer ssarish with light mustard; Gnolls like meat rare (2.13, 4.09, 4.43).
- Silkap, rich raw meat cubes or a spread of rendered fat, pork, spices, milk and onion, eaten on rye bread for breakfast (1.45; Interlude – Krshia). Deki paste, a spicy sauce (5.27). Marinated beef and vegetables in spicy sauce (3.37).
- Guests get raw sliced meat and spicy tea and must eat it; bitter tea with chopped meat cubes (2.40, 4.36 O). Gnolls sell a contraceptive tea (Interlude – Mating Rituals Pt. 1).
- A camp's fare: cooked trout, flatbread and lentils, fish soup with dried beef (2.28). Pemmican for lean weeks, which every tribal Gnoll eats and dislikes (wiki).
- Fischer Cows, biting meat-eaters with rich milk; Gnolls learned farming from Drakes (4.33).
- Gnollish sauce goes on everything from fish to eggs (6.31; Interlude – Embria). Gnollish drink is smooth, unlike the fiery Drake stuff, but very strong (6.68).

## Trades
- Silverfang [Traders] mine and work silver, crest a silver fang crescent, embroidered on shirts (1.11, 1.18, 1.55 R). Stone Spears [Miners] prospect gems on avalanche-bared slopes (2.28).
- Bows and hunting horns (wiki); instruments built for claws (4.42 L). In a camp every adult has a few levels in many trades (wiki).
- Healing ointment, grey-brown flecked with red (2.28); tribal healers know that a healing potion can feed an infection and keep their own poultices (6.64).

## Dress
- Light clothes even in winter: togas, kilts, breastbands, some only a loincloth; cubs run on all fours (1.11, 1.21, 2.39).
- Plains Gnolls wear paint, and a City Gnoll wearing it insults them (wiki).

## Camp
- Hide tents and round huts in rings, the outer ones breaking the wind; communal tents for the whole tribe; cook-fires, drying meat; herds grazing close; everything onto carts, sleds and sleighs when the tribe moves (wiki).
- Winter camps on rocky slopes under the mountains, children roaming a mile or two (2.34).

## Body and senses
- They smell fear, lies, sickness, a recent fight and an invisible thief, and find Humans smelly; a bloodied stranger smells to them like a [Warrior] after a first battle (1.11, 1.18, 2.20).
- A Gnoll hears a scream through a door, tracks a scent for miles, smells most drugs and poisons, knows what a colleague ate and whether a stain is sauce or blood; a smell-killing potion can scent-dupe them (6.09, 6.56, 6.61 L, 6.62 L). Their eyes are very good too (6.28).
- Stronger than Humans, males and females close in build; short tails, harder to read than a Drake's (6.17 S, 6.38, 6.57).
- About one Gnoll in ten thousand can cast magic (6.58).
- Courting gifts of reeking orange flowers meant to be eaten (Interlude – Mating Rituals Pt. 1).

## Speech, oaths and sayings
- Rolling r's, no contractions, a statement ended with "yes" at ease and a flat "no" in anger (1.11, 2.34; wiki). Elders are addressed as Honored, Honored Krshia (6.68).
- Yimur, a half-language of their own kept among Gnolls (6.63 P).
- By the tribes and lice of Izril and the Raskghar (1.11); on the tribe, or the coming Meeting of Tribes (1.45).
- "Counting your coins" for counting chickens (wiki). The hand game of three throws is knife-rock-paper to them (Interlude – Foliana).
- Shamans and Chieftains call the present age the Waning World (Interlude – Krshia).
- The tribes sing of their shrunken country in Great Plains Sing (8.02, 8.30).

## Insults and omens
- Dog, wolf-person (1.11).
- White fur, the Doombringer; such cubs are held to bring ruin on whoever keeps them (2.40; wiki).

## Customs
- Bared teeth are a smile; a truly angry Gnoll goes silent (1.11, 2.34).
- A debt is paid in kind and to the full; a thief's debt is cleared only in blood and passes to whoever shields the thief (2.40; wiki). Gnolls do not murder one another outside war or dire need (4.31).
- Courting by smelling, grooming, licking and gifts of kills; a male marks the courted home (Interlude – Mating Rituals Pt. 1).
- Gifts win a voice at the Meeting of Tribes, held every twenty years, the last in 5601 and the next in 5621: a tribe that brought Dwarven-made arms rose in standing at the last; for weeks the grass carries a city of tents and a fair of booths and common meals between them (1.46, 2.23, 2.43, 6.68; wiki).
- Tribes meeting in peace swap gifts; peace is declared under ceremony with gifts; war is declared face to face and the sides part for a day; war binds the whole species (4.36 O, 5.50 G; wiki).
- Mourning with the herds: the animals fed and pampered for days, and three stories of the dead told, a silly one, a failure never told, then on the third day the triumph and the fall (wiki).
- A tribe feasts a member's new class (4.27 H). Plains Gnolls count a child's age in winters (Interlude – Two Rats).
- At the end of the month of Rerrk Plains Gnolls drink a cup together to the warm days, a custom kept among themselves (6.68).
- Gnoll children tie the tails of caught rats together into rat kings, sixteen in the best one remembered (Interlude – Two Rats).
- Children learn sums by making change (wiki). Fake coins on graves (wiki).
- No Gnoll sets foot on Wistram or trades with anyone who speaks for it, since a Gnoll student was scorned and expelled some forty years before 5621; no tribal Gnoll had become a [Mage] in about sixty years (Interlude – Wistram Days Pt. 3; Interlude – Krshia).

## City Gnolls
- In Liscor they keep their own districts and a council of representatives, about eleven in 5621, one for every several thousand Gnolls (2.09, Interlude – Krshia).
- They touch paws in greeting and comfort; howls carry news across the city; friends howl and run to greet one returned (3.32, 4.24, Interlude – Krshia).
- They pool profits for the tribe's gift to the Meeting; Silverfang gathered spellbooks for years (2.23).
- City-raised Gnolls may lose the tribes' speech habits and traditions (5.27; The Depthless Doctor). Plains Gnolls call City Gnolls tribeless fools; City Gnolls prize freedom from a tribe's obligations (6.09).


===== FILE: texture/goblins.md =====
# The Wandering Inn — texture: Goblins
type: universe | src: canon | last: s0000 | tags: texture, goblins, tribes, izril, redfang, flooded-waters, mountain-city, dwarfhalls-rest, goblinhome, cave-goblins, caves, mining, food, gear, customs, bounties, ogres

Goblin life is lived in caves, on the march and on the edge of starvation, by people everyone else kills on sight. A tribe eats what it can steal or catch, cooks badly when it cooks at all, talks with few words and many pokes, and follows whoever beats its Chieftain. Under a strong Chieftain the same tribe drills in formations and keeps latrines and cook-wagons; in Tremborag's mountain Goblins aped Human halls and guilds.

Companions: texture/the-floodplains-and-the-road.md, texture/humans-of-izril.md.

## Camps and halls
- Damp caves of stone and smoke, grass bedding, a cooking fire, a [Warrior] on watch, Rock Crab meat hauled in, crude crossbows built by firelight (1.12, 2.14 G).
- Buckets of hollow giant-spider shells stuck together and grass baskets; gatherers sort poison fruit by [Detect Poison] (1.07).
- A big camp: looted tents at the centre, then bedrolls, then fires, with soup lines (4.46). Under Rags: tents, cook stations, food stores, latrines, a wooden barricade and tree lookouts (5.19 G); on the march cooks on wagons, a latrine wagon and a sleeping wagon (5.48 G).
- Rags's tribe builds a secret fortress of its own in the mountains, Goblinhome, in spring 5621 (Interlude – Talia).
- Tremborag's mountain, Dwarfhalls Rest: a hewn tunnel city with animal-fat lanterns, rope-and-timber bridges, ever-burning furnaces and Goblin [Blacksmiths]; long stone tables in a feasting hall under a dirty throne; cold storerooms under runes; chain jewellery marks whose Goblin is whose; low Goblins live on mushrooms, rats and soup (3.26 G, 3.28 G, 5.31 G).

## Gear
- Rusty knives, short swords, cleavers, bone axes (1.02); stone crossbows, slings with clay pellets, boom bark, acid jars (2.19 G, 2.27 G); pikes (2.36 G); Redfang wolf riders (3.26 G); spike traps round a camp (Interlude – Talia).

## Caves and mining
- Pyrite's lore of caves: meltwater caves of one rock with stalactites, stream caves, sea caves where pirates stash loot, tube caves, fracture caves and monster caves; monsters dig toward mana, so monster caves hold magic gems (6.09).
- Goblins prospect by following a mana stone's glow through the dark rather than digging blind; Rockmites, which eat stone and farm lichen, are calmed by loud clicking or music, and those fed on gold grow gilded shells (6.09; Interlude – Numbtongue Pt. 1).

## Food
- They favour fish, rarely cook, having no kitchens, and cook badly; they eat their draft animals on the march and their dead in hunger (2.19 G, 3.20 T, 3.29 G, 5.39; Interlude – Pebblesnatch and Garry).
- The Redfangs cook with spices, even corpse meat into a soup with flour, carrot and pepper (3.19 T).
- Sugar is a delicacy (3.29 G). Fresh bread was new to them in 5621 (5.59).
- Bat soup is a Chieftain's privilege; live bats are kept pinned under stones as a larder (2.19 G).
- Goblin [Cook] subclasses: [Butcher], [Scavenger], [Stewer], [Stirrer]; [Cooks] and [Stirrers] rise an hour early so the soup is ready (2.36 G, 4.32 G).
- Camp soup: thick vegetable-grain broth with a little raided meat (4.46); porridge with cinnamon, butter and sugar from captured stores; a cook-pot on a dirt-lined fire on a moving wagon; a lame horse cooked (3.29 G).
- Millet soup with fish, frogs and insects (5.48 G); fried whole fish salted (5.43); caterpillar-onion-fishhead stew, and soup boiled in an upturned Rock Crab shell (Interlude – Pebblesnatch and Garry).
- Food is hidden away before a tribe leaves (4.41 L). A thirsty tribe can drink a creek low (5.47 G).
- Most cannot read and know potions by their look (4.34). A [Shaman]'s chewed healing paste stops bleeding (6.39). A Hob will bite open a potion vial and spit out the glass (Interlude – Numbtongue Pt. 2).

## Sounds
- An ululating war cry (1.02); horns blown to taunt (4.22 E); victories celebrated in silence (5.20 G); no one out-cheers them (4.48).
- Orders passed by pokes, a dozen to cross a tribe (5.50 G).
- They weep at sad songs and hug (4.42 L).
- They have a tongue of their own, one of only two in the world wholly unlike the common speech (6.63 P; Interlude – Talia).
- They smell metal and see in the dark (Interlude – Talia).

## Names and marks
- Names are given only by a [Shaman]; a tribe without one uses nicknames, Headscratcher, Numbtongue, Rabbiteater (3.17 T).
- Each Redfang wears his own paint pattern; red paint marks a Goblin as not-food to the Eater Goats (4.33, 5.58).

## Dress
- Loincloths; Goblins would rather go naked than wear pants (4.36 O). They rarely wash (4.32 G).

## Customs
- Open challenge by known rules; the beaten tribe follows or leaves; prisoners are spared (2.27 G).
- The sit-about: two tribes facing across one fire, Chieftains five feet apart, one shared meal, violence there taboo (5.50 G).
- A Redfang war meeting puts the best warriors at the centre (5.53).
- A guest seated low at a Chieftain's feast is being insulted (3.26 G).
- The dead are burned against undeath, even a child laid on the pyre; burying one is deep respect (2.14 G, 4.32 G, 5.20 G).
- Redfang mourning: friends mark themselves with the dead one's blood, later redrawn in war paint for good (5.58).
- Raising their own dead is cruel even to Goblins (3.17 T).
- A lone survivor of a destroyed tribe may grow into a Hob, a Chieftain, then a Goblin Lord bent on vengeance (Interlude – Talia).
- The Redfangs' name protects: a Celum shop sheltered by them hangs a sign saying so (6.39).

## How others treat them
- Killed on sight; ears 2 copper at Liscor, a copper for four pairs at Celum, a copper a pair in the north in 5621; after the Battle of Liscor its Guild paid a copper a pair and a silver for a Hob's (1.12, 3.19 T, 5.59, 6.02; Interlude – Talia). The Walled Cities raised their bounty fivefold after Zel Shivertail's death (5.13).
- No one weeps for a Goblin (1.15). A Liscor newsletter that proposed ending the ear bounty drew hate mail and lost subscribers (6.28).
- Ogre clans enslave whole tribes and abuse the females; Hobs rarely arise in a slave tribe (Interlude – Talia).
- Goblins are barred even from Baleros's monster regiments (6.40 E).


===== FILE: texture/hectval.md =====
# The Wandering Inn — texture: Hectval and the war in its hills
type: universe | src: canon | last: s0000 | tags: texture, hectval, luldem, drisshia, yolden, drakes, hectval-alliance, liscor, army, antinium, crusaders, food, war, customs, 5621

South of Liscor, past the Bloodfields, the Drake city-states of Hectval, Luldem and Drisshia hold a land of red rock hills, enchanted towers and narrow passes. In summer 5621 their Alliance fought Liscor there, and Liscor's army, Antinium [Crusaders] and volunteers, camped in those hills for a month.

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/drakes.md, texture/antinium.md, texture/the-floodplains-and-the-road.md.

## The land
- Past the Bloodfields rise rugged reddish hills with enchanted archer towers on the roads, then a ridgeline of twined passes, the Seventeen Fingers, and beyond it gentler hills of caves, cliffs, valleys and loam (Interlude – Hectval Pt. 1, Pt. 2).
- Lookout Lookout Hill, all cliff faces, is named for someone who fell off one despite the first warning (Interlude – Hectval Pt. 2).
- Game: Rockgnaw Goats, kin to the Eater Goat; Corusdeer, whose antlers ignite, their steak a prized ration; armoured anteater-like beasts; Rock Crabs, whose soup bleeds blue, sour and chewy (Interlude – Hectval Pt. 2).

## The three cities
- Hectval: archers and fletching; bows are its pride (Interlude – Hectval Pt. 1, Pt. 3).
- Luldem: rocky ground, magicore mines, good beer, gickel-root farms and livestock for gelatin; its strength is magic; its Council wears puffy clothes (Interlude – Hectval Pt. 2, Pt. 3).
- Drisshia: smoke, iron mines and foundries, smoked food, steel heavy infantry with pikes (Interlude – Hectval Pt. 2, Pt. 3).
- Yolden, higher in the hills, is a "city" of twenty-two scattered rural towns behind one long curtain wall, the Big Wall, under the enchanted mountain Yodemite, which sheds floating pumice; its people wear head-and-shoulder helmets from childhood against falling stone; poor and low-levelled (Interlude – Hectval Pt. 3).
- The Alliance has a Scalespeaker; it does not take cities but fights for ransom (8.01).

## The Alliance at war
- Rations are gelatin, tinned: beef-stock sausage gelatin with corn, lobster gelatin, fish-shaped gelatins; Telgas spread, soup set solid, is a Luldem and Hectval staple (Interlude – Hectval Pt. 1, Pt. 2).
- [Morale Sergeant] officers; mounted [Riders] and Flashfire Riders cavalry; catapults; captured flags are burned; issued wands of [Light Arrow], sixty shots, rechargeable (8.28, Interlude – Hectval Pt. 2).
- Its soldiers were told the war was over a burned inn or a killed [Innkeeper]; it accepted Roshal's offer to buy prisoners, and a Drake [Slaver] of Roshal came to both camps offering gold and wine for prisoners (Interlude – Hectval Pt. 2).

## Liscor's camp
- Battalions of five hundred, squads of ten, each with a name and a patch: the Crab Battalion, the Acid Jars (Squad 5, Battalion 1), the Significant Beavers with their Fortress Beaver, the Fluffy Lancers, the Pricegougers, the Arrogant Wyrms, Friendly Mold, and a squad of the Players of Liscor with a stick-figure badge (Interlude – Hectval Pt. 1–3).
- Erin's magic door stood in the camp, opening to Liscor at set times; squads drew lots for leave in the city, two squads a week, and came back with gifts (Interlude – Hectval Pt. 1, Pt. 3).
- The Antinium ate paste, green, grey, brown or orange, made from grain, plants and the dead of both sides; Olesm ordered them full rations, a meal before battle, books, toys and blankets. The [Crusaders] heard sermons from their own [Priests], wore their dead comrades' armour, and carried a flag covered in unit patches that mended itself (Interlude – Hectval Pt. 2).
- The 4th Company kept apart from the Antinium and spoke of Liscor as sitting on a Tier 7 trap spell (Interlude – Hectval Pt. 2).


===== FILE: texture/humans-of-izril.md =====
# The Wandering Inn — texture: Humans of Izril
type: universe | src: canon | last: s0000 | tags: texture, humans, izril, north, nobility, five-families, reinhart, veltras, walchais, first-landing, vaunt, nonelmar, house-byres, knights-of-the-petal, knights, flower-code, manners, food, dress, oaths, crime, roads

Izril's Humans live north of the High Passes, in a land the Five Families conquered thousands of years ago and still own from their estates, with lesser houses and walled city-states under them and no king. Life runs from the grand port cities of the far north, where the nobles live, down to small poor towns near the mountains and the Goblins. Nobles keep pink sitting rooms, sugared tea and old grudges; commoners keep their guilds, their Runners and a wary eye on anyone who is not Human.

Companions: texture/celum-and-the-human-north.md, texture/invrisil.md, texture/reizmelt-walta-and-the-northern-towns.md, texture/riverfarm-and-the-countryside.md, texture/vampires.md.

## Looks and dress
- Mostly fair-skinned, hair red to brown (1.20 R).
- A knight's daughter in silver plate with the house emblem (1.47 R). The Knights of the Petal, the Rose Knights, ride in light pink and red armour and answer any insult to their Lady with injury anywhere in Izril; Lady Bethal Walchaís rides in a slashed yellow-and-red riding dress (4.47, 4.48, 6.25, 6.26; Interlude – The Antinium Wars Pt. 3).
- Lady Magnolia Reinhart's colour is pink, which she calls mauve: pink mansions, couches and carriage; her gowns carry stain-ward spells; her house motto is "Gold for blood" (1.19 R, 3.13, 3.14, 6.27 M). Tyrion Veltras dresses in black (4.06 KM).

## Noble houses and tables
- Kitchens with preservation runes renewed yearly by an [Enchanter], rune-lit stoves, heating knives; preservation runes cost 20–60 gold (1.27 R, 1.29).
- Tea in a sitting room scented with lavender: lime-tasting gold-green tea, raspberry tea sugared nearly to syrup (2.38, 3.13; Interlude – Quiet Discussions).
- A butler tastes every wine first, an old custom against poison (2.37).
- A noble's feast: roast pheasants, many cuts of meat, cheeses, wine, fruit, bread, spicy and sweet dips, olives, a crab (2.39). Guests' rooms stocked with iced wine, crackers, cheeses and rare fruit (2.37).
- On the road: hot goat's milk, bacon-wrapped pork loin, hot buttered rolls; no wine for the driver (4.38 B). A carriage breakfast of spiced nutmeg biscuits, fruit, milk, butter and egg, the sugar cubes rationed by the [Maid] (6.27 M).
- Perisgraé cheese, from a rock-eating breed of goat; wines from extinct plants (2.37).
- Letters on rich parchment with wax seals and orchid-like perfume (4.23 E).
- Ballrooms of marble floors, chandeliers, silk curtains and glass windows; gardens under magical weather control with a raincloud and hedge mazes (4.06 KM, 4.44 M). Magnolia's mansion outside Invrisil has ensorcelled walls and gates, Steel Golems, a rain cloud that can cast [Chain Lightning], enchanted creatures with transparent bodies swimming over its outer walls, a whale among them that can rise from the stonework to swallow an intruder, and a hedge maze over a dozen feet high set with toadstools (6.27 M).
- Gatherings with standing meals, [Jugglers], [Bards], actors, sweets and pudding; guests bring mushrooms, beef and stuffed eggs (5.10 E, 5.11 E).
- In war camps, cheap wine for officers, and food watched against poison (5.52, 5.60).

## Towns and houses of the north
- House Byres: minor, silver mines, [Merchants], a tradition of arms, once famous Vampire hunters, silver necklaces against Vampires (1.47 R, 4.45).
- Vaunt: fine cheeses, Peppermort above all, eaten with cheap wine; its soldiers carry a slice of cheese inside their armour since one stopped an arrow (4.47, 5.00).
- Nonelmar: rich soil, pastures and fields; its greeting is a gauntleted fist knocked against another (4.47).
- First Landing: streets of enchanted stone that does not wear; harbour gates of green mithril alloy with the Five Families' crests; the Bell of First Landing, rung only for war or a Family head's death; griffins for hire, a racecourse; the Adventurer's Haven, the most famous inn in Izril, kept by an [Innkeeper] near Level 50 (1.55 R, 2.09; wiki).
- At the Reinhart estate the gate opens only to a hand laid on its gem, and inside the snow stops at the threshold over grass (4.26 M).
- The Veltras lands run down Izril's western flank from the Vale Forest to the coast called Izril's Tail, forested and partly unsettled, rained on hard off the High Passes, with booming cities in the north; their seat is a keep more than a mansion (6.45 E).

## Manners and customs
- The nobility did without kings; their ancestors fled Terandria's (5.11 E).
- Oaths are sworn on truth stones, in courts and in business (1.18, 1.19 R, 3.37). "Miss" is the polite address (2.18). Rose Knights make a man swear by the Sacrifice of Roses (6.26).
- Nobles speak a code of flowers; a black rose marks its receiver a coward, and sending one is cause for feud (6.25, 6.26; Interlude – Talia).
- A northern [Lady] shapes her domain in her own image; Izril has no royalty but an [Emperor] (Interlude – Talia).
- Izril's knightly orders are few and weaker than Terandria's, though they train special knight classes; outside them [Knight] is only a class (6.25, 6.60).
- Nobles employ private [Messengers]; Runners are cheaper than a horse express, and Couriers outrun horses (6.27 M).
- The northern cities tolerate organised crime bound by Rogue's Law and blood promises (6.42 E). Roads in Izril are mostly dirt (Interlude – Talia).
- Drakes are disliked ("there's history"); Gnolls and Antinium are rare and met with hostility (3.15, 3.41, 5.45).
- Northern villagers also count years After Flos (3.00 E).
- Street celebrations broke out when the Necromancer was thought killed (4.47).
- Old houses were broken by the Antinium Wars: the Valerunds lost their lord in the first and the rest of the family in the second (5.11 E).


===== FILE: texture/invrisil.md =====
# The Wandering Inn — texture: Invrisil
type: universe | src: canon | last: s0000 | tags: texture, invrisil, city-of-adventurers, human-north, izril, magnolia-reinhart, street-food, markets, guilds, inns, theatre, gangs, cloth-district, watch, weather

Invrisil, the City of Adventurers, is the nearest thing in this world to a modern metropolis: buildings taller than stone should stand, painted roofs and murals, glowing orbs in every street, traffic kept to its lanes and a crowd that shoulders aside anyone walking slowly. It smells of street food, and every block has an adventurer on it, active or retired. Lady Magnolia Reinhart's estate stands outside the walls; she owns part of the city, the land around was Reinhart land, and the whole city knows whose word it would obey if she cared to give it. It is one of the largest cities on the continent, ten to twenty times the size of Liscor (7.15 R, 7.20).

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/celum-and-the-human-north.md, texture/reizmelt-walta-and-the-northern-towns.md, texture/humans-of-izril.md, texture/adventurers-and-runners.md.

## Food and drink
- Street food in cheap ceramic bowls, a deposit paid back when the bowl is returned (3.35, 3.37).
- The air smells of goat, beef, rat, thyme, rosemary and spices with no Earth names (3.36).
- A Gnollish lunch of marinated beef and vegetables in spicy sauce (3.37).
- Terandrian ice cream, a new treat, on little gold sampling plates (3.35).
- Peppermort cheese up to 8 silver a pound before spring (4.47).
- Drake-style meat kebabs sold in the streets (3.35).
- Frothy fruit drinks served to customers of rank (3.37).
- Drake goods for Drake and Lizardfolk customers: scale balm 11 silver a tin, palettes of scale paint; a perfume 2 gold (6.63 P).
- The Runners' Guild serves cheese and crackers to waiting clients (3.40).

## Streets and buildings
- Buildings held up past their natural height by enchanted walls; roofs painted in every colour; the richest fronts paid to [Painters] and [Muralists], one relief of a Troll fight running across three buildings (3.35).
- Crystal orbs glow everywhere, even by day, some slowly shifting colour (3.35).
- Wagons and carriages have their own way, walkers keep to the sidewalks, and a [Guardswoman] directs traffic in the road (3.35).
- An upscale district of homes that double as workplaces behind painted facades; an [Enchanter]'s house of grey granite, built to contain magic leakage, with a talking lion knocker (3.36).
- The walls guard only the inner city, ten feet high, unenchanted and always being extended; suburbs lie outside (5.02, 7.15 R, 7.51). Near a million people with the outskirts (3.35).
- Built on a ley line; Magnolia kept intensive spellwork in the city regulated (7.51).
- The Cloth District, home to Stitch-folk: Satin's Way, the renamed street of Seatale's Tavern, which closed more than twenty years ago; the Silken Touch; Cedava's salon (7.15 R, 7.20, 7.50).

## Trades and markets
- Monster parts, rare gems, artifacts and magic items, trained Shield Spiders, Balerosian goods, mercenaries, and fake Everburning Flames for the gullible (3.01 E, 3.35; wiki).
- Outside Wistram, the best city for identifying or repairing an artifact (3.09).
- The Merchant's Guild: gold paint, ornate double doors, brass scales, abacuses, counters for exchange and loans, private rooms that can be overheard, truth stones for large transactions (3.35, 3.37).
- The Mage's Guild logs sender and addressee of every [Message], its receptionists overworked; message-[Mages] work there (3.36, 7.15 R).
- The Runners' Guild is the largest on the continent, light blue with three sets of doors, over a hundred Runners inside at once (3.35, 3.40).
- Adventurer's Guild registration two silver for a name in the book and a Bronze token (wiki). Adventurers must dispose of the monsters they kill or pay the city a fee (7.15 R).
- Flame mages hire out to clear snowbound roads (4.20 E).

## Inns
- The Crag Pig: crowded, grubby and warm under a huge Crag Pig skull with branching tusks, a big fire, two servers, a scarred owner who fawns on the well-dressed (3.40).
- Landlocked Cove, kept by a former [Sailor]; the Players' Retreat (an inn where the door from Liscor opens); Seatale's Tavern; the Djinni's Spoon and The Adventurer's Waystation for food (6.63 P, 7.20, 7.56; wiki).
- Several of its [Innkeepers] are past Level 30 (6.63 P).

## Arts and theatre
- Its arts are second only to First Landing's, encouraged by Lady Reinhart; a Level 40 [Troubadour] plays there (6.63 P).
- Plays came in 5621: a warehouse on Sedia Street rented as a theatre, tickets 6 copper and fancy seats 2 silver, a restaurant selling food at the show for 40% of the profit, a [Promoter] crying up one troupe and running down a rival; there is no Actor's Guild, though other guilds blacklist members who steal inventions (6.63 P).
- The Season's Theatre, home by Month 6 of 5621 to the Players of Celum's second and third companies; its Solstice Booth (7.51, 7.56; wiki).

## Pastimes
- Igil's menagerie, which shows a Griffin and, in Month 6, captive Goblins, eighteen of whom broke out and fought through the streets (7.20, 7.43 G).

## People and manners
- Humans are most of the crowd, with Drakes, Gnolls, Minotaurs and Stitch-folk picking at each other's threads; it reminds Earthers of New York (3.35, 3.36).
- Nobody stops to chat on the pavement; slow walkers get shouldered or glared at (3.35).
- Older men and women walk like veterans; some of them are the Watch, which takes the adventurer's side in a quarrel (3.35).
- In a shaded plaza with benches under the trees, teams set up and perform for contracts while their criers shout their kill counts (3.36).
- Gate guards check everyone with truth stones, Runners and carriages included, except Lady Reinhart's pink carriage (3.14, 3.35, 6.63 P).
- An elected [Mayor] administers; the guilds and nobles squabble over everything (3.37; wiki). The city and its demesne are Magnolia Reinhart's own holdings; she leaves it to itself in name and takes some taxes (6.27 M, 6.63 P).
- It is the last great city on the road south (6.63 P).
- Goblins call it the Origin of Seeking Death (wiki).

## Hazards and weather
- Purses vanish in crowds; gangs raid inns; the Brotherhood of Serendipitous Meetings works the streets (3.36, 3.41; wiki).
- Street gangs come in kinds: flash gangs that hit and run, builders that protect clients as the Brothers do, rats that go unnoticed, and viners as big as the Watch, like the Sisters (6.63 P).
- The Watch patrols; after a Flesh Giant attacked the city in Month 5 the [Mayor] restricted travel and set a night curfew; four blasts of a Watch Captain's horn call the city to arms (7.15 R, 7.20, 7.58).
- On 6-23 the Guild of Assassins was fought through the streets and driven out, with the Brothers, Antinium and Pallassian soldiers in the fight; a [Cobbler]'s shop hides a secret tunnel (7.58).
- Blizzards shut every road for days and strand parties at their inns (3.40).
- The air in winter smells of damp wool and stone (3.36).


===== FILE: texture/khelt.md =====
# The Wandering Inn — texture: Khelt
type: universe | src: canon | last: s0000 | tags: texture, khelt, koirezune, chandrar, necrocracy, undead, skeletons, palace, food, water, customs, revenants, sand-at-sea, war

Khelt, west of Reim, is ruled by its undead king and worked by its dead. Its living citizens are fed and housed free, they serve four days in seven, and they may leave but never come back; strangers seldom enter at all. The land is green, the towns immaculate, and the capital has no walls worth the name, because no one takes Khelt on its own ground.

Companions: texture/chandrar.md, texture/chandrar-nations.md.

## The land and its people
- A necrocracy west of Reim: green forested land, immaculate stone towns and paved roads, playgrounds, well-fed even plump citizens in fine clothes; skeletons farm its reddish wheat, build, carry and drive free carriages, and guard the borders, and the dead buried everywhere rise to guard the living (6.54 K, 6.55 K).
- Citizens are housed and fed free and work four days of seven in rotating service; there are no slaves; children are born only by the ruler's blessing; an adult may leave with coin but never return (6.55 K).
- Outsiders are barred, some years under a hundred visitors, some under ten; a few [Scholars], [Mages] and half-Elves may stay once the ruler judges them worthy (6.55 K).
- It is known for [Historians] and art it rarely sells; it keeps underground reservoirs for a year or a decade, gems called Oasis Tears that make a few barrels an hour, and pays [Mages] for seawater and rain (6.55 K).
- Undead labour is cheaper than Golems or summons but needs mana and may slip control (6.62 L).
- Koirezune, the capital, has no fortifications but walls of sand; an avenue of royal statues, eighteen predecessors at the gates; glass windows and murals, a rooftop mosaic of a leaping four-flippered whale, a glass bell, a street told in pictures with a Dragon in it, a circular house, a house of living wood (6.54 K, 6.55 K).
- The palace: black stone halls, an endless rug by a Level 40 [Weaver], alcoves glowing through coloured glass, a pearl-like throne that casts ghostly echoes, lavatories with running water, and no people but citizens summoned to serve (6.55 K).
- Its table: roasted lemon eels, white grape juice, glossberries with nali powder on crushed ice, Traveler's Pie, the drink called Ghost's Tears; cocoa beans lie in its stores though no one makes chocolate; few dishes please the undead (6.55 K).
- Its ruler is addressed as Eternal Majesty; no one insults his looks or Khelt (6.54 K, 6.55 K).


## Daily life, as seen in 5621
- Food, housing, water, light and basic furniture are free; luxuries such as wine, bourbon and Firebreath Whiskey are paid for. There are no work laws and discrimination is illegal; many citizens are heavy; chess, football, baseball and tennis are popular; about two hundred half-Elves live there (Interlude – The Revenant and the Naga, 8.78 F).
- Koirezune, named by Khelta for the small town she grew up in, has no coin: decorative rings pass as a fad currency; art paving stones, some carved with poems; free food every week; a craze for non-lethal duels; one town where public nudity is allowed (8.78 F).
- The palace: long steps down to the city; the Skyceiling showing the sky above; a dining room with a throne; a jade hallway, portrait galleries and the hall of eighteen statues; Contemplation Walkways and Mosk Plaza; frosted Everice freezer rooms in an old wing; armouries and a treasury holding Serept's Diamond Swords; the Apothricarium, a stasis-sealed potion vault over a thousand paces of shelves, mostly empty; a crypt with the Revenants' five tombs (Interlude – The Revenant and the Naga, 8.32, 8.38 H).
- Undead risen on Khelt's soil are stronger and keep skill; its ruler's power fades with distance from it, and even the King of Destruction feared to invade (Interlude – The Revenant and the Naga).
- Only five of nineteen rulers left Revenant champions sworn to wake in Khelt's darkest hour: His-Xe's Salui, the Vizir Hecrelunn, Serept's half-Giants, Emrist's Scourgeriders and Dolenm's warship Sand at Sea; waking them takes the two-day Rite of the Revenant, unused for six generations before 5621-7-20 (8.32, 8.78 F).

## Khelt at war
- Its living soldiers are fewer than a thousand, each carrying three to six artifacts; the borders close in war (8.26 FK).
- Under the sand lie legions in gold armour, bone giants of half-Giant ancestors that throw exploding javelins, undead that sprint for hours, four Jaws of Zeikhal, the undead Giant Zirconia, a bone shrine whose aura hides and hastens, and the Arrows of Razzimir; a Dragonward Bell rings for the gravest danger (8.08 J, 8.78 F).
- Sand at Sea, an armada of one: a bone-decked former pirate ship that sails in the eye of a sandstorm behind a magic shield (8.81).
- Fetohep marches to a live war-dance parade broadcast on six networks; he banned Khelt from hiring the Four Winds of Teral for four thousand years after they shipped crusaders against it (8.26 FK).


===== FILE: texture/liscor-new-districts.md =====
# The Wandering Inn — texture: Liscor's new districts
type: universe | src: canon | last: s0000 | tags: texture, liscor, expansion, building, humans, antinium, architect, roads, summer-5621

In the summer of 5621 Liscor is a building site. Antinium Workers raise a new district past the west gate, Humans from Esthelm and the north fill cheap new apartments, and the Lamia [Architect] Hexel Quithail draws a city three times the size. The old streets are in texture/liscor.md.

## Building
- A new district past the west gate makes Liscor a third larger: Antinium Workers lay foundations and clean sewers and put up worker apartments; homes first; the Council auctioned lots at the Mason's Guild to private buyers, who hire their own [Builders] but follow the [Architect]'s plan and street and sewer layout; by 6-16 every plot is sold. A temporary Antinium wall, fifteen feet and patrolled, stands until the real one is done by next spring; helmets are required on site (7.00; Interlude – Burning Alcohol; 7.51).
- Paid for by the army's remittances, city revenue, Antinium gold and Walled City gold (7.00).
- Hexel Quithail's larger plan: raised second-level streets and aerial walkways, fifty-foot sloped walls, growth west and south to triple capacity, and a lake three times as deep as the city is tall, fed by Floodplain groundwater, for fish, water and flooding the Hive; the wall is to be enchanted by spring (7.23 LM).

## Living there
- Humans, Esthelm's among them, move in for low rents; landlords cater poorly for them, and children of the different peoples fight; population up a tenth or two by 6-15 (7.04, 7.06, 7.50; Interlude – Chocolate Gold).
- New parks with safety magic and a Watch guard; clean sewers; few horses; a public bathhouse with private baths; a [Carers] room in City Hall (7.06; Interlude – Chocolate Gold; 7.51).
- The Adventurer's Guild has moved; the inn's door now stands beside it on the Mage's Guild street (7.04).
- The road round the Bloodfields to Hectval, finished in Month 6, makes the trip short; for centuries Liscor's southern trade came only in winter and late fall. The Floodplains near the city are flattened for a football pitch and look terraformed (7.27, 7.37, 7.52, 7.61).
- No more than thirty Antinium Soldiers serve in the Watch (7.51).


===== FILE: texture/liscor-seasons-and-customs.md =====
# The Wandering Inn — texture: Liscor's seasons and customs
type: universe | src: canon | last: s0000 | tags: texture, liscor, drakes, gnolls, weather, winter, solstice, flood, spring, sounds, customs, mourning, funerals

Liscor's year swings between two extremes: a winter that arrives in one storm off the mountains and a spring that drowns the valley halfway up the walls. Between them the city keeps Drake customs with Gnoll habits woven through, stares at Humans, and buries or burns its dead so that nothing rises.

Companions: texture/liscor.md, texture/liscor-streets-and-law.md, texture/the-floodplains-and-the-road.md, texture/the-fae.md.

## Weather and seasons
- Winter falls at once as a storm out of the High Passes with the Frost Faeries, snow waist-deep; roads kept clear by magic and traffic; children sled a hill outside the walls (2.05, 2.42).
- Spring: two months of rain make the plain a lake halfway up the walls; slab gates sealed; boats off the battlements, rope bridges between hills for hire, fishing from the walls, everyone a [Fisher]; flood curfew after dark for anyone without ten levels in a fighting class; complaining about rain, sewers, Quillfish and the fish the flood brings is near custom (5.03, 5.12, 5.14, 5.24 L, 5.38, 6.32).
- The Winter Solstice, 14-32, the longest night, marks winter two-thirds spent. Old lore holds that spirits and magic walk among the living that day, so one enters nowhere uninvited, asks no favours, makes no bargains or promises, tells no lies and refuses no gift freely given; in the deep dark spells fail and only fire holds (Interlude – Winter Solstice). Liscor keeps it half in earnest: shops shut at dusk, households bank their hearths to burn till dawn and trade small gifts, the Watch lights braziers all along the walls, and nobody goes out on the plain that night.
- After the water drains the plain is mud, and the Watch and army go out each spring to cull the Shield Spider nests (6.02, 6.30).

## Sounds and smells
- Flies on meat stalls (1.12); Gnoll howling allowed only at the full moon, though a howl can carry news across the city in minutes (1.21, 3.32).
- Bronze alarm bells on the walls, the only bells the law allows; 168 steps up to the battlements (5.13).

## Customs
- Some shops refuse Humans or price them double; one Human to about four hundred others before the dungeon drew adventurers (1.12, 1.37, 5.16 S).
- No nobility of its own; called the lynchpin between north and south (5.17 S, 6.30).
- Orphans in the city tend to vanish or be passed from house to house (Interlude – Rufelt).
- Mourning: black banners at half-mast, blue flowers on doors (5.00). The buried go into the ground in pieces so they cannot rise (1.15). Adventurers burn in white oiled shrouds (4.31).
- A public funeral: bells from every wall twenty minutes before; the casket on a pyre of Pallass timber with alchemical accelerant, lit by officers and kin; ashes sent to the home city (5.17 S).


===== FILE: texture/liscor-streets-and-law.md =====
# The Wandering Inn — texture: Liscor's streets, trade and law
type: universe | src: canon | last: s0000 | tags: texture, liscor, drakes, gnolls, streets, trade, rent, council, election, watch, law

Liscor is not a rich city. It lives on what its army earns abroad as mercenaries, imports most of what it uses, and sells produce, hunting and the fish the spring flood brings. Its walls cannot grow fast enough, so rents climb every year; its Watch is strict and its law Drake law, fines for small things and exile for large. In spring 5621 it elected its Council for the first time.

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/liscor.md (food, inns, baths, pastimes), texture/liscor-seasons-and-customs.md, texture/drakes.md, texture/gnolls.md, texture/the-floodplains-and-the-road.md.

## Streets and districts
- Stone streets set in cement, rounded worn cobbles some of them loose, with sidewalks and sewer grates; wooden houses of two to four storeys with rounded sloping or open roofs; ramps where a Human city has stairs (1.11, 1.12, 1.18, 2.41, 6.31).
- Four gates of solid metal against the flood, the western least used (Interlude – Numbtongue Pt. 1).
- Market Street, a pickpocket's beat; Trader's End, a cul-de-sac in the north near the gates where caravans park for the day and sell exotics, books and magic items rather than bulk goods, with a dear upper end, a budget end for small [Traders], spice smells and tables for drinking with clients, busiest in spring with Human merchants (6.17 S, 6.57, 6.61 L; Interlude – Embria).
- Silvershine Street in the north-west, where [Merchants] live; Welcaissel Street in the poorest district, rooms 6 silver 5 copper a month; Greas street in the south-east, older buildings abandoned and slumlike; Scaithi Walk, its sewers eroding; Dragondance Plaza for speeches (6.29, 6.31, 6.49, 6.61 L).
- An enchanted indoor park laid down by Wistram mages; climbing and flat playgrounds (6.32, 6.61 L).

## Trade and money
- Stalls are identical wooden frames under stitched canvas roofs, price lists on paper in Drake script (1.12, 1.18). Street cooking is free until profit passes 4 gold, then 5 silver (2.13).
- The city's budget comes mostly from its army; it exports produce and the vast spring catch of fish, dried and given as gifts; a hundred or two [Hunters] take Razorbeaks, birds and Corusdeer and leave the Rock Crabs; there is mining at the foot of the High Passes; land trade south runs only in late autumn and winter (6.17 S, 6.49, 6.56, 6.57).
- Artisans sell through [Shopkeepers] and bulk warehouses, not in person (6.17 S).
- Wood imported and hoarded through winter and spring, very dear in the cold (2.42, 3.39, 5.17 S).
- Pallassian steel arms half the Watch; only one or two low-level [Alchemists]; high-grade potions come from Pallass only once the Bloodfields freeze (1.06, 5.02).
- Mage's Guild under a crystal-ball-and-wand sign: prices posted, payment first, extra for speed, no parcels; a [Message] costs a few silver for text and gold for images, priced by the word; news sheets of confirmed reports 9 copper on your own parchment, an unverified addendum 1 silver 2 copper; cheap letters go by chains of travellers (1.11, 1.38, 3.38, 6.34 E, 6.52 K).
- A scribe copies a magazine for 9 to 12 silver a copy, 16 for exclusive rights; the Mage's Guild cannot copy pictures without a sketching spell (6.11).
- Shops: a Gnoll bowyer, Gnoll butchers, a Drake [Tailor], a Gnoll dealer in rare plants, a children's shop of hand-made balls, five pet shops, a bridge-builder; a hammer costs a silver or two (1.09, 2.11, 5.33 B, 5.45, 5.49, Interlude – Krshia).
- The Merchant's Guild ignores street vendors and holds deposits for a fee; the Baker's, Butcher's, Carpenter's, Cleaner's, Cobbler's, Driver's, Jeweler's, Mason's and Rancher's Guilds keep their trades (5.26 L, 6.17 S; wiki).
- Water from wells, fetched daily by all but the rich; no hospital, the Guild and Watch keep sickbeds and others hire [Healers] (2.09, Interlude – Krshia).

## Rent
- Fewer than a hundred thousand fit inside walls enlarged only twice in their history; with the city full, rents doubled in parts, one old tenant's nearly tripling in two years and another's rising four copper in a week (6.08, 6.28, 6.30).
- The elected Council of 5621-4 capped rent at 2 silver a month in poor districts and 1 gold at most, taxed [Landlords] harder and levied 2 silver on every Shield Spider corpse (6.49).

## Council and election
- The Council was all Drakes, choosing its own members every few years, usually in spring (6.17 S).
- The first election, 5621-4-10: a popular vote, not by district; each voter questioned under a truth spell in a booth the Watch guards (Interlude – Rufelt, 6.49). Posters went up: "Jobs for Liscor. Build your city with your own claws/paws!" (6.30). Gnoll districts backed Gnoll candidates; Servail Street alone held some four hundred Drake voters (Interlude – Rufelt).

## Watch and law
- Drake law: small offences are paid off in fines of triple damages, "two eyes and a tail for an eye"; graver ones mean exile, sometimes the loss of a hand or tail; an exile who returns is put to death; Liscor has no [Executioner] and executes swiftly when it must, the Watch Captain holding jurisdiction over prisoners (6.08, 6.32; Interlude – Two Rats).
- Refusing the Watch is a felony; weapons may not be openly displayed; a Guard arrests on her own judgment; truth stones and truth spells settle disputes (6.19 H, 6.61 L).
- Duels are legal, old but traditional; illusions in public are allowed unless unduly disruptive; nearly anything smoked counts as a narcotic, and cloudleaf is illegal in most Drake cities (6.57, 6.59).
- On the walls at least forty Watch, ten a side, and a pair of Senior Guardsmen; a bell sends citizens indoors; the walls carry bombardment spells fired by command scroll, are inspected yearly by Wistram, and a [Geomancer] probes beneath them for tunnels; alarms are graded, the third sent to nearby cities (6.08, 6.30, 6.58, 6.65). "Trouble by the brewery" is a Watch code, the city having no brewery (6.30).
- Gates shut at sundown; anyone may enter, only those with criminal records unwelcome; fines clear minor records (1.06, 1.11, 2.23).
- Goods used in the city's defence are repaid at market price on a receipt signed under truth spell (5.12).


===== FILE: texture/liscor.md =====
# The Wandering Inn — texture: Liscor
type: universe | src: canon | last: s0000 | tags: texture, liscor, drakes, gnolls, humans, antinium, market-street, inns, taverns, food, drink, prices, bathhouses, pastimes, expansion, hectval

Liscor is a Drake city of under a hundred thousand packed inside forty-foot walls with no suburbs, the one safe gate between the Human north and the Drake south. Its days run on meat, trade and argument: Market Street opens at dawn, Gnolls trade news with every coin, the Watch keeps a crisp military order, and Humans are rare enough to be stared at. It eats meat, drinks imported spirits, bathes in public, and in spring 5621 learned fries, pizza and baseball from the inn on the hill. In the summer of 5621 it is growing fast, full of Humans and building sites (texture/liscor-new-districts.md), and from 6-27 at war with Hectval.

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/liscor-new-districts.md (the expansion of 5621), texture/liscor-streets-and-law.md (streets, trade, rent, Council, Watch), texture/liscor-seasons-and-customs.md (weather, flood, sounds, mourning), texture/drakes.md, texture/gnolls.md, texture/antinium.md, texture/the-floodplains-and-the-road.md.

## Food and prices
- Meal at an inn 2–5 copper (1.06); Erin Solstice's inn in 5620: pasta 3 copper a plate, blue juice 2 copper a glass, Acid Flies 1 silver a plate (1.22, 2.00). By spring 5621 it charged 6 copper a cup of blue juice, 8 with gin, 1 silver a slice of pizza, 4 silver a bowl of ice cream, 2 silver a plate of saffron rice, 8 silver a carrot cake and 4 more for frosting (6.28, 6.32, 6.56, 6.64).
- Meat above all: roast and fried slices, kebabs and skewers, Corusdeer (the local specialty), Fortress Beaver roast, herd animals from the upland villages, and in spring fish, Quillfish and Rock Crabs out of the flood; Drakes and Gnolls do badly on grain alone (2.13, 3.41, 4.09, 5.59, Interlude – Krshia).
- Market Street in winter: fried meat slices, kebabs and hot cider cooked on coal braziers set on iron poles (2.09, 2.13). Gnoll street food: meat slices wrapped in paper; salted fish as a snack (6.11, 6.57).
- Hamburgers, a fad from late 5620, up to 1 silver; vendors copied them within a day but not the mayonnaise or ketchup; stalls then competed with cheese, spice blends and a quadruple patty; meatball burgers and hot dogs followed (2.13, 2.16, 2.17, 5.06 M, 5.46). By spring 5621 taverns sold fries with ketchup, and mayonnaise was the recipe everyone wanted (6.29).
- A Gnoll [Baker] on Cherile Walk sells all-meat pizza of goat, Corusdeer and beef (6.32).
- Fried meat dumplings are a Drake favourite; Gnollish kebabs (3.42).
- Dried sausage, salty and gristly, the cheap staple of a pack (1.13). Watch mess: hard bread, cheese, grey meat strips at long wooden benches (1.12). An army officers' breakfast: pickled fish, roasted onions, greens, Gnollish sauce and biscuits (Interlude – Embria).
- Blue-leaved white roots at the stalls; imported tomatoes and overseas vegetables nobody likes; mint crackers, a traditional treat (1.12, 2.11; wiki).
- Quillfish quills 4 copper per 16; four copper buys a child a snack or two (Interlude – Krshia, 5.06 M).
- Sugar comes from Baleros and is dear, though falling in spring 5621; vanilla very dear; eggs cheap; fruit juice costs more than a keg of drink; lemonade dearer than cider, the lemons Oteslian (2.09, 6.08, 6.30). Food is dear in winter, flood and siege, Krshia's prices up by half in early winter (2.13, 5.03, 5.36, 5.60).
- Corusdeer horn 12 silver, double in shortage; it burns hot and long as fuel for smiths and cooks, and horn soup keeps the body warm (2.47).
- Honey sells by the jar the day it appears; Drakes buy honey water (3.23 L). It stopped being cheap once the Ashfire Bee hive near the city was destroyed in 5621 (6.50 I). A patrol's treat: walnuts and honey (Interlude – Krshia).
- Wines on sale: Walesian Red from the north, and the wine of Sasil, a Drake village south of the Bloodfields (5.07).
- Few cats: Gnolls dislike them, and hungry winters ate them (Interlude – Krshia).

## Potions and goods
- Octavia's cheapest healing potion sells at Krshia's stall for 11 silver 4 copper, and a family buys about one a year; a stamina potion 12 silver; a tonic about 4 silver (6.03, 6.17 S, 6.62 L).
- A bag of holding 660 gold; a small vault 800 gold, a safe one 2,000–4,000 (6.17 S).

## Inns, drink and pastimes
- The Tailless Thief, Peslas's inn on the north side: the dearest in the city, Drake retirees and rich owners, all-female Drake barmaids, no Gnolls, bright lamps; it treats Drakes like royalty and others like dirt; a thick fruity spirit, crunchy meat pasties, fried eel in winter, Corusdeer ragù, steak, ssarish, sautéed shrimp, Drake spirits and a fine wine store (2.09, 4.09, 4.36 O, 6.48 T).
- Wishdrinks, the most popular and dearest tavern: young Drake and Gnoll [Hosts] and [Hostesses] who cook, play games, talk and dance; a dance floor, a public room and private dining rooms; a waiting list; too rich for a Watch Captain's pay (1.28 A, 6.17 S, 6.29, 6.57, 6.67).
- The Furry Wing, the Watch's tavern for its huge mugs (5.03); the Dancing Drake with its [Chef] Terres Hangclaw (2.31); the Firehearth Inn (6.17 S); Saucy's Bar, a dive (6.61 L); also Pawful of Cotton, The Drunken Gnoll and the Corused Steer (wiki).
- An ordinary tavern by the Hive: Dwarven brandy on tap, mulled wine, nuts, Gnoll silkap, fries with ketchup (6.29).
- A Gnoll tavern with Gnoll cooks: bloody mutton, breaded fish, boiled beef in broth, mild drinks; friends bet a few copper on each other's love lives (Interlude – Mating Rituals Pt. 1).
- Liscor has no brewery: alcohol is imported, spirits preferred, beer unpopular (6.30). Cheap tavern ale is watery; a small inn buys ale by the keg (1.50, 2.31). Drakes drink fiery spirits; the Gnolls' drink is smooth but very strong (6.68).
- Most city [Cooks] and [Innkeepers] have [Basic Cooking]; [Advanced Cooking] is rarer; [Expert Cooking] comes around Level 30–40 and serves nobles in the Walled Cities (2.41).
- Parties at Levels 10, 20 and 30; an [Innkeeper] past Level 30 throws one when he levels (2.41, 3.23 L). Thunderhammer by the shot and limbo under a sword (4.10).
- No tipping; service is priced in; [Barmaids] live on wages, offered 1 silver 6 copper an hour, temporary help 1 silver 2 copper (4.12, 5.24 L, 6.64).
- Old Drakes outside taverns dice and back favourite Painted Soldiers by their paint (4.13 L). Watch officers bet five silver a side on a street spectacle (6.08).
- Stonesong Boulevard is where aspiring [Singers] and [Bards] play (6.32). Plays at the inn draw Liscor and Pallass alike (6.30, 6.57).
- Baseball came in spring 5621: a diamond about a thousand feet across outside the southern gate, team sign-ups taken by Olesm Swifttail (6.67).

## Bathing
- Bathhouse 5 copper, Gnolls 10 for the fur; orange soap and lemon toothpaste for sale; Roman-like halls of rough stone, split by sex, hot pools, purification spells, private pools to rent; Drakes and Gnolls usually bathe apart; called the best baths in a hundred miles (1.18, 1.22, 4.24, 6.02, 6.32).
- Public washrooms marked by a straight tail for males and a curly one for females, with plumbing and soap (1.37).


===== FILE: texture/meeting-of-tribes.md =====
# The Wandering Inn — texture: the Meeting of Tribes
type: universe | src: canon | last: s0000 | tags: texture, gnolls, meeting-of-tribes, great-plains, tribes, chieftains, shamans, plains-eye, silverfang, ekhtouch, gaarh-marsh, azmuzarre, steelfur, weatherfur, food, games, customs, 5621

Every twenty years the Gnoll tribes of Izril meet on the Great Plains. The gathering of 5621 opened on the Summer Solstice, 6-32, near a river in the Plains' centre on Az'muzarre's land, and drew tribes by the hundred thousand: a tent city miles across, with no signs, where Gnolls find their way by scent. It ended on 5621-8-23 in civil war and a battle with the Walled Cities.

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/gnolls.md, texture/the-walled-cities.md.

## The camp
- Each tribe holds its own ground, divided from the next by neutral ground for smiths, stalls, games and communal eating, with benches put in; the best ground lies near the river and the centre, and late arrivals take the outer rim. Tribes mark their borders with incense (Silverfang: spice and silver) (8.02).
- The inner camp is for Gnolls only, behind Plain's Eye checkpoints; Humans, Drakes and other traders keep to the outer areas. Az'muzarre, the host tribe, patrols the grounds (8.02).
- Tribes wall their camps with hide; Silverfang's is eight feet and enchanted, its yurts guarded by Weatherfur and Ekhtouch warriors. Ekhtouch moved from the centre to sit beside Silverfang (8.31, 8.49 M, Interlude – Satar).
- A Chieftain's tent: Akrisa's is a dome built with bags of holding, bigger than three city apartments, its walls insulated with mud blankets, cloth rooms inside for the family, and three [Shaman] marks against insects, against prying and for cooling (8.02).
- The Meeting of Chieftains sits in the largest domed tent (Interlude – Satar).
- The Great Plains themselves are flat and undefended; the water-line, as far as a [Shaman] can call river water, is an old border no Drake army may cross (8.52 MN).

## Food and prices
- Meat sticks for a few coppers; popcorn with beef-powder flavouring; roasted rat on sticks, minced pies; cookies at a gold a basket, about thirty times Liscor's price (8.02, 8.10).
- Silkap on flatbread; Velrusk Claw, a savoury purple mead, about a silver a cup; dough-fried meatballs; sevi-crumbs, a sweet flatbread bar with fruit and honey; fruit is a delicacy, bought from Oteslia; stalls sell grilled lobster and gelato; Yth Rethang's hunters fed the Meeting free (8.02, 8.42, 8.49 M, 8.52 MN, 8.65).
- A sketch costs three coppers; a printed copy of a story eight coppers; a magic quill four gold nine silver (8.49 M, Interlude – Satar).

## Pastimes
- Races on the south side, an obstacle course with animated totems, bola tosses, string pulls, Creler Escape, footraces and horse-race betting, a fishing pond, apprentice fairs, song nights, performers' tents and a merchants' block; Free Retelling platforms where anyone may tell a story (8.10, 8.30, Interlude – Satar).
- Baseball and football came from Liscor with its acid jars, matches, popcorn and cakes; Ekhtouch doubled its pitch for Skill play; free-drink tents; Woven Bladegrass ran a sparring tournament for an enchanted weapon (8.02, 8.31).
- Banquets of eighty tribes round a central bonfire (8.10).

## Customs
- Each tribe brings a gift shared by all, and its standing rises or falls by its conduct; business at the Meeting is alliances, marriages, children agreements, headhunting and the buying of arms and artifacts (8.02).
- A debate is won by persuading those listening, whether or not the other side concedes (8.02).
- Plains Gnolls wear little, breast bands and loincloths, dye their fur and mock City Gnolls in suits; they sniff each other in greeting; to keep a secret they dig a hole and cast [Silence] (8.02).
- The Meeting of Chieftains: the host tribe and the eldest [Shaman] convene it; up to three come from each tribe, only Chieftains vote, by standing; sessions run eight hours; a tribe stands to claim first speech and shows its gift with its case (8.42).
- Plain's Eye trains the [Shamans] of Gnollkind, frightens children with Doombringer rituals, keeps the records of dead tribes, leads effigy burnings, and fields Doomslayers in glowing paint who hunt white Gnolls (8.42, Interlude – Satar).

## The great tribes as they appear
- Plain's Eye: the largest, hundreds of thousands in many clans, nearly a thousand children at the Meeting; [Shamanic Warriors] who turn transparent and scentless (8.30, 8.42).
- Az'muzarre: small and deadly, Roc riders, [Relicbearers] with Dragonbone weapons from Muzarre the Dragonlord of Gems (8.30, 8.84).
- Gaarh Marsh: a bog camp full of animal companions, guarded by Khoteizetrough, a hill-sized talking Earth Elemental; its Great Shaman is the oldest and most beloved (8.30, 8.66, 8.79).
- Silverfang: rich traders of old silver mines; silver-dust markings said to ward off ghosts; a long warbling howl (8.02).
- Ekhtouch: a few hundred Gnolls bred by arranged pairings to eight feet, haughty, trialled by Manticore fights and day-long climbs; they play word-games called Triumphs (8.49 M, Interlude – Satar).
- Steelfur: metal-hard fur from their Chieftain's Skill, woven into steelcloth; Weatherfur: brightly dyed, leaders and rain-callers; Wild Wastes: [Berserkers] with white cheek stripes whose sixteen-year-olds fight an angry cow bare-pawed; Woven Bladegrass: young, fast, at war with Drake cities (8.02, 8.49 M).


===== FILE: texture/oteslia.md =====
# The Wandering Inn — texture: Oteslia
type: universe | src: canon | last: s0000 | tags: texture, oteslia, walled-cities, drakes, gnolls, great-tree, druids, treewatch, pegasi, gardens, food, drink, ballrooms, gangs, turnscales, siege

Oteslia, the City of Growth, is the softest of the Walled Cities and can feed all six. Millions live under a tree so vast its leaves need work crews, behind vine-covered walls ringed by a deep lake. Its [Druids] answer to no one, its Watch rides Pegasi, and in summer 5621 Zeres besieged it.

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/the-walled-cities.md, texture/drakes.md.

## The city
- The great tree shades the whole city; a hidden warded chamber lies in its roots. Walls are covered in vines; a deep lake surrounds them for defence and water, crossed at four gates by floating bridges that can be sunk (8.07 L, 8.21 L).
- On the lake float raft-gardens, fisheries and rice paddies that grow Izril's rice. The city climbs in terraces, with slopes and handrails, over a million garden plots, and poorer warrens below; Aqua Bulls haul produce through the streets (8.07 L, 8.55 L).
- Animals everywhere, birds and monkeys; awnings and "splatter shields" guard the streets from Pegasus droppings; moonwater clocks keep time (8.07 L, 8.39).
- The least warlike Walled City with Fissival; the largest Gnoll population of the six, and many Garuda, Humans, Selphids and half-Elves (8.07 L, 8.21 L).
- Horticulturalist's Way, a business street of [Scholars], [Researchers] and herbalists beside indoor gardens; Leafhold, a big herb shop; the Root, where the young gather; the Canopies of Cloth boutique, selling enchanted Oteslian silk, including a "Grimalkin" line cut for bursting muscles; the Dragon's Horde, an upscale casino; a Carriage Driver's Guild (8.07 L, 8.44 O, 8.55 L).
- Pallass is four days off by enchanted carriage on the main roads (8.07 L).

## Food and drink
- Lighter on meat than other Drake food: the Oteslian Trench, a hollowed giant vegetable filled with sides and dip; giant apples; Oteslian rye; root-ale; famed brewers with some two hundred beers; claw snacks of layered bites, wraps, Sage's Water; coffee, new to Izril in 5621, is sold there by Rickel (8.07 L, 8.39, 8.44 O, 8.55 L).
- Dreamleaf is grown and sold, and Selphid's Dust made, by the city's gangs (8.39, 8.55 L).

## Who keeps order
- The [Druids]: hundreds in an inner sanctum, some patrolling for cruelty to animals, growing food and tending beasts. Anyone may ask for an adjudication of [Druids] over plants or animals; their rulings are direct, sometimes violent, and hard even for the First Gardener to overturn. Their Circle votes and serves no city plan (8.07 L, 8.44 O).
- The Treewatch, Oteslia's watch and secret service; its Watch rides Pegasi, and service Pegasi pass even a siege line (8.07 L, 8.39, 8.44 O).
- The Wildfriend Scouts use birds as eyes (Interlude – Hectval Pt. 2).
- The Earthtenders, the biggest gang, under the Second Gardener, with four Faces, thousands of safehouses and "soil" as their word for income (8.45 O, 8.55 L).
- Turnscale bars run unprosecuted thanks to the [Druids], raid-free for a decade: the biggest, for some three hundred, has circular sofas, a magic curtain and a sealed smoking section, password "looking for a cow" (8.44 O).

## Society
- Ballrooms are public halls for rent, and invitations run in reverse; formal Drake dress trails featherweight cloth the length of the tail for both sexes; Oteslian dance copies Dragons, partners six feet apart, each with solo showpieces, the cloth never touching the floor (8.21 L, 8.45 O).
- A superior is never preceded by a subordinate (8.21 L).
- Oteslia and Manus have kept an unspoken truce for about a hundred years (8.21 L).

## The siege
- From 5621-7-16 Zeres's Admiralty army, with Liscor's army under contract, besieged and blockaded the city; City Runners and service Pegasi still passed, and Oteslians wrote letters to the besiegers. On 8-22 Cirediel showed himself an Earth Dragon before the council, the Great Tree budded at his call, and Oteslia sallied and broke the siege camp (8.27, 8.39, 8.79).


===== FILE: texture/pallass-floors-and-walls.md =====
# The Wandering Inn — texture: Pallass floors and walls
type: universe | src: canon | last: s0000 | tags: texture, pallass, walled-cities, drakes, floors, districts, watch, defences, cage-of-pallass, armies, garuda, dullahans, players-of-pallass, eyes-of-pallass

Pallass floor by floor, from the crowded bazaar at the bottom to the forges under the battlements, and the Watch, walls and armies that keep it: a city built to stop Dragons that still lost thousands to Frost Wyverns on 5621-5-14.

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/pallass.md, texture/pallass-food-and-drink.md, texture/the-walled-cities.md.

## The floors
- 1st and 2nd: the largest and busiest; the 1st holds the trading bazaar, where thieves work; lower floors keep the warehouse districts and the nightlife; the Watch garrisons the 2nd (7.02, 7.03, 7.17 S, 7.30).
- 3rd and 4th: poor residential; the prison is a fortress on the 3rd built against the wall, double-gated, with barred blocks and magical cells (7.02, 7.30).
- 5th: the Assembly of Crafts' senate chamber (7.04).
- 6th: wealthy; built up from the 5th's ceiling as an aerial maze the Garuda love. The rich live near the edges and higher, and wealth peaks here (7.03, 7.17 S, 7.30).
- 7th: bakeries and free samples (7.30).
- 8th: middle-class and second-newest, shaded by the 9th; its quiet east side holds a Watch House, the door to Liscor and, in a repurposed building beside it, the door checkpoint with gate, portcullis and [Guards] under Sergeant Kel; crowds gather at its scrying orbs (7.01, 7.02, Interlude – Chocolate Alchemy, 7.53, Interlude – Saliss the Adventurer).
- 9th, just under the battlements: the Blacksmith's and Alchemist's Quarters, forges running day and night, [Alchemists] who never sleep, Saliss's lab, harder to break into than Grimalkin's house; residents below use silencing spells (7.01, Interlude – Saliss the Adventurer).
- Nearly every floor has a Watch House except the 9th (7.02).

## The Watch and the walls
- Several Watch Captains on duty at once under a Watch Commander, none of them Garuda or Dullahan; Skill-subduing manacles (7.01, Interlude – Saliss the Adventurer).
- Built to stop Dragons: enchanted trebuchets throwing brass explosive orbs from miles off, long-range ballistae, [Longbow Snipers], wall spells fired by key scrolls (homing [Fireballs], lightning, conjured stones), shield spells, speaking stones, anti-scrying wards; it can detect teleportation. The [Cage of Pallass], a Tier 7 ward powered by the walls, costs a fortune in mana (7.02, 7.03, Interlude – Saliss the Adventurer).
- The city punishes false alarms (7.02).
- Its armies are mostly Drakes: the 1st stays home under the Dullahan General Duln; the 3rd, destroyed under Thrissiam Blackwing, is rebuilt as Blackwing's Gold under Shirka; the 4th under Edellein goes out for resources. After the attack the 1st and 4th formed weight-trained experimental regiments and the Dragonthrower Project was funded (7.02, 7.53, Interlude – The Hangover After).

## Summer 5621
- The Assembly of Crafts banned skateboards; no horizontal lift has been built yet; the Crafter's Theatre, the Noble's Fancy, a ritzy inn, and the Grand Library stand among the floors; the Players of Pallass, a new troupe founded by actors from Liscor with the Players of Celum's blessing, stage Elisial (Interlude – The Rower and the Bartender).
- The Eyes of Pallass, Chaldion's spies, trained by Grimalkin, rate threats by names from history (a "Galadz-threat") and send reports by Saliss's reagent scrolls (8.29, 8.39, 8.42).
- Pallass fields six armies, the 2nd reforming in 5621; it grants citizenship after thirteen years of army service and has laws against disgracing a flag (8.52 MN, Interlude – Hectval Pt. 2).
- Pallass stayed out of the Drakes' war on the Gnoll tribes; its gift to the Meeting of Tribes was a dozen caged Raskghar from Chaldion, High Command and the Assembly of Crafts (8.30, 8.84).


===== FILE: texture/pallass-food-and-drink.md =====
# The Wandering Inn — texture: Pallass food and drink
type: universe | src: canon | last: s0000 | tags: texture, pallass, walled-cities, drakes, tails-and-scales, bars, food, drink, cocktails, ice, sugar

Pallass eats and drinks like a rich city with a long supply line: meat from great preserved storehouses, sugar and chocolate shipped from Baleros, ice dearer than sugar, and in the best bar in the city a wall of glowing liquids mixed into drinks that burn, float or vanish. New dishes travel up its floors fast, and it copies a good recipe within days.

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/pallass.md, texture/drakes.md, texture/liscor.md.

## Bars, kitchens and shops
- Tails and Scales on the 5th floor just off a main stairwell, called the best bar in the city, normally entered only as a regular's guest: the Gnoll [Bartender] Rufelt and his wife Lasica, a [Chef] above Level 40; over a hundred liquids to mix in glass-spigoted vessels, some glowing, one upside-down; an ice drawer, a freezing counter for slushies, a coal-fired hot-plate table; its patrons [Mages], [Scribes], [Weavers], [Potters], [Smiths], a [Cargomaster], Garuda [Aerial Dancers] (6.09, 6.10, 6.31; wiki).
- Its drinks: an ice-cold ale with a spinning blue layer; the Jungleblood Sunrise of Balerosian white wine, named for a flower that weeps nectar at dawn; Dwarfrain, a liquid that falls upward and tries to climb out of the throat, 8 gold a fluid ounce; flaming drinks; one that turns the glass invisible; a sweet pink drink laced with the relaxing venom of a hanging flesh-eater caterpillar, best with cheese; carrot juice with a shot of rum (6.10; Interlude – Rufelt).
- Lasica's cooking: maple-glazed breaded chicken with pork bits, mud bites of peanut butter and chocolate after a Balerosian idea, walnuts; dishes without meat too (6.09, 6.56).
- The Chaldion's Eye, the [Strategists'] drink: Firebreath Whiskey with an Ultasian bitter and lime over an eye-shaped ball of syrup-filled ice (wiki).
- The Noble's Fancy on the 2nd floor; the Wyvern Steakhouse of a Gnoll [Chef]; Wyvern meat is best fried thin and crisp (6.09, 6.32; wiki).
- Melinni's Meats on the warehouse 4th floor, a small shop on a huge storehouse kept at room temperature under double-warded preservation runes (6.09).
- Ice costs more than sugar; Baleros sends sugar and chocolate, cut off whenever the Drowned Folk raid or war closes the sea; pizza was unknown and ice cream thought a rare Terandrian dish until spring 5621, when Pallass began copying Erin Solstice's (6.10, 6.31, 6.32; Interlude – Numbtongue Pt. 2).
- In spring 5621 rations were tight and Pallass could feed no other city (6.10).
- After the Summer Solstice of 5621 Tails and Scales stood closed for over a month and nearly failed; refurbished, it serves a drink named after Chaldion, a strong spirit with a floating sour ice cube, in enchanted cups that cannot break; Rufelt and Lasica live above it (Interlude – The Rower and the Bartender, 8.27, 8.49 M).


===== FILE: texture/pallass.md =====
# The Wandering Inn — texture: Pallass
type: universe | src: canon | last: s0000 | tags: texture, pallass, walled-cities, drakes, garuda, dullahans, city-of-invention, floors, lifts, smiths, alchemists, bazaar, prices, pastimes, customs, weather

Pallass, the City of Invention, is a city of floors: long flat bands of streets built round the inside of four three-hundred-foot walls, nine of them, the highest the narrowest, joined by four grand staircases and fast mana-stone lifts, with over a million people inside. Of the six Walled Cities it is the one for spontaneity and change. Its people are loud about their mills, lifts and library, love a parade, and run everything by procedure; to other Drakes it is the city that answers every summons with "Standby". The days are sunny and windy when Liscor is grey, the ninth floor rings with forges day and night, and the nights fall dark and quiet (7.00, 7.01).

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/pallass-floors-and-walls.md, texture/pallass-food-and-drink.md, texture/the-walled-cities.md, texture/drakes.md.

## Look and materials
- Smooth cream-to-beige stone, tall old blocks of six storeys and more among newer houses of wood; streets of broad flat stones worn smooth; fresh air even on the lower floors (5.00, 5.01, 6.09, 6.31).
- The floors stack like an inverted pyramid and look across the open middle of the city at one another, a chest-high railing at every edge; at the bottom stands a building shaped like the tip of a fountain pen (5.01, 6.09, 7.01).
- Streets under the overhang of the floor above are lit by glass orbs on metal posts whose light is so like the sun's it fools a visitor, and by streetlamps (6.09, 7.17 S).
- A river is pumped from level to level by water wheels, conveyors and gears turning mana into force, feeding hanging gardens (5.01, 6.32, 7.01).
- Youths paint graffiti on the ceilings above, Dullahans and Garuda the most infamous; the Watch scrubs only the offensive tags (7.01).
- Flag of city, potion and hammer (5.01). Soldiers wear yellow, the Watch yellow and silver, with at least one Watch Captain to every floor (5.01, 5.17 S, 6.38, 7.01).
- Battlements broad enough for trebuchets and strollers; enchanted spyglasses rented there; the wind strong and cold even on a bright day (5.01).

## Getting about
- Four grand stairways run from bottom to top, the Northern among them, up on the right, down on the left, a central ramp some three hundred feet long flattening at each floor, with guardrails, where Runners race and slide; porters carry baskets between floors, and Garuda Street Runners jump between floors (5.01, 6.09, 7.01, 7.17 S, 7.38).
- Lifts: mana-stone cages worked by attendants with hand-levers or a conductor touching a red stone to the wall, often Drake teens or Gnolls, impatient with a Human who does not know her floor; they shoot up so fast old passengers keep to the stairs, a feather-fall enchantment for safety; cargo lifts carry horses, wagons and cattle; older cable and hand-cranked lifts creak floor by floor; the interlocking lift mechanisms are shown off in public (5.01, 6.09, 6.13 K, 6.31, 6.32, 6.50 I, 7.03, 7.19).
- Children work as Street Runners, carrying Watch messages for seals (7.02).
- It built the smock mill and tries wind-driven lifts; Garuda and winged Oldbloods, hundreds of whom train there, are the only fliers from its walls (5.01, 6.32, 7.03).
- Liscor lies about four hundred miles north (6.38, 6.56, 7.00).

## Food and drink
- Bars, kitchens and shops: texture/pallass-food-and-drink.md. Walk slowly past Tails and Scales when Lasica bakes and a new dish may come free (7.30).

## Trades and prices
- The bazaar on the 1st floor: hundreds of [Traders], thousands of gold a day; it sells fertility and contraceptive magic (Interlude – Rufelt, 6.32; wiki).
- The 9th floor: half of it rows of identical outdoor forges for rent, with cargo lifts for ore and Street Runners waiting for errands; few Gnoll smiths, for the fur; enchanted furnaces; an alchemists' street of coloured smoke and blown-out windows; dear residences beside them; finished goods sold on the 7th (6.09, 6.13 K, 6.31, 6.38).
- Pallassian steel, from High Passes ore, arms southern Izril and half of Liscor's Watch, second only to Deríthal-Vel's Dwarf-craft, though Dwarven steel holds much of its own market. Smiths' saying: criticise a master only if your tongue keeps up with their hammer (5.01, 5.02, 6.11, 7.01, 7.31).
- High-grade healing potions, emerald-green, shipped to Liscor only when the Bloodfields freeze (1.06; wiki).
- The Assembly of Crafts keeps an inventions registry and funds projects; its Alchemium Scholaris gives a rent-free lab and 3,200 gold a year on a four-year contract (Interlude – Chocolate Alchemy, 7.49).
- A lease for two 20 gold; a premises inspection for monsters or artifacts 6 gold (5.02).
- Goods from Human lands pay 6% on entry; siege engines are guarded secrets never sold to Humans (5.09 E, 5.21 E; wiki). Glossy black Bagrhaven feathers sell well (6.48 T).
- Visitors through Erin Solstice's door to Liscor were charged 5 gold each under wartime powers and admitted only by a daily approved list; Goblins are killed on entering (6.09, 6.32).
- Replays of famous battles sold for viewing (5.27). Two [Geomancers], usually booked out, take building work (wiki).

## Pastimes
- Five bathhouses holding thousands each, each fitted out in the style of one continent, Rhir's among them; spas with magic waters; the Library of Pallass, tens of thousands of books; the Dragonfire Museum, the Crafter's Theatre; a fenced hunting park outside the walls with deer, hares and a stocked lake (6.32, 7.01, 7.38; wiki).
- Crowds and the Watch bet on a Gnoll who leaps from the walls with feathered wings strapped to his arms, saved each time by a Featherfall Potion (5.01, 7.60). Gnoll youths play kickball in the streets (6.09).
- Wealthy idlers commentate on whatever is shown by scrying, monocle and wine goblet in hand (5.08, 5.54).
- Homecoming parades: citizens pack the thoroughfares and stairs, wave flags, cheer the wounded and the thin regiments loudest, while a magnified voice leads the chants (5.01).

## People and manners
- Four or five Drakes to a Gnoll; Drakes, Gnolls, Garuda and Dullahans are the four main peoples, and Dullahans and a few hundred Garuda outnumber Humans, who are stared at; noble lines run to midnight-black scales (5.01, 5.13, 6.09, 6.31, 7.01; wiki). The Garuda are placated: the Wings of Pallass have an Oldblood captain on paper while Bevussa leads (7.30, 7.53).
- A [Greeter] tells a newcomer about the city's inventions before telling her where the inn is; Pallassians abroad boast of library, bazaar, lifts, irrigation, baths and fliers (5.01, 6.32).
- Many visitors, and some natives, will not look over the edge of a floor (5.01).
- Everything has a form: Watch requests, [Message] confirmations, approved-reader lists at the Archive, which lends no books (5.07, 5.17 S).
- "Standby" opens every [Message]; the Assembly of Crafts, the only elected government among the Walled Cities, district-elected [Senators] in a soundproofed round chamber the public may watch, must reach consensus, so Pallass is the slowest of them to act; behind it sit a war council and a classified inner ring (5.08, 5.54, 6.17 S, 7.04, 7.53; wiki).
- A public stage where a Senator is cheered and booed within minutes (5.54).
- Safe ground: no monsters live near it (Interlude – Rufelt).

## Weather and the day
- Sunny when Liscor is grey; the countryside under its aegis nearly free of monsters, Drake farms with windmills and irrigation (5.00, 7.01).
- By night the streets fall dark and quiet (5.17 S).
- After the Frost Wyvern attack of 5-14, when the [Cage of Pallass] was not raised and about 5,600 died, most of them civilians: carcasses went to butchers, tanners and armourers, mourners wore a touch of red, and the city lived under curfew and martial law at the month's end (7.03, 7.04; Interlude – A Meeting of Druids).


===== FILE: texture/reizmelt-walta-and-the-northern-towns.md =====
# The Wandering Inn — texture: Reizmelt, Walta and the northern towns
type: universe | src: canon | last: s0000 | tags: texture, human-north, izril, reizmelt, blaiseford, gilliel-swamplands, walta, walchais, ulta, sovvex, lellisdam, runners, openers, inns, food, prices, dogs

North and round about Invrisil the Human cities are brick and grass, marsh and horse country: windy Reizmelt on its flat plain, Blaiseford's Lookout at the edge of the Gilliel marsh, rich Walta among Lady Bethal's pastures, the salt towns of the Ulta lands in the east. Runners carry the letters, Openers read them first, criers read the news in the squares, and in the hills a family of sickly vampires keeps sheep (texture/vampires.md).

Coin: 10 copper = 1 silver, 20 silver = 1 gold; northerners often say bronze for copper, and an informal copper penny is not taken everywhere (6.19 H, 6.25). Companions: texture/invrisil.md, texture/humans-of-izril.md, texture/celum-and-the-human-north.md, texture/riverfarm-and-the-countryside.md, texture/adventurers-and-runners.md, texture/vampires.md.

## Reizmelt
- A city north of Invrisil on flat grassland, paved brick streets inside fifteen-foot walls, strong shifting winds; squares with a stage where a [Crier] reads the news and [Troubadours] play; a Runner's Guild competing with Invrisil's, an Adventurer's Guild, a [Healer] (6.00, 6.25).
- It has sewers, yet chamber pots are still emptied into the street; Gladwell's Walk is the rich district of lawned mansions; no [Lady] lives there and no Courier works from it; good flat farmland round about (6.25, 6.26).
- A small underworld: three Openers, several [Brokers] and [Informants], and a thieves' gang behind a false wall in a day-and-night bar (6.42 E, 6.51 A).
- The Huntress' Haven, kept by a huge retired adventurer who hunts the meat for his own stew: he wakes every guest when he rises by pounding the floor, feeds them last night's soup, locks the inn when he goes hunting and makes guests pay for booked nights regardless; meat-heavy fare, rare Corusdeer steak, cheap drink, a slippery stair; a room 1 silver 2 bronze (6.00, 6.25; Interlude – Thereafter).
- Street food: cheesy bread, spinach-and-cheese pasties and meat pasties (6.25).
- Prices in 5621: a priority letter to Blaiseford's Lookout 16 silver; an Opener's fee about 3 silver 6 copper; a personal letter carried for a copper; milk-hauling for a caravan a silver an hour (6.00).
- Children name the local Runners and pelt them with mud (6.00).
- Laiss, a small city some thirty miles south, where Magnolia Reinhart keeps another mansion (6.68).

## Blaiseford's Lookout and the Gilliel Swamplands
- Blaiseford's Lookout lies eight hours' run north then east, at the marsh's edge: good hunting, farmers draining new marshland, very rich swamp soil, bugs; the mansion of House Malt, a hundred-year-old house grown rich on land and sheep, squeezed inside the walls under blue roof tiles; known for seared marsh fish and cheese-filled bread (6.00, 6.25, 6.26).
- The Gilliel Swamplands between: the interior route goes unmaintained and floods in spring; undead, submerged monsters and bandits; Wailer Frogs in tunnels nearby, whose scream deafens, paralyses and shatters glass, their tongues taken as proof of a kill (6.00).
- Farms near Reizmelt's swampland grow much of the north's Sage's Grass, a red-green magical grass the [Alchemists] buy and the monsters seek (6.36 E).

## Farms south of Reizmelt
- Nonsfru, a small mining village with corn farms some eighteen miles south; its best corn sells two ears a copper at home, two or three copper an ear in Reizmelt and up to a silver an ear to a [Lord]'s [Chef] (6.25, 6.26).
- A field is worth what guards it: giant moles, Mossbears, Corusdeer herds that burn fences and houses, Griffins that take livestock, Trolls (6.25).

## Walta and the Walchaís lands
- Walta, the capital of Lady Bethal Walchaís's lands, some seventy-nine miles west of Reizmelt: smooth streets, one building in three glazed, two or three times as rich as Reizmelt; a horse city of stables, saddlers and breeders whose horses are prized as warhorses; its Runner's Guild sprawls at the city edge with its own stables, many local Runners riding (6.26, 6.35).
- Rose's Retreat, an inn without stairs, its rooms on the ground floor, a breakfast buffet, oats kept for a Centaur Runner (6.35).
- The Walchaís lands are rich green farmland and pasture round a major crossroads on the natural road north to First Landing, heavy with traffic (6.35).
- South of Walta: Totiled, a small market town, and Ecedale twenty miles on; the road on to Riverfarm crosses a marsh (6.35).

## Roads and travel
- Patrolling [Knights] police the northern roads; travel-carriages run city to city, dear but quick; drying stones are cheap (6.35).
- The Salubrious Sleephome, an inn of a trading town north-west of Invrisil: travellers, adventurers and [Traders], a large hand-written menu, Eldishfish with glossberry sauce, books to borrow (6.60).
- Lord Gralton Radivaek's kennels are reputed the finest source of dogs on the continent: hundreds housed by breed and temper, run space, toys, padded armguards and straw dummies; Aldasian hounds kill Mossbears and Carn Wolves can be trained; a warhound is greeted with a low fist and no eye contact, since a hand on its head first is a show of dominance (6.60).

## The Ulta lands
- House Ulta's domain under Lady Pryde, salted by the Chalen mines, the finest salt in Izril; Ultase is its largest city (6.45 E; Interlude – Talia).
- Its people are the People of Pride: pride in what you do and who you are, a [Farmer] respected above a rich man without dignity, no one yielding the right of way lightly; a population of nudists goes unchecked (Interlude – Talia).
- A tavern meal there is all pickled and salted: pickled eggs and beets, salted pork, dumplings of preserved food, pickles, pickled walnuts turned black in the brine on blue cheese, from a [Brine Cook]'s own recipe (Interlude – Talia).
- The Eldessale Foothills, some five hundred broken miles between the east coast and the upper-central east, are thinly settled, with Ogre clans and Goblin tribes in the hills (Interlude – Talia). Magnolia Reinhart's Ogre bounty stood at 12 gold a head (6.27 M).

## Sovvex and the road south
- Sovvex, a town of nearly forty thousand on a river beside a forest, rich in clay, prosperous, a stop on the direct road south toward the High Passes; a few large families feud; a woman is [Mayor]; Bergil's Belly, its largest inn, puts ice in the pitchers by cold magic (6.63 P).
- Lellisdam, about eighty miles north of Celum, one of the bigger cities on the north road; its [Mayor] hired the Players of Celum (6.08).


===== FILE: texture/rhir.md =====
# The Wandering Inn — texture: Rhir
type: universe | src: canon | last: s0000 | tags: texture, rhir, blighted-kingdom, paranfer, fourth-wall, demons, blight, crelers, farming, weather, food, court, customs, mourning

Rhir is a land at war that has made the war its pride. Behind four great walls the Blighted Kingdom keeps a third of the continent green; beyond them the Blight greys the trees and taints the snow. Soldiers of every nation pass through on their year's service, captured Demons are shown in the streets and then sold as meat, and the capital lets no street go dark.

Companions: texture/the-seas.md.

## Weather and land
- Snow falls grey, black or red, and black snow is avoided; rain comes down tainted (1.02 C).
- Blackened land begins some twenty miles past the Fourth Wall's villages; trees grey and wrong, two-headed animals, stored crops that may change in a year (1.00 C; wiki).
- Elsewhere in the world "Hell" means Rhir (2.31). Its roads run only behind the walls (Interlude – Talia).
- In 5621 a fifth wall was being built; noble estates near the second wall farm right up to their tiny gardens, and its lords prize farming above most callings (6.68).
- The Demon King's plagues have included the Vorepillar, a cowardly inedible caterpillar that breeds faster than anything and nearly starved Rhir in 2118 Zekol (6.68).

## Food
- Dark grey Demon meat sold on a food street, bought by hooded long-armed [Flesh Reapers] best left alone (1.02 C).
- Nobles eat long-tongue meat (1.04 C).
- A soldier's day ends in stew; a fruit bun from a pocket (1.00 C). Raw fish with sea urchin is eaten there as on the islands (6.55 K).

## Paranfer
- Walls rising one past another, each adding a ring of housing; towers of wood and stone strung by sky bridges wide enough for wagons; covered walkways against tainted rain and snow; sewers running black, people living in them changed (1.02 C).
- Mage lights on every street, the streets themselves glowing at night; the law forbids any outdoor place to go dark or anyone to tamper with a light; teleporting in is illegal and impossible (1.02 C; wiki).
- Plazas floored in spiral brick; a street of cages where captured Demons are shown and stoned (1.02 C).
- The palace, said to be the tallest building in the world, is a Dwarf-built maze of mirrors and few windows; guest rooms windowless with a great mirror each, green silk sheets and gold-embroidered pillows; the throne room black-and-white marble round a bone throne (1.02 C, 1.03 C, 1.04 C).

## Court
- Banquets in a hall that seats over a thousand; champions spar with wooden weapons for the guests (1.03 C).
- Flowers in the halls, nobles in knots, entertainers working the room; the royal [Fool] juggles, pratfalls and drenches guests in wine (1.03 C).
- Foreign delegations' banners on the banquet tables (4.47).
- The bereaved wear crimson or black, crimson for children lost unborn (1.05 C).
- After a raid the city mourns with drums and pyres and swears vengeance (1.05 C, 4.33).

## Customs
- Every nation owes Rhir an army or supplies by old treaty; Drake companies serve a year for experience; in spring the harbour fills with tithe ships (1.02 C; wiki).
- Tournaments run all year; coin is paid to any foreigner who will teach or show a Skill (1.03 C).
- Heroes riding in are showered with petals from balconies and greeted with the kingdom's old cry of the last and endless war (1.02 C).
- "Miss" and "Mister" stand in where a person has no title (1.02 C).
- Demons raid weekly, at dusk (1.00 C).
- Frontier villages of exiles live by hunting beside garrison outposts (1.00 C).
- A [Farmer] who served fifty years may be offered retirement in the capital, or three days of feasting in his name across a lord's estates after the spring harvest (6.68).
- Crelers came out of Rhir, and its rule for them is that nothing remains; the Blighted Kingdom pays a bounty on every Creler anywhere, and its King honours by decree everyone who kills an Adult (6.65, 6.67).
- The Demonfolk alone refuse half-Giants the rights of a people (6.30).


===== FILE: texture/riverfarm-and-the-countryside.md =====
# The Wandering Inn — texture: Riverfarm and the countryside
type: universe | src: canon | last: s0000 | tags: texture, riverfarm, villages, countryside, farms, human-north, izril, laken-godart, filk, magnolia-villages, food, money, justice, drought, winter, customs, fae

Village life in the Human north is crowded houses, big families, a few gold saved in a good year and hunger in a bad one. Most villagers never go more than a few miles from home; one of them takes the trade cart to the nearest town, a strange face is news for a month, and a Goblin sighting means passing the hat for a bounty and waiting weeks for someone to answer. Riverfarm, south-west of Invrisil in the shadow of a small mountain no noble house claims, was such a village until an avalanche and a blind [Emperor] made it a boomtown of mud, sawdust and hammers, four times its winter size by spring's end (6.35, 6.40 E).

Companions: texture/celum-and-the-human-north.md, texture/humans-of-izril.md, texture/reizmelt-walta-and-the-northern-towns.md, texture/witches.md, texture/the-fae.md.

## Food
- Strong mint tea without honey or sugar (3.01 E).
- Breakfast pottage of onion, leek, pea, cabbage, thyme and garlic (3.11 E); fatty meat broth from dead animals a rare treat (3.12 E).
- A half-Troll farmer eats potatoes raw rather than burn them (3.00 E).
- A farm table near Celum: roast yams, egg-and-pork casserole, potatoes and Tashal, a soft sour vegetable, on ceramics with silverware (4.17).
- Gifts and offerings: a basket of dried fruit and cured meat; bread baked by the headman's wife (4.21 E).
- A big basket of meat and food about a gold coin, two in winter expensive but fair (3.11 E).
- Riverfarm's cookhouses in spring 5621, with queues at mealtimes: lentil stew and bread, stew with lard, game-meat buns, onion soup; cheesy scalloped potatoes once its first cheeses came in (6.33 E, 6.36 E, 6.43 E).

## Money and work
- Ten gold is what a lucky family might save; some earn a gold a week (1.42).
- A village can afford a few weeks' food or a few Bronze-rank adventurers, not both; in a bad year villages pool their coin for a [Weather Mage] (3.14, 6.45 E).
- Farms usually need two dozen hands and guards; a Level 20 [Farmhand] was once worth half a Level 12 [Warrior] on guard; Skills grow crops several harvests a season; a Level 30 [Farmer] can feed a city and out-produces all but one of the few artifacts that make food (4.17, 6.25, 6.68).
- The [Blacksmith] farms too (3.00 E).
- At Riverfarm nobody draws wages: coin is pooled and people work for food and housing; little copies of the Emperor's totems sell as good-luck charms (6.34 E).
- On Magnolia Reinhart's lands villages weave and dye, Embrie with new roofs and a fresh well from her wool subsidies, Vitti making yellow, green and blue dyes; a bolt of cloth fetches about 14 silver from a town, and villages are taught to play [Merchants] off against each other (6.27 M).
- Magic draws monsters: farms of Sage's Grass draw rats the size of dogs, and Colony Rats burrow under fields, the mothers nearly four feet long; a [Farmer] near Celum grew rich on Sage's Grass (6.36 E, 6.40 E).

## Hygiene and houses
- No toilet paper; leaves in the outhouse, or corn cobs; not everyone uses soap (3.00 E, 6.41 E). In 5621 Riverfarm moved its outhouses from the river and washed hands at the Emperor's order (5.09 E).
- After the avalanche: the village sleeping four or more to a room, a weak flame spell thawing dug-out houses, root cellars shared (3.12 E; Interlude – Winter Solstice).
- The boom of spring 5621: sawdust shovelled on mud, hammers and saws from first light, a quarry, nails and hinges from the forges, totem poles carved with notices (4.35 E, 5.10 E).
- By midspring Riverfarm held over two thousand people where some six hundred had lived, refugees from Lancrel outnumbering the old villagers two to one: a district of some four hundred identical houses, stone with tile roofs or wood with thatch, no glass, carpenter-made tables and chairs; [Builders] raise a house in hours; food warehouses, smokehouses, a forge, a meeting hall that serves as throne room round a carved wooden throne; muddy unpaved streets; fields across the river reached by a wooden keystone bridge, harvested three times by Skill; no walls, the gates rebuilt farther out as it grows; few draft animals (6.33 E, 6.34 E, 6.36 E, 6.37 E, 6.40 E, 6.41 E).
- Its laundry is done at a washing site on the river (6.34 E).

## The country round it
- Rural and thinly settled: lone cottages, farmsteads, tiny villages and marsh, many burned in the Goblin raids; the road south from Walta, some three days' run, passes burnt farmsteads and crosses marshy forest; Runners seldom come, since the trade does not pay (6.35, 6.36 E, 6.41 E).
- Filk, sixteen miles off, has one of the few Runner's Guilds for miles since Lancrel fell, a [Fence] and a private [Message] contact; a Guild can run from a root cellar with its Seals, records and coin (6.41 E, 6.42 E).
- Bells, the biggest city near Riverfarm, lies over thirty miles off (3.00 E).

## Weather
- First snow in late autumn, blamed on Winter Sprites: dancing lights that move weather and pelt with snow anyone who bothers them (3.01 E).
- Deep snow and the Solstice's long night in winter; rain, thaw and mud in spring (3.01 E, 4.35 E; Interlude – Winter Solstice).
- In late spring 5621 a drought fifty miles across: the river down three feet, fields watered by hand, firebreaks dug (6.43 E, 6.45 E).

## Justice
- Village justice for a [Thief] is a beating, a lesson or exile, tar and feathers or the pillory; old law took a thief's hand and gave a child-beater a blow; [Executioners] are rare, and most cities hire one in (6.36 E, 6.37 E).
- Riverfarm's square holds a pair of pillories; its [Steward] judges with a truth stone (6.37 E, 6.40 E).

## Customs
- Big families crowd a few dozen houses; the lone half-Troll girl is needed for lifting and kept from the tables, and children throw mud at her (3.00 E, 3.01 E).
- Riverfarm's people began calling their ruler Emperor without anyone deciding to (3.12 E).
- A village harvest festival chooses a Harvest Maiden (2.31).
- Riverfarm's feast for visiting nobles: long engraved tables in a meadow between braziers and mage lights, the villagers eating in the square at the same hour; the Spring fae came down to join, and a ring of salt lies round the village since (5.10 E, 5.11 E).
- Its cemetery lies at the old southern end buried by the avalanche, markers burned onto wood or carved in stone, families visiting after sunset (6.34 E).


===== FILE: texture/runners-and-couriers.md =====
# The Wandering Inn — texture: Runners and Couriers
type: universe | src: canon | last: s0000 | tags: texture, runners, couriers, street-runners, city-runners, openers, runners-guild, izril, baleros, seals, prices, customs

Runners carry the continent's letters on foot: Street Runners in the alleys, City Runners on the roads between towns, Couriers greeted like celebrities for the dangerous and the valuable. Their Guild halls keep the seals, the ledgers and the gossip, and in the north the Openers read what they carry before it arrives.

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/adventurers-and-runners.md, texture/reizmelt-walta-and-the-northern-towns.md, texture/celum-and-the-human-north.md.

## The trade
- Street Runners, some as young as fourteen, work inside the walls and use carts for heavy loads; City Runners run between cities; Couriers carry the dangerous and the valuable and are treated like celebrities (1.20 R, 1.32 R, 1.50, 2.15).
- An unspoken order shares out the plum jobs, Lady Magnolia Reinhart's deliveries with a tip above all; a newcomer who takes too many is told so in front of everyone (1.20 R, 1.26 R).
- Seals and a ledger: Runners turn in delivery Seals and sign before midday, and the receptionist keeps a weekly tally of what each is owed (1.20 R, 1.26 R).
- Personal contracts let a client book one Runner alone (1.48 R). Couriers use their own seal system, and a Guild mage screens their parcels (2.16).
- The Guild takes 5% of a delivery; a Courier earns about 40 gold a run (2.17, 4.12).
- Heavy-load jobs: ore at one gold for 50-pound packs, sugar, weapons, spices (1.20 R, 1.44 R).
- Runners skip the queues at city gates and customs (3.09).
- Guild halls sell healing potions, scrolls, tripvine bags and wands, and serve cheese to important clients (2.08, 3.40).
- A Runner's dire oath of vengeance can be settled only in blood (3.04, 3.09).
- Mounted City Runners carry nobles' letters in the north (4.23 E).
- In the north Runners use Openers, brokers who read deliveries and sell the news; bandits and bounty hunters kill Runners there; the Guild checks parcels for poison and traps, and a Runner's Seal is exchanged as counter-token on delivery; Runners dislike carrying for adventurers (6.00, 6.41 E).
- The fastest Runner usually gets the contract; quiet deliveries are safe runs on the main road; personal requests build a name; [Receptionists] plot circuits and track the dangers on each road; bulk letters can wait a week; Guilds compete for priority contracts (6.25).
- A City Runner can be listed to take Courier-level requests by name, word going to the other Guilds by day's end; the Courier's qualifying pace is seventy-nine miles in under five and a half hours (6.01, 6.26).
- City Runners avoid risk and detour round bandits; two stamina potions in eight hours is the limit, a third dangerous, and too many cause sickness (6.26, 6.36 E).
- City Runners are usually let through even in war; a delivery goes only to its recipient, who may be asked for his seal and a truth spell; seals can be bought (6.22 D, 6.34 E).
- A steel-box delivery from Walta paid 18 gold 7 silver, double as penalty for failure, the deposit paid up front (6.35).
- The Guild tracks earnings by [Message] and keeps a Runner's money safe; boat Runners carry a letter symbol; a Guild can run from a root cellar with its Seals, records and coin (6.07 D, 6.41 E).
- In Baleros Centaur-drawn carriages and rickshaws beat Runners except on water or rough ground (6.05 D).


===== FILE: texture/terandria.md =====
# The Wandering Inn — texture: Terandria
type: universe | src: canon | last: s0000 | tags: texture, terandria, calanfer, noelictus, menorome, kaliv, pheislant, ailendamus, order-of-seasons, half-elves, knights, nobility, courts, griffins, food, customs, undead

Terandria is the Human continent of old kingdoms, stone keeps, tapestries and heraldry, where bloodlines decide rank and knightly orders ride the roads under vows. Its courts run on courtesy, marriage and knives; few monsters walk its farmland and forests, and those that do are hunted. Anyone not Human is a stranger there, and half-Elves live at its edge.

Companions: texture/wistram.md, texture/the-seas.md, texture/humans-of-izril.md, texture/witches.md, texture/ailendamus.md.

## Look and land
- Stone keeps, tapestries, heraldry; knightly orders bound by vows; few monsters; snow everywhere in winter but kept all year only in the far north (1.39 R; wiki).
- Griffins over the plateaus of Kaliv, mists round Erribathe, orchards in the south, sea cliffs near Kallinad, hollow hills where Goblins still breed (6.06 D, 6.42 E; wiki).
- Ailendamus's winters run unusually snowy, the Winter Sprites' doing (wiki). Terandria's roads are paved with stone (Interlude – Talia).

## Kaliv and Pheislant
- Kaliv, the highest nation in the world, mostly Human, mountains and high plateaus with snow even in summer, ruled by a Griffin King or Queen from an open-air throne room with a balcony; famed for Griffins and for huge goats bred for riding that climb near-vertical ground and make deadly mountain siege troops; Calanfer and Gaiil-Drome lie south, Ailendamus, thrice their size together, north (6.44 E, 6.64).
- Pheislant, a naval nation of aquatic [Knights], a strong navy, a weaker army behind entrenched border forts, close to the Order of Seasons; it lost its last war to Ailendamus (Interlude – The Titan's Question).

## Calanfer
- Royal blue and gold; parades with free food and drink; thin coins rich in gold (8.68, 10.01 L, 10.71).

## Menorome and Noelictus
- Walls fifty feet high and thirty-two thick against Bone Giants, gates of mithril; every house built to be sealed against lesser undead (wiki).
- By law every building shows a lit candle, and no one may put out a lantern not theirs; lanterns of every colour in ancient brass holders; the Light Parade (wiki).
- Sleeping Parlors sell sleep and dreams by the hour; Moonlight Lounges seat customers under the moons; smoke-spas; crimson- and pink-candle districts; a Foreigner's District (wiki).
- Cracklebread: doughy ashwheat set alight to bake its crust, its dyes burning in many colours (wiki).
- Hunters in black trenchcoats and wide-brimmed hats with crossbows; their guild on Nightghast Street lit only by two purple-flamed lamps; Hunter's Cards buy sanctioned indulgences between duties (wiki).
- The Synphasia Theatre, where singers and actors make their names (wiki).

## Trades
- Good crossbows from Noelictus (1.41). Ice cream, a new Terandrian treat carried to Izril, thought there a pudding-like delicacy, and vanilla gelato (3.35, 6.31, 6.55 K). A college of magic at Pheron (3.33).
- Level 40 [Blacksmiths] are commoner here and in Chandrar than elsewhere (6.11).
- [Squire]-to-[Knight] programmes and fencing schools; [Fencers] duel with wooden rapiers and silver bells (6.21 D, 6.22 D).
- Auctions are private, sold through relationships (6.51 A).
- Fashions such as a craze for drab lace reach as far as Baleros (4.25 N).
- Old kingdoms keep vaults of artifacts gathered over thousands of years (wiki).

## Courts and manners
- Rank by bloodline; children steered away from "low" classes; [Princesses] seldom lead armies and women rarely fight (2.31; wiki).
- The purest bloodline leads each house; a [Duke] ranks just below a [Prince] and may refuse a royal order or even overthrow a [King]; nobles marry distant kin (Interlude – The Titan's Question).
- A royal oath opens "I, (name) du (house), do solemnly" (4.24).
- A silver bell marks a [Fencer]'s mastery or a duel won against a master (Interlude – Wistram Days Pt. 1).
- Nobles and officers are ransomed (systems/war/war-customs.md).
- Truth crystals are in ordinary use (wiki).

## Knights
- Some hundred knightly orders and a culture of duelling, against a handful in Izril (6.60).
- The Order of Seasons keeps a sprawling fortress in a forest of south-eastern Terandria near Kallinad's coast, a pass leading down into Pheislant: four Season quarters round a neutral centre with the Knight-Commander's cathedral and the War Room; the Summer courtyard in fire colours with everburning braziers, the Spring garden, Autumn's halls of tinted glass and libraries; over two thousand knights in residence; a ritual chamber older than the Order, from the half-Elven empire, can send people across the world at ruinous cost in mana (6.42 E, 6.44 E).
- Its knights sing of their fallen before speaking of guilt; a dying knight of Spring says "Spring ends", the words his brothers answer at the grave, which blooms with Terandrian flowers; the Season of Spring once had a Selphid knight, and whether to take other peoples is argued still (Interlude – Talia).
- The [Hunters] of Noelictus and the Order hunt the worst [Witches]; Wistram, Roshal, the Order and the Hunter's Guild set rewards on one (6.43 E, 6.44 E).
- Terandrian noblemen are the most shocked by Balerosian bathing (Interlude – Niers).
- Nobles watch other continents' wars through Wistram's scrying for sport and bet on them (5.08).
- Ports such as Belan send noble children to Wistram (Interlude – Wistram Days Pt. 1).

## Strangers
- Half-Elves are distrusted as thieves and spies and live in villages of their own at society's edge; they once ruled much of Terandria and enslaved Humans (Interlude – Wistram Days Pt. 1, Pt. 4).
- Traditional half-Elves greet one another with old hand gestures, call each other sister or brother, and keep to a vegetarian diet; a half-Elf may have eaten leaves for breakfast as a child (3.39, 4.45).
- Drakes and Gnolls are thought savage; Antinium are monsters; Goblins are killed on sight for a bounty on their ears, Curulac of a Hundred Days still remembered (1.39 R; wiki).
- Dwarves keep to their mountain at Deríthal-Vel and seldom travel (wiki).


===== FILE: texture/the-fae.md =====
# The Wandering Inn — texture: The fae
type: universe | src: canon | last: s0000 | tags: texture, fae, faeries, frost-faeries, winter-sprites, spring-fae, winter, weather, customs, gifts, iron

The fae are not of this world, but they bring its winters. Frost Faeries sweep over the land at the end of autumn and the snow comes with them; Winter Sprites dance as lights over northern villages; Spring fae come down out of the sky at the turn of the season. People who live with them learn the rules: no iron, no thanks, no eating their food, and gifts for any great help.

Companions: texture/liscor.md, texture/riverfarm-and-the-countryside.md, texture/celum-and-the-human-north.md.

## Seasons and weather
- Winter is brought by Frost Faeries sweeping across the land, not by weather; places they have not reached stay autumnal (2.15). Here the Gods are dead, so the fae hold authority over the weather (2.46).
- In 5620 they rode in on Liscor's first snow and plagued the Watch, freezing guards at Celum's gates and driving shopkeepers indoors (2.05, 3.03).
- Winter Sprites: dancing lights that move weather and pelt with snow anyone who bothers them; they make Ailendamus's winters unusually snowy (3.01 E; wiki).
- Spring fae join feasts and dance, and will knock away a cup of poisoned wine (5.11 E).
- In 5621 the Winter Sprites came late and left early, and Gnolls counted it a short winter (6.68).

## Rules
- Cold iron hurts them; never thank them, never eat their food, never speak of children (2.20). They hate iron, not mortals; buildings meant to welcome them use copper nails, and a Runners' Guild built with iron nails stands against them (2.11, 3.03).
- They love tradition and demand gifts for great aid; a bargain with them sets its own price, life for life (2.34, 2.46).
- Mortals see them unglamoured by standing in the right place under a full moon, by catching them dancing, or with the secret fae drink (3.04).
- They hate what half-Elves are and call it their people's sin (3.09).
- A faerie's gift outlives her: the wind that one left to a mortal follows her and mirrors her mood but obeys no one (6.00).

## Food and feasts
- A feast fit for the fey is made by tradition, not by a Skill: food pure and close to nature, tables of death (mushrooms, venom) and of sweets (bread, cream, milk), first milk in bowls with sugar left in sunlight and moonlight until it glows, mead, rum and melted fresh snow (2.21, 2.28).
- They drink venom and liquor from flower cups, speak a language mortals cannot follow, and dance glowing patterns as the candles go out (2.21).
- They eat sugar greedily, drink many times their weight in wine, and sing (2.21, 3.13).
- Faerie-flower nectar in ale makes a drink of nostalgia (2.31, 2.40). Faerie Flowers grow in planter boxes at a window, and a bee that drinks their nectar sees visions (6.08, 6.09).

## Manners
- They answer insults with insults and can make a Dragon speak in rhyme (2.45, 3.04).
- They steal clothes and hang them in tall trees (2.28).
- The rebuilt Wandering Inn, which once welcomed them, was roofed with copper nails in 5621 (6.38).


===== FILE: texture/the-floodplains-and-the-road.md =====
# The Wandering Inn — texture: The Floodplains and the road
type: universe | src: canon | last: s0000 | tags: texture, floodplains, liscor, blood-fields, high-passes, road, south-road, esthelm, amentus, rock-crabs, shield-spiders, corusdeer, fortress-beavers, watchertrees, weather, seasons, monsters, travel

The Floodplains are the green basin round Liscor, ringed by mountains but for the gaps north and south: rolling hills that hide valleys thousands of feet wide, grass in bands of colour, a cold stream and a valley of blue-fruit trees. The road north climbs out to Esthelm and Celum through open country; south lie the Bloodfields, where the grass drinks the dead. Every season changes what walks the plain, and every spring the flood takes it.

Companions: texture/liscor.md, texture/goblins.md, texture/celum-and-the-human-north.md.

## Land and seasons
- Autumn: knee-high clumpy grass in wavy bands of green, orange and purple, yellow into dusky red; newcomers steer by the bands (1.01, 1.24).
- Clouds and sky are vastly larger than Earth's; one cloud can shadow the whole basin (1.01). Two moons, one light blue and one pale green (1.01).
- Autumn creatures are mostly Goblins and Razorbeaks; more monsters come with the rains, then migrating grazers, then winter (1.24).
- Winter falls in one storm off the mountains; then Snow Golems wander, Corusdeer and boars come within reach, and flat spots in the snow are Shield Spider pits (2.05, 2.18, 2.42).
- Spring: about two months of rain; only hilltops stay dry; boats ply between hills; Quillfish, Lurkersnatch Fish and Rock Crabs come up with the water; the porous ground drains it within days into mud (5.03, 5.12, 5.52, Interlude – Krshia).
- When the water drains in late spring the plain is mud; Shield Spider eggs hatch, Acid Flies breed and Rock Crabs hide egg caches underwater (6.02, 6.30).
- Summer: dry and dusty (6.06 D).
- Structures stand only on high hills because of the floods; most of the old hill villages are abandoned (2.11, 5.08).

## Plants and food
- Amentus ("blue") fruit: fuzzy blue skin, sweet purple flesh like sugared strawberry; the core is deadly poison and its juice smells like antifreeze; a leaking core makes the flesh juicy, mushy and visibly rotting, where good fruit is firm like an orange (1.02, 1.07, 1.08).
- The orchard trees: ten feet, grey bark, huge leaves, branches that shrug off a sword; ripe fruit high, yellow unripe fruit low, dropped by a kick (1.01, 2.10 T).
- Krakk trees, bright brown fir-like wood (1.36); boom-trees whose bark explodes some thirty seconds after heating, leaving smooth wood good for building (2.11).
- Corusdeer, the local game; Ashfire Bees in a cave whose honey fetches a good price (2.44, 3.38, 4.43). The hive, thousands strong in a cave a mile or two up the muddy hills, was destroyed and sealed in spring 5621 (6.08, 6.16).
- The blue-fruit trees grow in a valley that floods in the spring rains, their pale grey trunks surviving the water; Rock Crabs and Dino Birds keep away from it (6.28).
- Cyprail Grasstalkers, green birds that hide by keeping still when unwatched, wiggle two pale tail feathers as a lure (6.61 L).

## Sounds and smells
- Rock Crabs clicking like gunshots (1.01); Razorbeaks bursting from the grass near a nest (1.24).
- Acid Flies gathering on carrion, glowing green (1.21, 1.24).
- A Goblin cave smells of dung and stays wet after rain (1.02).

## What hunts the plain
- Shield Spiders dig pits under a thin web made to look like grass, which gives way under anything heavier than a rat, the nearest two miles south of Liscor; a sac holds a few hundred eggs, an old one thousands; adults are wolf-sized, a matriarch as big as two wagons; unculled they would overrun the plain, so Liscor's Watch and army cull three or four thousand every spring, the Guild paying 11 silver a carcass (6.30, 6.49).
- Fortress Beavers build dams the size of castles and are the Shield Spiders' natural enemies (6.30, 6.48 T).
- Rockmites tunnel a monster cave a few hours' climb up the mountain (6.09). Wyverns hold territory nearby (Interlude – Embria). Survivors of the Face-Eater Moth swarm nest near the Bloodfields (6.62 L).

## The road north
- Esthelm lies about thirty miles north of Liscor and sixty south of Celum (wiki).
- The north road is the main route; the south road ill-kept; the east road nearly gone (1.49).
- Liscor is the overland link between Drake and Human lands; merchants can be locked into one half of the continent for a year or go by sea round the High Passes (1.37).
- Bandits normally only rob Runners; arrows on the Celum road in daylight are unusual (2.15).
- Liscor to Pallass is some four hundred miles; in spring 5621 a road was cut round the Bloodfields to the east through the hills, raised and ditched dirt two wagons wide, then a stone section up into the foothills, by about a hundred Drake and Gnoll [Builders], [Diggers] and [Laborers] in shifts under Silver-rank guard, the hills terraced to gentle slopes (6.56, 6.62 L, 6.64, 6.65).
- Esthelm, a mining city at the edge of things, ore wagons going north, miners coming and going; burned by Goblins in 5620, rebuilt higher with spiked walls (1.37, 3.17 T; wiki).

## The Bloodfields
- An ancient and ongoing battlefield south of Liscor, red with Blood Grass that drinks blood and eats the careless; pillow-shaped pods, spore fungi, frost-covered fronds (1.24, 1.55 R).
- Humans and Drakes meet there every year to fight; caravans and [Merchants] cross its centre when it freezes (1.06, 1.37, 6.56; wiki).
- Red soil and razor-edged red grass; house-sized pillow plants full of insects that burst out in swarms of hand-sized biters; spore sacs, thorny vines, toothed rabbits, vampiric spiders; armoured Blood Slimes with mana cores; Watchertrees sixty feet tall and more that sense movement hundreds of feet off and spear prey through unenchanted armour with their roots, bleeding it slowly, bare ground in a circle some two hundred feet round each (6.56, 6.64).
- Armies burn it and it grows back within a month, and grows; it shuns rock; in spring 5621 it showed compulsion pollen and grabbing roots, and its flora attacks Crelers on sight; it is a Gold-rank zone, dangerous even at its edge in summer, and teams were barred from within four miles (6.50 I, 6.56, 6.64, 6.66 H).

## The High Passes
- Mountains taller than Everest, never summited; Carn Wolves, toothed Eater Goats that scream and climb anything, gargoyles disguised as boulders, darker things that ignore smells (1.47 R, 2.12, 2.17, 5.61).
- Gargoyles are living rock as tall as small trees with orange-red blood and weak eyes; they spit stone shards, glide rather than fly and hunt in packs; Gold-rank teams avoid them, one team managing about three; the Guild bounties their heads (6.16, 6.43 E).
- A cave on the main road is marked by a yellow cloth banner (1.40 R).


===== FILE: texture/the-seas.md =====
# The Wandering Inn — texture: The seas
type: universe | src: canon | last: s0000 | tags: texture, seas, sailing, pirates, house-of-minos, minotaurs, drath, drowned-people, edge-of-the-world, last-tide, wistram, crossings, customs

The seas between the continents are crossed in weeks by ships that fear storms, serpents and pirates, and the farther out they go the stranger the people. The Minotaurs patrol their isles in black warships under strict rules of honour; the Drowned Folk walk decks barefoot and breathe water; Drath sits at the end of the map beside the Last Tide, where the ocean pours off the edge of the world.

Companions: texture/wistram.md, texture/baleros.md, texture/rhir.md, texture/chandrar.md.

## Crossings and ships
- Crossings take two to seven weeks (systems/travel-and-communication/travel-distances.md). The run from Izril to Terandria is easy; the crossing to Baleros capsizes most low-level captains with monsters, pirates and storms (wiki).
- Merchants avoiding the High Passes go by sea round Izril (1.37).
- Pirates fear the Minotaurs' black ships and keep clear of their isles; Zeres is among the five worst ports in the world to try piracy (4.17; wiki).
- Drowned Folk and [Storm Sailors] walk decks barefoot (1.27 R); a [Storm Sailor] captain can be as bad as a [Pirate] (Interlude – The Titan's Question). Sugar crosses from Baleros by deal with an [Admiral], and Drowned Folk raids cut the trade (1.27 R, 6.10).
- Pirates fear the waters of the Iron Vanguard's ports, Wistram, Roshal, the Siren of Savere, Zeres, the Isles of Minos, Drath and the Lord of the Dance, who has held Terandria's coast against foreign fleets for over a decade; Savere's ports shelter them (6.15 K, 6.68; Interlude – Rufelt).
- Whales in the deep can swallow ships, and Crelers live in the water too (Interlude – Rufelt).

## The House of Minos
- Black warships with ballistae and catapults patrol the archipelago and kill pirates and rule-breakers; only small embassies reach the port-capital (wiki).
- A visitor's rules: insult no one, start no fights, steal nothing, do not spit or litter, leave every place as clean as found (wiki).
- Civilians work six-hour days on loose schedules; people keep capybaras as pets and befriend whales and dolphins; the King sells off the nation's art to make room for new artists (wiki).
- Each Minotaur must better himself; a sentence once served closes the matter forever; to leave the isles a Minotaur passes severe tests (1.53; wiki).
- Minotaurs take blows to show disrespect, and also in courtship (1.48 R). To be unfit is a disgrace; passage off the isles is won by skill, and arbiters of the isles judge disputes (6.59).
- Abroad they stand seven feet before the horns, gold, mithril or silver and gemstones on the horn tips, males and females close in build, formal until their temper snaps; their healers set bones well; their crossbows are among the best sold in Liscor (1.26 R, 1.32 R, 1.41, 6.57).
- A Minotaur diplomat in a tailored suit is a rare sight (4.06 KM).
- They hate Goblins; each year the floating Isle of Goblins drifts close and the Month of Strife begins (wiki).

## Drath
- Its own language, spoken nowhere else, which only Goblins match in strangeness; many Drathians speak only a little common (5.05, 6.20 D, 6.63 P).
- The Empire of Drath makes fine porcelain, and serves its spirits in tiny saucers (6.46 E).
- Bare feet would be rude there (1.27 R). Drathians are formal to a degree that marks them anywhere (wiki).
- Clear seas over coloured reefs; walls faced with jade; an ancient watchtower rising from twenty thousand feet of water (wiki).
- Cultivation of body, mind and mana by pills, liquids and disciplines, known even in villages; glass talismans against magic and paper charms carried everywhere (wiki).

## The Drowned Folk
- People fused with sea creatures by the ocean, who breathe water and fear the taint passing oddly to their children; they greet with a wish for the peace of the Drowned (The Depthless Doctor).
- Their crews are part [Pirates], [Scavengers], [Treasure Seekers] and [Sailors] (The Depthless Doctor).

## The edge of the world
- Past Baleros or past Rhir the sea goes still, then runs one way, outward, into a blackness with no light; one or two ships in a thousand that try come home (1.39 R, 4.03 K).
- Sailors on the far western routes say the Last Tide calls every vessel and lets none go (4.03 K).
- People raised in this world hold that the world is flat, since you can sail off it (4.03 K).
- On Rhir the cities' dirty water flows toward the edge, called the great abyss from which no one returns (1.02 C).
- Islanders near the end know not to sail too far in one direction; they are formal and hostile to outsiders and fight the Minotaurs (1.02 C, 3.35).
- Things climb out of it that should never see the sun; Drath keeps fleets on the Last Tide to kill them as they rise (wiki).


===== FILE: texture/the-walled-cities.md =====
# The Wandering Inn — texture: the Walled Cities
type: universe | src: canon | last: s0000 | tags: texture, walled-cities, drakes, salazsar, zeres, oteslia, fissival, manus, pallass, izril, south, customs, war, food, colours, mines, teleportation

The six Walled Cities stand behind three hundred feet of ancient enchanted wall that has never fallen to a siege, each a different kind of power. The old saying sorts them: Pallass for steel and potions, Salazsar for gems, Oteslia for eating, Zeres for sailing, Fissival for magic if not Wistram, Manus for warriors (6.11). They quarrel over insults and unite only when Humans invade.

Companions: texture/pallass.md, texture/drakes.md, texture/liscor.md, texture/oteslia.md, texture/hectval.md.

## All six
- Never conquered by siege; walls that harden stone, mend themselves and make the ground round them undiggable; taken only by coup or betrayal (5.01; Interlude – The Antinium Wars Pt. 1).
- Unauthorised magical entry is a crime; adventurers and law-abiding people admitted (5.01).
- Small "argument" wars over insults; lesser cities stormed; sieges of months (5.01).
- A Human invasion of any Drake city binds every Drake city to aid it; a Goblin threat does not (4.26 M).
- Only a Walled City fields an Oldblood battalion, and only they hold trebuchets and the [Engineers] for them (5.46, 5.52).
- Emergency joint [Message] sessions run on a sending protocol, each message headed by its city's name (5.08, 5.49).
- Nobles' houses guard new dishes as banquet politics; [Expert Cooking] serves their kitchens (2.41, 5.00).
- Every Walled City raised its Goblin bounty fivefold after Zel Shivertail's death (5.13).

## Salazsar
- The City of Gems, second-largest of the six, proud and traditional: built into and out of a mountain in eastern Izril, growing as it is quarried, mined for twenty-one thousand years (6.11, 6.32, 6.50 I; wiki).
- Towers against the slope joined by sky bridges and walkways, no lifts, the high walkways too narrow for carriages; braziers keep the frost off the topmost; the higher one lives the richer, and the thinner the crowds; carved gems split the light (6.32, 6.50 I; wiki).
- Veins of diamond, ruby, silver, mithril and adamantine run miles deep; the mines are rationed so the market never gluts; underground storehouses, mines and family mausoleums with cenotaphs for the lost (6.32, 6.50 I).
- Richest of the six by far; great families own whole spires; every shaft belongs to a Wall Family's company and nearly every worker owes allegiance to one Wall Lord's house, independent miners being rare; prisoners serve sentences in the mines; hospitals stand ready for collapses; homes for the old (6.11, 6.32; wiki).
- Loyalty is sworn on a truth stone with "The walls stand" (6.50 I).
- Cannot be teleported into; records kept on paper; map rooms of moving miniatures (5.02, 5.49; wiki).
- Mints the Goldstriker, the most valuable coin still struck; Salazsar pork has its own name; the Ancestor's View restaurant, the Element of Brass concert hall, the Museum of Rainbows for gems (wiki).
- Shriekblade and a Named team are based there (6.50 I).
- Gnolls are a working-class minority under open prejudice (wiki).

## Zeres
- A ring of wall round a circular harbour whose mouth is a gate against the sea; the Fangs of Zeres, towers no two alike (wiki).
- Trade second only to Salazsar's; spice from Chandrar; slave trading allowed only on the docks; convicts may serve at the oars (1.55 R; wiki).
- Among the worst ports in the world to try piracy, yet it admits a [Pirate] who has paid off his bounty (Interlude – Rufelt).
- Its auction house sells by public bidding as spectacle (6.51 A). Adventuring groups pass through its ports and seldom stay (6.50 I).
- Drakes disembark first, others in a separate line (wiki).
- Nobles have glowing or flame-coloured scales; the city's colour is blue; its anthem of storms and a harbour for the homecoming sailor runs several verses (5.13; wiki).

## Oteslia
- A World Tree at its centre; fields and pastures outside the walls, with a bonus paid to those who work them; a huge agricultural trade, the best [Gardeners] in the world, and plants from every continent, so that its lemons, a Balerosian fruit, keep lemon prices low; it may grow rice (6.17 S, 6.30, 6.38, 6.64; wiki).
- Poorest of the Walled Cities, Manus second (6.33 E).
- Banners white and bright green with the city and tree; soldiers in polished green and white armour; Winged Riders on leaping horses, at least one Pegasus rider to a company (5.60; wiki).
- Balerosian energy beans, chewed or brewed to stay alert, are grown and sold there; famous [Chefs] (Interlude – Embria; wiki).
- The soft city: communes of the old who garden and keep animals, school for every child to thirteen, prisoners tending gardens; the dead go into the soil bare (wiki).
- More Gnolls and druids than any other Walled City (wiki).

## Fissival
- The City of Magic, nearest Walled City to Salazsar, governed by Fissival's Three; its Draconae Scholarium trains war mages and academic mages and admits [Scholars] and non-casters; it keeps old artifacts and spellbooks (6.21 D, 6.39, 6.50 I).
- Its teleport network moves a thousand tons a day between linked cities; one delivery in forty thousand goes astray, so it carries only cheap goods (6.42 E, 6.50 I).
- A city floating half an inch off its plateau; tourists once slid fingers into the gap until the Watch banned it (wiki).
- Visas needed, a fine and expulsion for overstaying; jade-carved mage-towers with gemstone eyes at the checkpoints (wiki).
- Low domed buildings, Mage's Guilds everywhere; nearly every citizen has a level in [Mage]; a sun-clock plaza gives strength at ten and bliss at noon (wiki).
- Street food heavy with mana; Sap Strings, syrup drawn on a stick and cooled by air magic, the local treat; Magician's First Eve in autumn (wiki).
- The largest Human minority in the south (wiki).

## Manus
- The City of War: a many-sided star whose outer wall leans outward a few degrees so ladders fall back; machicolations and murder holes, a glacis and a second inner wall; a lower ring built to be given up; inside, slanted walkways, chokepoints, portcullises and anti-air towers (6.33 E).
- It borders the five Hives and the lands claimed in the First Antinium War; it keeps the largest army and the elite officers' academy, and decades of siege rations (6.21 D, 6.33 E).
- Second-poorest of the six, it imports Pallassian steel, Oteslian food and Fissival's magic, and grows rich on loot in war; there is little adventurer work (6.33 E, 6.50 I).
- The Dragonspeaker is elected every two years and may reign indefinitely; Lords and Ladies of the Wall are added each decade by merit; its leaders are known for lightning, its True Oldblood lines strong (6.33 E).
- The war room lies deepest in the central keep, without carpets against static, round a ten-sided black-marble table under a magic map of Izril some two thousand years old (6.33 E).
- Red-orange armour and drill everywhere (wiki).
- Sends a few thousand soldiers to Rhir on year-long tours for combat seasoning (1.02 C).


===== FILE: texture/vampires.md =====
# The Wandering Inn — texture: Vampires
type: universe | src: canon | last: s0000 | tags: texture, vampires, drakle, reizmelt, human-north, izril, house-byres, blood, sun, silver, customs

Vampires are living people, not undead: slow-pulsed, able to bear children, born to the line or turned, and able to choose how old they look (6.01). The few left in Izril live hidden, sick and proud, drinking the blood of their own herds; the Drakle family keeps a ruined castle near Reizmelt and sends its daughter into the city to work.

Companions: texture/reizmelt-walta-and-the-northern-towns.md, texture/humans-of-izril.md.

## The Drakle household
- A ruined castle on a plateau some hours from Reizmelt, its keep partly repaired with fresh stone and roofed, halls crumbling, doors without locks; the old crypt hall's stone coffins used for storage; pastures of semi-nocturnal sheep, cows, pigs and goats, broken walls for fences (6.01).
- They drink animal blood, bottled weekly from their own herds, mostly cow's; pig is better, dried sheep's blood a stopgap; food passes through them; the house cheese is excellent (6.01, 6.42 E).
- Weakest at midday, no shadow, burned by sun and silver, allergic to garlic; crosses and holy water mean nothing; they age into rashes, coughs and swellings, and the old ones who could fly, change shape or turn to mist are dying out (6.01, 6.42 E).
- In hiding since House Byres hunted them, they blame a Byres curse for their sickness (6.01). Their names run long: Serafierre val Lischelle-Drakle (6.00).
- A vampire Opener in Reizmelt kept a warded windowless room in an alley: knock twice and kick once, and a bell means come back in half an hour (6.00).

## Nature and manners
- Vampires gain no classes and no levels, and one who is turned loses the classes she had; they work as herders and labourers without the class (6.01, 6.42 E).
- They need blood, though an animal's will do; they sleep little but tire by day; an object left impaled in one stops it healing, and otherwise they regenerate; a gaze that dominates, best on animals and not stopped by charms, and another that seduces; a vampire's nose catches drugs used on animals at fairs (6.01, 6.25, 6.42 E).
- They live to their sixties or eighties at most, their illnesses worsening with age; madness and weakness kill them too (6.01).
- The eldest tells the old stories of vampires who flew and changed shape (6.42 E).
- A Human who learns the secret may be held to an oath of silence, or offered thralldom, before being given a spare bed (6.01).


===== FILE: texture/wistram.md =====
# The Wandering Inn — texture: Wistram
type: universe | src: canon | last: s0000 | tags: texture, wistram, academy, mages, island, golems, great-hall, food, money, secrets, customs, sea-crossing, factions, terras, eldavin

Wistram is an island citadel of mages in a calm bubble of sunlight inside a storm that never ends. Inside, it is bigger than outside and has no signs or maps; Golems mop, cook and guard, the great hall feeds thousands, and spell-brawls over dinner draw fines rather than arrests. Everything has a price there, and the price is usually a secret.

Coin: 10 copper = 1 silver, 20 silver = 1 gold. Companions: texture/the-seas.md, texture/terandria.md.

## Approach
- Ships from ports like Belan's South Harbor cross storm and serpent water into a calm, sunlit bubble round the isle; captains check every face against a magic list and forbid spells aboard (Interlude – Wistram Days Pt. 1).
- A white stone dock and a long stair to metal double doors; outside, one tower burns, one is overgrown with plants, one leaks blue smoke, a wing is frozen under vines (Pt. 1; Interlude – Blackmage).
- Pirates in red bandanas prey on the crossing (Pt. 5).
- Shipboard dinner: hard biscuits, salted cod, cheese and butter (Pt. 1).
- Students arrive with lye soap, a toothbrush and spare clothes; intakes come several times a year, the spring one in shiploads (Pt. 1; Interlude – Blackmage).

## Inside
- Larger than outside, no signs or maps; seven-way crossings; mage-lights dim at night; windowless halls that never see sun (Pt. 1–3).
- Libraries, one with a pool and waterproofed books; secret rooms opened by swapping enchanted books (Pt. 3).
- Locks of iron keys, spoken names or stones; practice rooms with glowing door-stones showing who is inside; magical bathrooms; an open-sky plaza with grass and trees indoors (Pt. 1, Pt. 3, Pt. 6).
- Golems of every kind guard stairs, mop, carry books, dishes and mana crystals, cook, and strip the dead to bone in the catacombs (Pt. 1–3, Pt. 7; Interlude – Blackmage).
- Cognita gives each intake the same three rules in the same words every year: never enter the high or low reaches unaccompanied, never attack or block a Golem, ask before casting an area spell (Interlude – Blackmage).
- A message board by the dining hall (Pt. 3). Combat mages blast boulders by the pier at dawn (Pt. 6).

## Food and drink
- Quiches, eggrolls, cold cuts, cottage cheese; the Sand Tumbler (Pt. 1, Pt. 4).
- Golems and hired [Chefs] cook for thousands in the great hall at mixed furniture under floating lights (Pt. 1; Interlude – Blackmage).
- The high table is for the highest-level mages, and an upstart who sits there is hexed; older mages keep expensive wooden tables served by a stone Golem (Pt. 6; Interlude – Blackmage).
- Lunch can run six hours into dinner; parties with free drink are common; three days of celebration follow the trials (Pt. 2, Pt. 3, Pt. 5).
- Enchanted cooking is rare even here (Pt. 3).

## Money
- A trial month 20 gold; under a tenth of applicants pass (Pt. 1, Pt. 5).
- Secrets and favours trade as a second currency through brokers, enforced by truth spells and reputation; spell and class requirements and hidden library locations are worth most (Pt. 2).
- Duels in the corridors for money, pride or a found wand; Wistram sells recordings of scried battles as "movies", on new movie crystals, and in 5621 broadcast the Titan's yearly game to the world, sending lip-readers' prices soaring (Pt. 5; 5.08, 6.21 D, 6.22 D).
- Its bounties cannot be bought off with coin (6.59).
- Adventurers with a Wistram mage on the team mind what they say near her, for fear of who is listening (6.16).
- Pirates count its waters among the worst to raid (Interlude – Rufelt).

## Dress and manner
- Robes, often stained; faction membership kept secret (Pt. 1, Pt. 5).
- Spell-brawls are not crimes: offenders are hexed or fined unless they meant real harm; the worst fights break out at dinner (Pt. 7; Interlude – Blackmage).
- Full names are guarded, since a name can be used to scry (Interlude – Blackmage).
- Many Dullahans, Centaurs and polite Selphids; few Minotaurs or half-Elves; no Gnolls (Pt. 3).
- The great hall is dressed for each spring's ships (Pt. 5; Interlude – Blackmage).

## More of the isle
- The weather spell that keeps the calm bubble has not changed in about a hundred years; towers of every style, one ever burning (the Everburning Tower of Rais), one frozen, the top lost in mist; rooms that change their look (8.04 T, 8.40 CTV, 8.61).
- Fourteen libraries, the Comfy Library among them with the best couches; the Somela Corridor opens music rooms to anyone who whistles a decent tune; a hallway of sandstone tiles that reverse gravity, used to prank new students; a Shortcut Balcony whose walkway extends three hundred feet over the sea; a mana-void room that serves as a jail; mana-dense elemental rooms below; self-incinerating toilets; lights that are [Light Sconce] spells recast every few days (8.04 T, 8.12 T, 8.62 K).
- Hidden hallways open to keys, phrases or conditions: Amerys's prison lay behind a Creler mural, past an Ullsinoi fog maze of trapped tiles; the Earthers kept a passphrase suite unknown to the Archmages, with a concert room, karaoke, a game room and prayer rooms (8.12 T, 8.62 K, 8.63 K).
- The great hall was first a ritual room; its crystal floor over raw mana carries spells like [Grand Teleportation] (8.61).
- Wistram remade chocolate after testing a hundred Balerosian plants; Ashfire Bee honey is a luxury (8.12 T).
- Secrets come small, medium, big, grand, or "spent" once known (8.04 T).

## Factions and teaching under Eldavin, summer 5621
- Factions: the Libertarians, mostly Human, "Terandria's party", under Viltach; the Revivalists, many of them Dullahans, under Nailihuaile; Qua-Baleros, the Balerosian bloc; the Centrists; the Ullsinoi, illusionists with an eye sigil, pranksters who turn deadly when serious; and from 5621-7-9 Terras, founded by Eldavin and Valeterisa and named for Earth, under the sign of two overlapping worlds, which by late summer held the majority (8.04 T, 8.06 RT, 8.40 CTV, 8.43, 8.62 K, 8.72).
- Eldavin taught in four stages, Foundation, Acquisition, Materialization and Theorization; capacity is stretched by drawing mana in dense rooms until the nose bleeds, under a Grand Magus's watch; he taught five styles of [Fireball], and the old compression style now counts as outdated (8.04 T, 8.12 T).
- Most first-years learn [Detect Truth] or [Detect Lie]; the old custom of casting at an Archmage to get attention ended under Zelkyr (8.04 T).
- The Earthers were shared out among factions, and their devices kept from Terras (8.12 T).
- On 5621-8-19 Eldavin was named Archmage of Memory in a ceremony broadcast to the world; Wistram voted to censure Ailendamus, and Terras's Magearmor students flew to war in enchanted armour. Two days later the Earthers broke out, pirates sacked the halls for the first time in over eight thousand years, and Archmage Nailihuaile died; afterwards the Ullsinoi seized the communications room and sent [Message]s free (8.61, 8.64 K, 8.70 E, 8.78 F).


===== FILE: texture/witches.md =====
# The Wandering Inn — texture: Witches
type: universe | src: canon | last: s0000 | tags: texture, witches, covens, hats, crafts, familiars, curses, riverfarm, izril, terandria, hunters, customs, greetings, tea

Witches are loners who gather in covens by pact and promise. Each has a craft, a passion that is the root of her magic, tea or stitching or crows or justice, and each wears a hat she will not take off, because a [Witch] does not change. They take and give, draw power from what people feel, keep old rites and grudges, and are hunted more every year in Izril.

Companions: texture/riverfarm-and-the-countryside.md, texture/terandria.md, texture/humans-of-izril.md.

## Hats and dress
- The pointed hat is essential: refusing to part with it is refusing to change, and a witch who keeps it says she remains a [Witch] (6.34 E, 6.36 E, 6.40 E).
- A hat holds more than a head: a witch stores harvested feelings under it, and one sewn by the Stitch Witch stopped a fireball (6.41 E). Bandits covet a witch's hat as worth gold (6.41 E).
- When a witch is murdered, her hat is sent by ritual to six others (6.37 E).
- Robes and pointed hats of every colour, a green hat, a red one, a grey one decked with flowers; Belavierr's vast near-black blue hat and robes hard as steel that flicker between plain, tattered and embroidered with skulls, wheat and crests (6.37 E, 6.47 E).

## Greetings and etiquette
- Witches greet by tipping their hats ("I tip my hat to thee") and never curtsey; they are addressed as Witch and the name, Witch Califor; in a coven the youngest greets first and the eldest last (6.37 E).
- A traveller claims hospitality and sanctuary "by my hat"; a witch claims ground "by craft and on my hat" (6.37 E).
- Farewell: "I will speak your name" (6.46 E). A Terandrian witch bids "a fair morning"; a younger one says "Wotcha" (6.37 E, 6.40 E).
- A saying passed from teacher to apprentice: do nothing you will regret, and die with no more regrets on your hat (6.41 E).
- A witch's grudge binds the rest: no [Witch] will shelter or aid the one it names (6.46 E).
- Witches who swear do so by fingers and the dead, or by the hat (6.36 E, 6.43 E).

## Crafts and power
- Each craft is a passion, and may change, but only in earnest: tea, tonics and calm; rhyming charms and crows; chanted charms that feed on fear and loathing; stitching and weaving; teaching (6.40 E, 6.41 E, 6.43 E).
- Their power comes from grudges, death, life, the moons and significance, most of all from emotion, fear, hatred, grief and desperation, while envy and small grudges are weak; what is given willingly is worth more than what is stolen; age is strength (6.40 E, 6.43 E, 6.44 E, 6.45 E).
- Places of power are ley lines, cairns and gravesites, fewer as civilisation spreads; a grand working wants the moons and such a place, sympathy, sacrifice, emotion and ritual, blood offered and the coven chanting in unison, and still it is weak beside an Archmage's magic (6.45 E, 6.46 E).
- A coven can hold a dying woman with its stares and pull her back with harvested feeling (6.45 E).
- To curse someone a witch needs hair or a possession; a witch's death-curse is feared by everyone; banishing a thing three times is an old rite that works (6.40 E, 6.44 E, 6.45 E).
- Ghosts and spirits have grown rare because the land of the dead is empty, and that weakens [Witches], [Shamans] and [Summoners] alike (6.44 E).
- Familiars, crows and black cats, which do not make a witch a [Beast Tamer]; ordinary brooms do not fly, and few witches can fly at all, flight by talent burning their magic; some work crow magic close to necromancy and deny any [Necromancer] levels (6.34 E, 6.40 E, 6.45 E).
- A witch's cart can hold impossibly much, because the cart does not know it should not; a tea brewed with craft tastes wonderful where the same roots without it do not (6.41 E).

## Trade and danger
- Their services: brews, tonics, summonings, séances, and curses for hire (6.40 E, 6.47 E).
- A coven hired for a war asked 400 gold a witch; a crow witch takes four gold's worth of food for her flock whenever she asks (6.47 E).
- Witch-hunts are rising in Izril and bounties on witches are common; witches themselves hunt down a witch who kills a witch (6.40 E, 6.47 E).
- Witches helped the Five Families in their first invasion of Izril, toppling Drake cities and driving the Gnolls south (6.41 E).
- Terandria's [Witch Hunters] travel disguised in capotain hats and dark coats over light armour, a three-arrow badge, silver-tipped crossbow bolts and stones that warn of curses (6.43 E).
- Bystanders fear them: a drunk villager may kick over a witch's stew and call it poison (6.36 E).

## Covens and names
- Covens meet a few times a month; a coven head may call a member in by debt (6.40 E, 6.47 E).
- Great witches carry titles: the Stitch Witch, the Witch of Webs, Great Witch of Terandria; others are named for their craft, as the Tea Witch (6.37 E, 6.45 E).
- A tea witch's party: exquisite green tea in heirloom porcelain and biscuits at a street table, a calming Skill on everyone seated; a crow witch's tea comes in an acorn (6.37 E, 6.40 E, 6.43 E).

