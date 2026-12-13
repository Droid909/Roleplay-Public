# warhammer-40k library — core
Part of this universe's library for chat play. Each original file begins with a `===== FILE: <path> =====` line; paths match the folder version (`universes/warhammer-40k/<path>`).


===== FILE: universe.md =====
# Warhammer 40,000
type: universe | src: canon | last: s0000 | tags: grimdark, science-fantasy, tabletop, novels, horus-heresy

## Identity
Games Workshop's setting: the Warhammer 40,000 codexes and campaign books (from Rogue Trader 1987 to the 10th edition), Forge World's Horus Heresy books, and Black Library fiction: the Horus Heresy series (Horus Rising 2006 onward, 54 books), the Siege of Terra (10 books ending with The End and the Death), the Era Indomitus novels and the wider 40k shelf. A galactic human Imperium ruled in the name of an Emperor dying on the Golden Throne, beset by the warp's Ruinous Powers and by aliens. Canon tiers: the latest codex or campaign book; then the Black Library novels (the Heresy and Siege series rule the 31st millennium); then older editions and the roleplaying games (Dark Heresy, Rogue Trader) for texture. Depth: two eras, the Horus Heresy 30000–30021 and the 42nd millennium 40999–41112.

## Sources
1. https://en.wikipedia.org/wiki/<Page> — novel and edition synopses, release order (The Horus Heresy (novels), Warhammer 40,000). Works through WebFetch.
2. https://wh40k.lexicanum.com/wiki/<Page> — Lexicanum, cited wiki, the first word on dates, people and battles. Blocked to fetch; read it through WebSearch snippets (`lexicanum <page>`).
3. https://warhammer40k.fandom.com/wiki/<Page> — Fandom wiki, long narrative pages; WebSearch snippets only.

## Calendar
Terran Standard years of 365 days, Terran month names kept by the Administratum (calendar.json); dates are absolute years: Y = (millennium − 1) × 1000 + year, so 005.M31 is 30005 and 112.M42 is 41112.
The Imperial date is written check.fraction.year.M#. The **fraction** splits the year into 1000 parts: day of year × 1000 ÷ 365, rounded down, written in three digits; the year's last day is 000. The **check number** (0 on Terra to 9, a guess) says how sure the date is; scale in systems/imperial-dating.md.
Scene header: the ledger date with the year in Imperial form, `1 February 005.M31`. The full Imperial date (`0.087.005.M31`, off Terra `3.087.005.M31`) is what characters write and say, never the header. Worlds keep their own days and seasons (place entries). Warp travel slips time: a ship may arrive weeks or months off its reckoning, early or late, and logs are corrected against the nearest astropathic choir.

## Rendering
- **Address.** `my lord`, `sir`, `Lord Commander`, `Inquisitor`, `Magos`, `Sister`, `Commissar`. Astartes call each other `brother` and `brother-sergeant`, call a Primarch `my lord` or `my liege` and their own gene-father `Father`. Oaths and curses by the Emperor and the Throne: `Throne!`, `Emperor protects`, `by the Golden Throne`, `the Emperor knows`. Astartes fix Oaths of Moment to their armour with wax seals.
- **Tongues.** Low Gothic is everyday speech, written as plain English. High Gothic is the tongue of liturgy, law and nobility, given in Latinate phrases (`Ave Imperator`, `Imperator vult`) or reported in English as formal. Dialects are accents and borrowed words.
- **Vox.** Speech on the vox comes in a clipped line set off by a click and static: `Vox-click. "Hammer-Three, contact left, two hundred."` Call signs first.
- **Astartes.** Two and a half metres in power armour, half a tonne, moving with a hiss of fibre-bundle muscle and the whine of servos; footfalls crack tile. Voices come deep through helm grilles, flat and calm. Humans step aside unbidden.
- **Primarchs.** A head and more above their sons; the room bends to them. Their presence is felt in the chest, like weather; mortals weep, kneel or cannot look. Each has a voice and manner of his own (people files).
- **Weapons.** The bolter roars; its shell bursts inside the target. The lasgun cracks, smells of ozone, cauterises the wound black. Plasma screams, vents heat, can melt its wielder. The chainsword howls and snarls on bone. Power weapons crackle blue and part armour clean. Flamers gout sticking promethium.
- **Psykers and the warp.** Power arrives as cold, frost on metal, the smell of ozone and burnt hair, blood from the nose and ears, whispers just past hearing, lights guttering. Overreach brings Perils of the Warp. In the warp a ship lives inside its Gellar field; if the field flickers, things scratch at the hull and walk the decks. Daemons are wrong to the senses: too many teeth, the wrong colours, a voice heard inside the skull, rot or perfume.
- **Mechanicus.** Tech-priests speak binaric cant, rendered as bursts of machine noise or binary heard as chirps, then summarised; they praise the Omnissiah and the Machine God, anoint machines with sacred oils and recite litanies to wake machine-spirits. Servitors are lobotomised cyborgs, slack-faced, muttering their task.
- **Heresy era (30000–30021).** The Imperial Truth: no gods, religion outlawed; the Emperor is a living man who walks among his sons. Remembrancers travel with the fleets to record the Crusade. Legion ranks: legionary, sergeant, captain, Chapter Master, Lord Commander, Primarch. Librarians stand down after Nikaea (30001).
- **M42 (40999–41112).** The Imperial Cult is law and the Ecclesiarchy is everywhere: the Emperor is God. The Great Rift glows across the night sky of half the galaxy. Guilliman has returned; Primaris Marines fight beside the Firstborn.
- **Numbers.** Distances, counts, dates and odds come from people (a sergeant, an auspex reading, an adept), never from narration.
- **Ships.** Imperial ships carry a type and a name, the name italic: the battle-barge *Vengeful Spirit*.

## Peoples
- **Humans**: trillions on a million worlds; most never leave their own; the tithe and the Administratum rule their lives.
- **Abhumans**: Ogryns (huge, dim, loyal heavy troops); Ratlings (small, crack snipers, thieves); Squats, in M42 the Kin of Votann (stocky, clone-born, mercantile, cold to the Imperium); Navigators (warp-eyed mutant houses who steer ships through the warp).
- **Psykers**: taken by the Black Ships; sanctioned or burned.
- **Astartes**: gene-forged Space Marines; eighteen Legions, later a thousand Chapters.
- **Primarchs**: the Emperor's twenty gene-sons; two lost before the Heresy, nine turned traitor.
- **Aeldari**: ancient, graceful, dying; Craftworlds, Drukhari of Commorragh, Harlequins, Ynnari (M42).
- **Orks**: green, brutal, numberless, cheerful at war.
- **Necrons**: undying machine-dynasties waking from tombs.
- **Tyranids**: devouring hive fleets from beyond the galaxy.
- **T'au**: young caste-ordered empire of the Eastern Fringe.
- **Chaos**: the four gods (Khorne, Nurgle, Tzeentch, Slaanesh), their daemons, and the traitors.

## Geography
- The Imperium spans the galaxy in five Segmentums: Solar (centre, around Terra), Obscurus (north, the Eye of Terror and Cadia), Pacificus (west), Tempestus (south), Ultima (east, the largest, with Ultramar and the Eastern Fringe).
- Terra: Throneworld, the Imperial Palace across the Himalazia, the Golden Throne; Mars, the Mechanicus homeworld; Sol is the Imperium's heart.
- The Astronomican: the Emperor's psychic beacon, by which Navigators steer.
- The Eye of Terror: warp storm of the Eldar Fall, beside Cadia; the traitor Legions' home. The Maelstrom: a smaller storm close to Sol, a pirate haunt.
- Ultramar: the Ultramarines' five hundred worlds around Macragge, in Ultima; beyond it the Eastern Fringe, facing T'au and Tyranids.
- From 40999 the Great Rift (Cicatrix Maledictum) tears from the Eye across the galaxy: south of it Imperium Sanctus, under the Astronomican; north of it Imperium Nihilus, cut off and dark.

## Naming
Rules in universe_naming.md; texture in universe_texture.md; roll tables in generator.md.

## Register
Grimdark, grounded and unsoftened. Death is cheap and anonymous; worlds burn by order. Faith is fierce and often cruel; heresy is death. Guardsmen keep gallows humour; Astartes, grave ritual dignity; zealots preach and burn. Swearing: `frak`/`frag`, `Throne`, `Emperor's teeth`, `warp take it`, `groxshit`; Guardsmen say `lasgun` and `flashlight`, `ration-brick`, `the Emperor protects`. Death is final; Chaos makes worse things of the dead.


===== FILE: calendar.json =====
{
  "name": "Terran Standard reckoning (the Imperial calendar: Terran years, each divided by the Administratum into 1,000 fractions)",
  "months": [
    {
      "name": "January",
      "days": 31
    },
    {
      "name": "February",
      "days": 28
    },
    {
      "name": "March",
      "days": 31
    },
    {
      "name": "April",
      "days": 30
    },
    {
      "name": "May",
      "days": 31
    },
    {
      "name": "June",
      "days": 30
    },
    {
      "name": "July",
      "days": 31
    },
    {
      "name": "August",
      "days": 31
    },
    {
      "name": "September",
      "days": 30
    },
    {
      "name": "October",
      "days": 31
    },
    {
      "name": "November",
      "days": 30
    },
    {
      "name": "December",
      "days": 31
    }
  ],
  "seasons": [],
  "weekdays": [],
  "times_of_day": [
    "dawn",
    "morning",
    "midday",
    "afternoon",
    "evening",
    "night"
  ],
  "format": "{day} {month} {year}",
  "epoch_note": "Years are absolute Terran years: Y = (millennium - 1) x 1000 + year-in-millennium, so 005.M31 is 30005, 999.M41 is 40999 and 000.M42 is 41000. Terran Standard year of 365 days, no leap days. Scene headers are the ledger date with the year in Imperial form (1 February 005.M31). The in-world written form is the Imperial date: check number, year fraction (001-000: day of year x 1000 / 365, rounded up), year-in-millennium, millennium, e.g. 1 February 30005 -> 0.087.005.M31. Month names are the Administratum's Terran ledger months, kept on Terra and in fleet logs; most worlds keep their own local days and seasons, recorded in their place entries."
}


===== FILE: generator.md =====
# Generator — Warhammer 40,000
type: dossier | src: canon | last: s0000 | tags: generator, naming, prices, worlds, ships, npcs, regiments, chapters, warbands, cults, encounters
one-line: quick rules and tables for inventing names, prices, worlds, ships, regiments, Chapters, cults and stock NPCs that fit every era played, M30–M31, M32–M36, late M41 and M42

Use it for whatever canon leaves unnamed. Pick from a table or roll on it, then record the result as fact in the campaign's save. Elsewhere in the library:
- `universe_naming.md`: the short naming rule per culture, Legion and race. The full banks are in `generator/names-*.md`.
- `universe_texture.md`: foods, sounds, sayings per kind of world and life.
- `systems/money-and-tithes.md`: the throne, scrip, the tithe and its grades, and the late-M41 price list. `generator/prices.md` extends it by era.
- `systems/voidships.md` and `systems/warp-travel.md` (with `systems/warp-travel/routes-and-times.md`): ship classes, crews, transit times. Never work a journey out from light-years.
- `systems/ranks-and-address.md` and its folder: ranks and forms of address for every service.
- `systems/vehicles-and-war-engines.md`, `systems/arms-and-armour.md`: kit and war engines.
- `systems/law-and-heresy.md`, `systems/psykers-and-the-warp.md`: what gets people burned.
- `timeline.md`: which era is which, and its period files.

## The four eras at a glance
| era | years | who rules | the feel |
|---|---|---|---|
| Great Crusade and Heresy (M30–M31) | 29798–30021 | the Emperor in person, then the war of his sons | Imperial Truth, no gods, remembrancers and iterators, Legions of 100,000; after 30005, brother against brother |
| The long age (M32–M36) | 30022–35999 (M37–M40 use the late-M41 tables, worn a little less) | the High Lords of Terra | Codex Chapters, a young Inquisition and Ecclesiarchy, the War of the Beast, Nova Terra, the Age of Apostasy |
| Late M41 | 40998–40999 | the High Lords, ten thousand years on | every institution old and rotten, Black Crusades, Tyranids, T'au, Necrons; Cadia about to fall |
| M42, the Era Indomitus | 41000–41112 | Guilliman as Lord Regent | the Great Rift splits Sanctus from dark Nihilus; Primaris Marines; the Indomitus Crusade |

## Prices quick table
The throne is 12 pennies. Late-M41 prices, on an ordinary Imperial world, agreeing with `systems/money-and-tithes.md`. Scale by era: **M30–M31** everyday ×¼, weapons ×½; **M32–M36** everyday ×½, weapons ×¾; **M42 Sanctus** goods by ship ×1.5; **M42 Nihilus** barter. Black market: military goods 2×, 4× under martial law, bolt weapons 5×.
| item | price |
|---|---|
| canteen meal of corpse-starch and recaf | 1 throne |
| good tavern meal with wine | 3 thrones |
| pack of lho-sticks / bottle of cheap amasec | 1 / 5 thrones |
| hab-flop bunk / starport hostel room | 6 pennies / 3–10 thrones |
| hive labourer's month / Guardsman's month | 30 / 25 thrones |
| autogun / lasgun with two packs | 50 / 100 thrones |
| bolt pistol / chainsword | 500 / 300 thrones |
| hand vox / field vox-caster | 40 / 300 thrones |
| minor augmetic / Mechanicus-blessed limb | 500–1,500 / 4,000 thrones |
| one warp hop, steerage / cabin | 100 / 1,000 thrones |
| bribe for a hive enforcer / dock official | 5–20 / 50–200 thrones |
Full tables, wages and Nihilus barter: `generator/prices.md`.

## Quick rules for inventing things that fit
1. Everything is old. A gun has a name and a history; a ship is older than the sector; a rite exists for every machine.
2. Nobody knows how anything works. The Mechanicus prays; the Guard follows the Primer; nobody asks why.
3. The Imperium is huge and slow. Messages take months, records are wrong, and a decision on Terra arrives a century late.
4. Every world has something wrong (`generator/worlds-trouble.md`) and a cult nearby (`generator/warbands-and-cults.md`).
5. Life is cheap. Thousands die for a ridge; a world dies for a tithe error.
6. In M30–M31 there are no gods: no Ecclesiarchy, no Sisters of Battle, no Inquisition, no commissars. Faith is secret and illegal; the Emperor walks among men.
7. From M32 the Emperor is God and the Ecclesiarchy is everywhere; heresy is death.
8. Astartes are few and terrible. A company can take a world; mortals step aside and pray.
9. Xenos are hated and feared. A human who trades with them is a traitor, unless he holds a Warrant.
10. Chaos is always near: a whisper, a dream, a strange mark. It promises exactly what you want.
11. In M42 the Rift glows in half the sky. In Nihilus, worlds have been alone for a century and do not know if the Emperor lives.
12. Names carry rank and history. Use the full title once; after that people use the short form.

## A world in one roll (d6)
| d6 | type | trouble | who rules | what is in orbit |
|---|---|---|---|---|
| 1 | hive | the tithe is due and short | an old noble house | a Navy picket of two frigates |
| 2 | agri | a cult has the water | a guild council | a tithe-barge, loading |
| 3 | forge | an archeotech find | a magos | a Mechanicus ark |
| 4 | feral | xenos raiders | a tribal king under a governor | nothing |
| 5 | shrine (M32 on) / civilised | a saint preaches | a cardinal | pilgrim ships by the hundred |
| 6 | fortress or death | the regiment has deserted | a military governor | a Chapter strike cruiser |
Full tables: `generator/worlds.md`.

## Dossier
- `generator/names-imperial.md`: humans by world and calling, regiment names by era, Ecclesiarchy, Sororitas, Administratum, Inquisitors.
- `generator/names-astartes.md`: Marines by recruiting culture (Cthonian to Deliverance), titles and epithets, naming a new Chapter.
- `generator/names-mechanicus.md`: tech-priests, skitarii, servitors, Titans and Legios, Knights and houses, forge worlds.
- `generator/names-xenos.md`: Aeldari, Drukhari, Harlequins, Orks, T'au, Necrons, Votann, Tyranid hive fleets.
- `generator/names-chaos.md`: renegades, warbands, daemons, cults, traitor regiments and Dark Mechanicum.
- `generator/worlds.md`: world types, tithe grades by type, population and governance, sector and world naming, by era.
- `generator/worlds-trouble.md`: d100 "what's wrong on this world", with era tables.
- `generator/ships.md`: Navy classes by era, naming, merchants, rogue traders, Astartes, Mechanicus, xenos and Chaos ships, a d12 feel-aboard table.
- `generator/npcs.md`: sixteen stock characters by role and era with look, voice and want; d20 quirks.
- `generator/prices.md`: coin by era, everyday, arms, bodies and passage, wages, black market, Nihilus barter.
- `generator/regiments-and-chapters.md`: build a Guard or Army regiment, a Chapter or Legion force, a Titan Legio, a Knight house.
- `generator/warbands-and-cults.md`: build a traitor warband, a cult, a Genestealer Cult or a traitor regiment.
- `generator/encounters.md`: d20 "what's happening now" for hives, voidships, countryside, cities and war zones.
- `generator/encounters-rumours.md`: d20 rumours per era and d20 complications.


===== FILE: universe_naming.md =====
# Naming — Warhammer 40,000
type: dossier | src: canon | last: s0000 | tags: naming, imperium, astartes, legions, mechanicus, xenos, chaos, ships
one-line: how names are formed per culture, Legion homeworld, institution and xenos race, with ship names; texture banks are in universe_texture.md

## Imperial humans
- **Terran and Imperial**: old Earth names worn down or Latinised, one or two given names and a family or world name: `Gregor Eisenhorn`, `Ciaphas Cain`, `Ibram Gaunt`, `Sebastian Thor`, `Lucius Vane`. Common folk often carry a single name and a trade or hive tag. Nobility stack names and titles: `Lord Governor Ansel Marr-Kaleth of Tarsus`.
- **Hive worlds**: short, hard, often a nickname plus a house or gang: `Kal Jerico`, `Mad Donna`, `Vex Hadde`; underhivers go by deeds (`Two-Knives`, `Stubber Joss`). Names of hive and house: Necromunda's Houses Escher, Goliath, Orlock, Van Saar, Delaque, Cawdor.
- **Guard regiments**: world, number, nickname: `Cadian 8th`, `Tanith First-and-Only`, `Death Korps of Krieg 143rd`, `Catachan 2nd "Green Devils"`, `Valhallan 597th`, `Mordian Iron Guard`. Cadians carry clipped names (`Ursarkar Creed`, `Jarran Kell`); Krieg troopers go by number and rank; Catachans by brutal nicknames (`Sly Marbo`).
- **Inquisitors**: a full name and their Ordo (Hereticus, Xenos, Malleus): `Inquisitor Lord Gideon Ravenor of the Ordo Xenos`; acolytes and interrogators by surname.
- **Sororitas**: a saint's name or a virtue-flavoured given name and order: `Sister Celestine Amara of the Order of Our Martyred Lady`; orders are named for saints and relics (Our Martyred Lady, the Valorous Heart, the Bloody Rose, the Ebon Chalice, the Argent Shroud, the Sacred Rose). Canonesses add their title: `Canoness Veritas Morvenn Vahl`.
- **Navigator houses**: ancient dynastic names, Latinate or eastern: `House Belisarius`, `House Castellan`, `House Benetek`, `House Yeshar`; a Navigator gives a personal name and the house (`Navigator Ilvane Belisarius`); the house head is the `Novator`.
- **Mechanicus**: a rank, a name in Latin or Greek with machine overtones, and a number or designation: `Archmagos Dominus Belisarius Cawl`, `Fabricator-General Kelbor-Hal`, `Magos Reductor Vholt-Aleph`, `Tech-priest Enginseer Ostro-7`. Skitarii take serial codes (`Alpha Kr-Vex/9`); servitors are a function and a number (`Servitor 23-Lift`). Forge worlds name their units by hexadecimal or binary-flavoured codes.
- **Ecclesiarchy and Commissariat**: `Confessor`, `Cardinal`, `Preacher`, `Commissar` before the surname: `Commissar Yarrick`, `Confessor Thrane`.

## Astartes by Legion homeworld
Brothers are named `Brother <name>`; veterans gain epithets (`the Lion`, `Stormcaller`, `Ironhand`).
- **Ultramarines (Ultramar)**: Latinate and Greek: `Marneus Calgar`, `Varro Tigurius`, `Cato Sicarius`, `Aethon Galatan`; Heresy: `Remus Ventanus`, `Aeonid Thiel`.
- **Space Wolves (Fenris)**: Norse, with deed-names: `Bjorn the Fell-Handed`, `Ragnar Blackmane`, `Ulrik the Slayer`, `Haldr Spearbreaker`; Heresy: `Bror Tyrfingr`, `Amlodhi Skarssen Skarssensson`. Russ's Rout is the Vlka Fenryka.
- **White Scars (Chogoris)**: Mongol and Turkic, with titles: `Jaghatai Khan`, `Shiban Khan`, `Jubal Khan`, `Kor Yesugei`, `Kor'sarro Khan`; `khan` means a commander, `noyan-khan` a high lord.
- **Night Lords (Nostramo)**: hard old-European names: `Konrad Curze`, `Talos Valcoran`, `Sevatar`, `Uzas`.
- **Sons of Horus / Luna Wolves (Cthonia)**: Terran and Cthonian gang names: `Ezekyle Abaddon`, `Garviel Loken`, `Horus Aximand`, `Tarik Torgaddon`, `Falkus Kibre`.
- **Word Bearers (Colchis)**: Semitic-flavoured: `Lorgar Aurelian`, `Erebus`, `Kor Phaeron`, `Argel Tal`, `Marduk`.
- **Death Guard (Barbarus)**: blunt, grim names: `Mortarion`, `Calas Typhon` (later Typhus), `Nathaniel Garro`, `Ignatius Grulgor`.
- **Emperor's Children (Chemos)**: elegant, aristocratic: `Fulgrim`, `Lucius`, `Eidolon`, `Fabius Bile` (born Fabius), `Saul Tarvitz`.
- **Thousand Sons (Prospero)**: Egyptian and Greek: `Magnus`, `Ahzek Ahriman`, `Khalophis`, `Hathor Maat`, `Phosis T'kar`.
- **World Eaters (Nuceria)**: Terran recruits, harsh short names: `Angron`, `Khârn`, `Kargos`, `Lotara Sarrin` (fleet).
- **Iron Hands (Medusa)**: clan names: `Ferrus Manus`, `Gabriel Santar`, `Shadrak Meduson`, `Kardan Stronos`.
- **Salamanders (Nocturne)**: Afro-Mediterranean: `Vulkan`, `Tu'Shan`, `Vulkan He'stan`, `Artellus Numeon`, `Xavier`.
- **Dark Angels (Caliban)**: knightly European: `Lion El'Jonson`, `Luther`, `Azrael`, `Corswain`, `Zahariel`.
- **Blood Angels (Baal)**: Latin and Hebrew-sounding angelic: `Sanguinius`, `Dante`, `Mephiston`, `Raldoron`, `Azkaellon`, `Lemartes`.
- **Iron Warriors (Olympia)**: Greek: `Perturabo`, `Warsmith Honsou`, `Forrix`, `Kroeger`.
- **Imperial Fists (Inwit, Terran recruits)**: Germanic and Terran: `Rogal Dorn`, `Sigismund`, `Fafnir Rann`, `Maximus Thane`, `Pedro Kantor` (Crimson Fists).
- **Raven Guard (Deliverance)**: short and plain: `Corvus Corax`, `Kayvaan Shrike`, `Branne`.
- **Alpha Legion**: every member answers to `Alpharius`; field names are aliases (`Herzog`, `Arkos`).
- **Primaris**: named as their Chapter's homeworld culture; those made from Terran or Martian stock carry Latin names.

## Xenos and Chaos
- **Aeldari**: flowing, apostrophised: `Eldrad Ulthran`, `Iyanna Arienal`, `Taldeer`, `Yvraine`. Aspect Warriors take battle-names; Exarchs a title (`Karandras`). Craftworlds: Ulthwé, Biel-Tan, Iyanden, Saim-Hann, Alaitoc.
- **Drukhari**: sharp, sibilant: `Asdrubael Vect`, `Lelith Hesperax`, `Urien Rakarth`. Kabals: the Black Heart, the Poisoned Tongue.
- **Orks**: blunt Cockney nouns and boasts: `Ghazghkull Mag Uruk Thraka`, `Nazdreg`, `Snikrot`, `Grotsnik`; titles `Warboss`, `Big Mek`, `Painboy`. Grots: `Gretchin` with pipsqueak names.
- **T'au**: caste, rank, sept, then personal name, hyphenated: `Shas'o Vior'la Shovah Kais Mont'yr` (`Commander Farsight`); castes Shas (fire), Kor (air), Por (water), Fio (earth), Aun (ethereal); ranks `'la` to `'o`; septs T'au, Vior'la, Sa'cea, Dal'yth, Bork'an.
- **Necrons**: old Egyptian-flavoured names and long titles: `Imotekh the Stormlord`, `Trazyn the Infinite`, `Szarekh, the Silent King`, `Anrakyr the Traveller`; dynasties Sautekh, Nihilakh, Szarekhan, Mephrit.
- **Tyranids**: unnamed; hive fleets take Imperial names (Behemoth, Kraken, Leviathan); bioforms by role (`Hive Tyrant`, `Lictor`).
- **Daemons**: true names are secrets and weapons; common names are titles or harsh syllables: `Ka'Bandha`, `Kairos Fateweaver`, `Ku'gath Plaguefather`, `Shalaxi Helbane`, `Skarbrand`.
- **Chaos Space Marines**: Legion names kept, epithets added: `Abaddon the Despoiler`, `Huron Blackheart`, `Kharn the Betrayer`.

## Ships
- **Imperial Navy**: virtue, deed or saint: *Emperor's Wrath*, *Indomitable*, *Vigilant Sentinel*, *Saint Thor's Mercy*.
- **Legion and Chapter**: wrathful or martial: flagships and battle-barges *Vengeful Spirit*, *Phalanx*, *Red Tear*, *Macragge's Honour*, *Eternal Crusader*; frigate *Eisenstein*.
- **Mechanicus**: Latin and hymnal: the Ark Mechanicus *Speranza*, *Omnissiah's Grace*.
- **Chaos**: corrupted old names or new dread ones: *Terminus Est*, *Planet Killer*, *Conqueror*.
- **Aeldari**: poetic: *Flame of Asuryan*. **Orks**: brute boasts: *Da Kroozer*, *Gork's Rok*.


===== FILE: universe_texture.md =====
# Texture — Warhammer 40,000
type: dossier | src: canon | last: s0000 | tags: texture, hive-world, forge-world, astra-militarum, voidship, terra, mars, chaos, money
one-line: texture banks per kind of world and life: foods, trades, materials, weather, sayings, sounds, prices

## Money
- Throne Gelt, coins called `thrones` (stamped with the Golden Throne or a skull), and credit chits on data-slates; many worlds keep local scrip (Necromunda's guilder credits). Barter in ammunition, lho-sticks and ration bricks among soldiers.
- Prices in a Calixis Sector hive: a meal in a hive tavern 1–2 thrones; a bottle of rotgut 3; a night in a hab-flop 2; a stub revolver 30; a lasgun 75 to 150; a month's labourer's wage 30–60; a flak vest 50; a chainsword 300; a bolt pistol 500 and up; passage off-world on a merchant hulk a year's wages; a servitor several thousand.

## Hive world (Necromunda, Armageddon's hives, Tarsus)
- Kilometres-high spires of rockcrete and plasteel, nobles at the top in clean air, billions crammed below in habs, the underhive a ruined sump of old levels.
- Food: corpse-starch (recycled protein, everyone knows what it is made of), nutrient paste, algae cakes, synth-caf, recaff, sump-rat on a skewer; drink: Wild Snake, second-best, distilled fungus spirit.
- Trades: manufactorum shift-workers, ash wastes caravaneers, water guilders, enforcers (Arbites above, precinct proctors below), scavvies, gangers, Ecclesiarchy preachers, rogue doctors.
- Sounds and air: shift-sirens, chanting from shrines, the thud of hammers, dripping condensate, acid rain on the outer walls, smog that stings the eyes; you breathe what a million lungs breathed first.
- Sayings: `Down-hive you're born, down-hive you die`; `the Emperor sees, the guilders count`.

## Forge world (Mars, Ryza, Lucius, Metalica)
- Planets of manufactoria and smelters, oceans of slag, red-black skies, toxic air; workers in rebreathers, tech-priests in red robes.
- Sounds: binaric chant from vox-grilles, ceaseless hammering, the hymnal drone of turbines, incense of machine oil and sacred unguents.
- Life: labour-indentured menials who rarely see a sky, servitors on every line, Skitarii patrols, Titan Legions housed in god-sized hangars, the Cult Mechanicus's twelve-hour litanies.
- Mars: Olympus Mons and the Fabricator-General's seat, the Noctis Labyrinth, the Ring of Iron in orbit, red dust in everything.

## Agri world
- Endless grain, grox herds, harvest machines the size of hab-blocks, sparse towns with a single chapel; nearly all yield goes to the tithe ships; famine follows a missed harvest and an unpaid tithe. Grox steak, bread, ale and grain gruel; peasants who have never seen a lasgun until the Guard come.

## Feral and death worlds
- Feral: tribes with spears and blackpowder, the Imperium a sky-god whose priests come for tithe-children; Fenris and Chogoris breed Astartes. Ice, fire-wine, mead, raw meat, oaths kept.
- Death worlds (Catachan, Baal Secundus, Nocturne): everything bites or burns; Catachan's jungle kills with plants, the fanged Catachan devil, fever. People there are huge, scarred and laconic.

## Shrine world and Terra
- Shrine worlds (Ophelia VII, Holy Terra's pilgrim routes): cathedral cities, pilgrims in their millions, flagellants, relic-sellers, reliquary bones, endless bells and choirs, beggars dying on the steps, preachers screaming in the plazas.
- Terra: the Imperial Palace spans the Himalazia, the rest an endless hive of Administratum clerks and pilgrims; the Astronomican's choir of ten thousand psykers burns out a thousand a day; bureaucracy so vast that messages take centuries; the air tastes of ash and incense.

## Voidship life
- A battleship is a city of tens of thousands: officers on the bridge, press-ganged ratings below, hereditary gun-deck crews who never leave, Navigator's sealed spire, astropaths' choir, the Gellar field's hum.
- Food: ration packs, protein slabs, recycled water, contraband amasec for officers. Bilge-rats, recaf, lho-smoke in the berths.
- Sounds and smells: recycled air metallic and sour, the deep throb of plasma drives, vox-chimes calling watches, klaxons at warp translation; during warp transit, nightmares, whispering in the walls, crew who go mad.

## Guard trench
- Mud, frostbite, flak armour that stops shrapnel and little else, lasgun power packs recharged in a fire, rats, trenchfoot, the Commissar's bolt pistol behind you.
- Food and comfort: ration bricks (`the brick`), tinned grox, recaff, lho-sticks, amasec when you can steal it, letters from home months late. Gear blessed by the regimental priest; the Imperial Infantryman's Uplifting Primer in every pack.
- Slang: `flashlight` (lasgun), `frakking`, `groxshit`, `fragged` (killed), `the Emperor's mercy` (a killing shot), `back of the line` (the Commissar). Gallows humour about counting the dead; `Emperor protects, and so does my armour`.

## Legion fortress-monastery
- Bastions carved from mountains and moons (the Fortress of Hera on Macragge, the Fang on Fenris, the Rock of the Dark Angels): vaulted chapels lined with battle-honours and the ashes of the fallen, Chapter serfs in thousands, Apothecarion and Reclusiam, training cages ringing with blades, banners centuries old, thin-aired silence broken by liturgy and the clang of armoured boots.

## Chaos warship
- Hulls grown over with flesh and bone, iron spikes, bodies chained on hulls; corridors lit by guttering red; slaves in chains, cultists in tattered robes, mutants; walls that weep and whisper; the reek of rot and incense; daemon engines straining at their bindings; the screams never stop.


===== FILE: generator/_index.md =====
# Index — generator
type: index | src: canon | last: s0000 | tags: warhammer-40k, generator
<!-- one line per entry: file | aliases | one-line summary | tags | last:sNNNN -->
encounters-rumours.md | rumours, complications, tavern talk | d20 rumours for each era and a d20 complications table | generator, rumours, complications | last:s0000
encounters.md | encounter tables, what's happening now, hive scenes, voidship scenes, war zone | d20 tables of what is happening now in hives, voidships, countryside, cities and war zones, with era swaps | generator, encounters | last:s0000
names-astartes.md | Space Marine names, Legion names, Chogorian, Fenrisian, Nostraman, Medusan, epithets, new Chapter names | Marine name banks by recruiting culture, titles and epithets, patterns for naming a new Chapter | generator, naming, astartes | last:s0000
names-chaos.md | warband names, daemon names, true names, cult names, renegade epithets, traitor regiments | naming renegades, warbands, daemons, cults and traitor forces by era and god | generator, naming, chaos | last:s0000
names-imperial.md | human names, hive names, noble names, void-born, regiment names, Sororitas names, Inquisitor names, Administratum clerks | naming Imperial humans by world and calling, Army and Guard regiments by era, church, clerks and Inquisitors | generator, naming, imperium | last:s0000
names-mechanicus.md | tech-priest names, skitarii codes, servitor names, Titan names, Legio names, Knight houses, forge worlds | naming tech-priests, skitarii, servitors, Titans, Legios, Knights, houses and forge worlds | generator, naming, mechanicus | last:s0000
names-xenos.md | Aeldari names, Drukhari names, Harlequin masques, Ork names, T'au names, Necron names, Votann names, hive fleet names | naming rules, syllable banks and ready names for every xenos race | generator, naming, xenos | last:s0000
npcs.md | stock NPCs, archetypes, quirks, remembrancer, iterator, Legion serf | sixteen stock Imperial characters by role and era with look, voice and want, and a d20 quirk table | generator, npcs | last:s0000
prices.md | prices by era, pennies, wages, black market, barter, Nihilus barter, weapon prices | coin by era, everyday, arms, augmetic and passage prices, wages, black market, M42 barter | generator, prices, money | last:s0000
regiments-and-chapters.md | regiment generator, Chapter generator, Legio generator, Knight house generator, founding | roll tables to build a Guard or Army regiment, a Chapter or Legion force, a Titan Legio and a Knight house | generator, regiments, chapters, titans, knights | last:s0000
ships.md | ship names, Navy classes by era, merchant ships, rogue trader ships, Chaos ship names, ship quirks | Navy classes by era, naming, merchant, Astartes, Mechanicus, xenos and Chaos ships, feel aboard | generator, ships | last:s0000
warbands-and-cults.md | warband generator, cult generator, genestealer cult stages, traitor guard | roll tables for a traitor warband, a cult, a Genestealer Cult and a traitor regiment, by era | generator, chaos, cults | last:s0000
worlds-trouble.md | what's wrong on this world, world hooks, d100 trouble | a d100 table of what is wrong on a world, with era replacement tables | generator, worlds, hooks | last:s0000
worlds.md | world generator, world types, tithe grade by type, governance, sector names, world names | world-type table, tithe grades, population and governance, sector and world naming, by era | generator, worlds, tithe | last:s0000


===== FILE: generator/encounters-rumours.md =====
# Generator — rumours and complications
type: dossier | src: canon | last: s0000 | tags: generator, rumours, complications, encounters, hooks, great crusade, horus heresy, long age, m41, m42
one-line: d20 rumours for each era a scene can be set in, and a d20 table of complications that turn a plan

Rumours are what people in taverns, mess-halls and pilgrim queues say. Roll once per conversation. Every rumour is half true; settle which half when it is first heard, and file the truth. Scenes in each era are anchored to the timeline file named.

## M30–M31: Great Crusade and Heresy (`timeline_unification.md`, `timeline_great-crusade.md`, `timeline_crusade_*.md`, `timeline_heresy_*.md`) (d20)
1. The Emperor is going home to Terra and leaving the Crusade to one of his sons.
2. The Primarchs argue in council; one of them struck another.
3. A remembrancer was found dead on a Legion ship and nobody is investigating.
4. The Mechanicum is building something on Mars that the Emperor has forbidden.
5. A Legion is burning worlds that surrendered.
6. Psykers will be banned from the Legions (before 30001); the Librarians are being sent away (after).
7. Some soldiers pray to the Emperor as a god, in secret.
8. There are lodges among the Legion officers.
9. Horus was wounded on Davin and nearly died (30004 on).
10. A Legion has turned its guns on loyal brothers (30005 on).
11. Prospero burned (30005 on).
12. Calth's sun is dying (30006 on).
13. The warp is closed; no ships come through from the East (30006–30011).
14. There is a second Emperor at Macragge (30007 on).
15. Mars is at war with itself (30005 on).
16. The traitors are coming to Terra (30013 on).
17. The Emperor is dead (30014 on).
18. The Emperor lives on a throne of gold and will never rise (30014 on).
19. The Legions will be broken into pieces (30017 on).
20. A lost Primarch was seen.

## M32–M36: the long age (`timeline_long-age.md`) (d20)
1. The Chapters are fighting each other over the Codex.
2. An Ork beast is coming for Terra (31544).
3. The Imperial Fists are gone, only one company left (31544).
4. The High Lords murder each other in council.
5. The Navy will not obey Terra.
6. Nova Terra has its own High Lords (M34–M35).
7. A saint is leading a crusade.
8. The Ecclesiarchy is raising armies.
9. A new Founding has been cursed (M36).
10. The Ecclesiarch has taken the Administratum too (M36).
11. Vandire's Brides of the Emperor are murdering heretics (M36).
12. A warp storm has swallowed a sector.
13. An Inquisitor declared Exterminatus on a loyal world.
14. A Black Crusade is coming.
15. The Eldar are back.
16. A lost colony was found.
17. Someone saw the Emperor's ghost.
18. The Astronomican is fading.
19. The tithe has doubled.
20. The Chapter that protects us is gone.

## Late M41 (`timeline_long-age.md`, 40998) (d20)
1. Cadia is about to fall.
2. Abaddon is coming.
3. The Tyranids have eaten a sector.
4. The T'au are taking worlds without a shot.
5. The Necrons are waking.
6. Orks have taken Armageddon again.
7. The Inquisition is everywhere.
8. A saint walks again.
9. The Black Ships are late.
10. The governor is a heretic.
11. The Guard is coming to take everyone.
12. A Titan Legion has been destroyed.
13. The warp storms are getting worse.
14. Commorragh's raiders are taking children.
15. The Astartes are fighting each other.
16. A daemon walked the earth in the next hive.
17. Nurgle's plague is spreading.
18. The Mechanicus found an STC.
19. A Primarch is coming back.
20. The Emperor is angry.

## M42 (`timeline_indomitus_*.md`) (d20)
1. Guilliman is back.
2. The Rift cut the galaxy in half.
3. There are new Astartes, taller, made on Mars.
4. Cadia fell (40999).
5. The Lion is back (41100 on).
6. Nihilus has gone dark.
7. The Indomitus Crusade is coming.
8. The Emperor is dead; the Astronomican is dimming.
9. The plague is everywhere.
10. Vigilus is under siege.
11. A psychic awakening.
12. The Necrons have built a wall.
13. The Tyranids returned.
14. The Kin of Votann are taking worlds.
15. Guilliman is dying.
16. The Sisters have a living saint.
17. The Black Legion is taking Nihilus.
18. A new Primarch has been made.
19. The Rift is closing.
20. Terra has fallen.

## Complications (d20)
1. The papers are wrong: an Administratum seal is a decade out of date and the clerk will not bend.
2. The contact is dead, and the body is still warm.
3. A rival party (a Rogue Trader's agents, another Inquisitor, a noble's bravos) wants the same thing.
4. The Arbites arrive with a warrant for someone in the party.
5. The weather turns: ash storm, acid rain, warp-weather.
6. The ship is delayed: no Navigator, a storm, a tithe inspection.
7. A cult is involved, and has been watching from the start.
8. A noble takes an interest and wants a favour.
9. The Inquisition (M31 on) or the Legion's own officers (M30–M31) take an interest.
10. A friend sells them out for a debt or a child.
11. The machine fails and only a rite will wake it, and the tech-priest is three days away.
12. A psyker manifests in the crowd.
13. The local law is bought by the other side.
14. A xenos raid hits the district.
15. An old debt is called in.
16. The crew or the guard mutinies.
17. Plague: quarantine is declared and the gates close.
18. Fire spreads through the level.
19. A warp storm cuts the system off for weeks.
20. It was a test: someone powerful wanted to see what they would do.


===== FILE: generator/encounters.md =====
# Generator — encounters
type: dossier | src: canon | last: s0000 | tags: generator, encounters, hive-world, voidship, agri-world, feral-world, death-world, shrine-world, forge-world, war zone, events
one-line: d20 tables of what is happening right now, by kind of place, with era swaps; rumours and complications are in encounters-rumours.md

Roll when a scene needs the world to move, or when time passes. Swap in the era line when an entry does not fit. Faces come from `npcs.md`; trouble on the whole world from `worlds-trouble.md`.

## Era swaps
- **M30–M31:** a preacher is an iterator; a shrine is a hall of remembrance; an Inquisitor is a Knight-Errant or a Legion officer; a commissar is an Army provost.
- **M32–M36:** the Ecclesiarchy grows; in M36 the Frateris militia beat people in the street.
- **M42:** in Nihilus add refugees and silence; in Sanctus add Crusade troops and war-tithe officers.

## Hive (d20)
1. A shift-siren; ten thousand workers pour through a corridor built for a hundred.
2. Enforcers drag a man out of his hab; his neighbours look away.
3. A preacher on a crate curses the noble houses; a crowd gathers.
4. A water-guild truck is robbed in front of everyone.
5. A lift-car falls; the screaming lasts a long time.
6. A gang fight breaks out over a market stall.
7. A noble's sedan, borne by servitors, forces everyone into the gutter.
8. A tithe-officer posts the levy lists; a woman finds her son's name.
9. The lights fail across a district; the dark is full of footsteps.
10. Acid rain eats through a roof; people rush buckets.
11. A servo-skull follows you and records.
12. A street child offers to guide you for a penny, and leads you somewhere.
13. A mutant is found and the mob arrives with fire.
14. Someone sells relics from a tray; a fight breaks out over a fake.
15. An Arbites patrol stops everyone in the corridor for papers.
16. A manufactorum explodes three levels down.
17. A Guard recruiting party is press-ganging drunks.
18. An old woman tells your fortune with Emperor's Tarot cards (M32 on), or with an outlawed deck (M30–M31).
19. A body in a drain bears the mark of a cult.
20. The spire's bells ring for a death in the governor's house.

## Voidship (d20)
1. Klaxons for warp translation; everyone braces and prays.
2. A rating is flogged at the mast for a theft.
3. The Gellar field flickers; something knocks on the hull.
4. Gun crews chant as they haul a shell the size of a tank.
5. A servitor walks into a bulkhead again and again.
6. An officer's duel in the wardroom.
7. A deck goes dark and quiet; nobody will go there.
8. A Navigator's door opens; a servant comes out shaking.
9. A cargo hold holds something that moves.
10. The astropath screams in her sleep.
11. Bilge-rats as big as dogs; ratings hunt them for food.
12. A stowaway is found.
13. The captain is drunk.
14. A fire on a gun deck.
15. A mutiny is whispered in the mess.
16. A merchant passenger tries to bribe you.
17. A shrine's candle won't light.
18. A transmission from a ship that was lost a century ago.
19. The Armsmen search berths.
20. Something is aboard that was not aboard at launch.

## Countryside: agri, feral, feudal, death worlds (d20)
1. Harvest machines the size of a hab-block pass, crushing a fence.
2. A tithe-barge's landing, and the whole province turns out to see it.
3. Feral tribesmen watch from a ridge.
4. A storm, and nowhere to shelter.
5. A dead grox herd, and no sign of what killed them.
6. A village festival; strangers are fed, and watched.
7. A Knight strides past on patrol, ground shaking.
8. Militia muster for a raid.
9. A predator stalks the column.
10. A chapel with a priest (or, M30–M31, an iterator) who has not seen an outsider in years.
11. Bandits on the road.
12. A crashed ship, half-buried.
13. A tribal shaman with real power.
14. Poison plants; someone is stung.
15. A Guard convoy, broken down.
16. Children who have never seen a lasgun.
17. A lord's hunt rides past.
18. Rumour of a mutant village in the hills.
19. A grave of an Astartes, centuries old, with a shrine.
20. The ground opens on an ancient tomb.

## Shrine, civilised and forge cities (d20)
1. A pilgrim procession, a mile long, singing.
2. Flagellants block the road.
3. A tech-priest blesses a tram and it will not start.
4. A noble's wedding procession.
5. A sermon in the square calls for a purge.
6. A relic is stolen; the city is searched.
7. A Sororitas patrol (M36 on) or Silent Sisterhood escort (M30–M31) passes.
8. A Mechanicus ceremony: a Titan walks out of its hangar.
9. A public execution of a heretic.
10. A sudden curfew.
11. A preacher's riot.
12. A miracle claimed: a statue weeps.
13. A Rogue Trader's house throws a feast for the poor.
14. A cherub is lost and screaming.
15. An Arbites raid on a scriptorium.
16. A starship's landing shakes the windows.
17. A child prophet speaks in the square.
18. The Black Ship lands; everyone hides their odd ones.
19. A fire in the cathedral.
20. A forbidden book is found in the library.

## War zone (d20)
1. An artillery barrage walks toward the trench.
2. A commissar (M30–M31: a provost) shoots a man for running.
3. A vox-net crackles with a dead unit's call sign.
4. Wounded stream back; the medic has no more morphia.
5. A Titan's footstep shakes the dugout.
6. A ration convoy arrives with the wrong rations.
7. Gas: masks on.
8. A sniper takes the officer.
9. Astartes pass without a word.
10. The enemy offers a truce to bury the dead.
11. A tank throws a track.
12. Deserters in a ruin.
13. A chaplain blesses the line (M32 on); an iterator lectures it (M30–M31).
14. Night attack.
15. The orders change: retreat.
16. A downed pilot needs rescuing.
17. Looted xenos weapons on a body.
18. A minefield.
19. The enemy has a psyker; the weather turns.
20. Relief arrives, or seems to.


===== FILE: generator/names-astartes.md =====
# Generator — Astartes names
type: dossier | src: canon | last: s0000 | tags: generator, naming, astartes, legions, chapters, successors, primaris, founding
one-line: name banks for Space Marines by recruiting world and culture, epithets and titles, and how to name a new Chapter or company

A Marine keeps the name of the world that bred him, plus what the Legion or Chapter adds. Brothers say *Brother <name>*; a veteran gains an epithet that replaces the name in battle. Canon examples are in `universe_naming.md`; every name below that is not marked canon is free to use. A Legion recruits from its homeworld and from Terra in M30–M31, so any Legion may carry plain Terran names (*Garviel, Tarik, Nathaniel, Saul*).

## By culture
- **Cthonian (Luna Wolves, Sons of Horus).** Gang-world names, short and hard, with a gang mark: *Kalus Ekaddon* (canon), *Gher Veskarn, Tybalt Marr* (canon), *Vosk Haddan, Iacton Qruze* (canon, Terran), *Darrak Sull, Ezro Kalgar, Hask Tormo.* Epithets: *the Half-Heard, Gravecutter, Lupercal's Blade.*
- **Chogorian (White Scars).** A given name and a clan or a title; officers are *khan*, a lord *noyan-khan*, the stormseers *Zadyin arga*. *Torghun Khan* (canon), *Qin Xa* (canon), *Batu Yesen, Temur Arsulan, Khasar Jochi, Ogedai Shen, Toghan Qulan, Sechen Alaq, Jamuga Tor.* Epithets come from the hunt and the sky: *the Swift Blade, Stormrider, Hawk of the Steppe.*
- **Fenrisian (Space Wolves).** A given name and a father-name or a deed; the deed wins: *Haldor Ironbrow, Svein Gudrunsson, Torvald Ice-Eye, Kjarr Long-Fang, Ulfar Redmane, Hrothgar Spear-Singer, Brokk Whitetooth, Erik Wyrmslayer.* A Long Fang's name grows as he ages: *Gunnar the Grey-Mane, the Old.* Packs are named for their leader: *Haldor's Pack.*
- **Barbaran (Death Guard).** Blunt, from the poison hills: *Holgast Cregg, Morvan Thule, Kranon Vesk, Jarec Sallow, Ulgo Veyn, Durak Rask, Corse Tannow.* After 30008 the Plague Marines keep the names and add rot: *Ulgo the Swollen, Vesk Rotfather.*
- **Nostraman (Night Lords).** Old-European and clipped, often a nickname that becomes the name: *Jago Sevatarion* (canon, called Sevatar), *Talos Valcoran* (canon), *Vandred Anrathi, Mercutian, Xarl, Cyrion* (canon), *Ruven Coll, Dask Velhorn, Ixtam, Orzel Vane, the Grieving Man.*
- **Ultramarian (Ultramarines and successors).** Latinate and Greek, given name and family: *Marius Gage* (canon), *Lucius Daron, Varro Castellan, Aethon Gallus, Cassius Severan, Tarquin Fabian, Orestes Valens, Quintus Remar, Septimus Ancilus.* The Fourth Company keeps old Ultramar family lines.
- **Baalite (Blood Angels and successors).** Angelic, Hebrew- or Latin-sounding: *Raldoron* (canon), *Zuriel, Amit* (canon), *Castiel Kaem, Ezrael Morn, Sariel Varos, Nicodemus Varn, Ithiel, Zadkiel Hale.* Tribes of Baal Secundus give a clan name before the Rite: *Ezrael of the Blood Moon.*
- **Calibanite (Dark Angels and successors).** Knightly European, an order of knighthood, a forest: *Zahariel El'Zurias* (canon), *Nemiel* (canon), *Belial* (canon), *Astelan* (canon), *Hadariel Venn, Corvanus Holt, Anjael, Tharsus Merrow, Gideon Lansard, Malchial.* Terran-born first-company names are Germanic: *Galedan, Holguin.*
- **Medusan (Iron Hands).** Clan names and a clan: *Gabriel Santar* (canon), *Kardan Stronos* (canon), *Shadrak Meduson* (canon), *Raukos Varr of Clan Garrsak, Hevvan Kade of Clan Raukaan, Tarkus Ferrin, Ardun Malk.* Clans: Garrsak, Raukaan, Morragul, Avernii, Borrgos, Sorrgol, Vurgaan, Haarmak, Kaargul, Dorrvok.
- **Nocturnean (Salamanders).** Short, warm, with a sanctuary city: *Artellus Numeon* (canon), *Ra'stan, Ba'ken, Zytos, Ha'kon Var of Hesiod, Tu'veth, Danu'kel, Xavier Ironforge, Pyrrhus Nev.* The apostrophe is a smith-mark of the Nocturnean tongue.
- **Olympian (Iron Warriors).** Greek, of the city-states: *Forrix* (canon), *Barban Falk* (canon), *Kroeger* (canon), *Damon Kosta, Lykon Haras, Kyros Thane, Orestes Delmar, Theon Vasil.* Warsmiths take *Warsmith* as a forename.
- **Inwit and Terran (Imperial Fists and successors).** Germanic and Terran, clipped: *Sigismund* (canon), *Fafnir Rann* (canon), *Alexis Polux* (canon), *Kasr Volk, Brandt Halvor, Emil Dorne, Taddeus Kell, Varn Strauss.* Black Templars take a crusader's name at the Vow: *Brother Anselm, Brother Gaspard, Brother Eckhart, Castellan Raimund.*
- **Deliverance (Raven Guard).** Short, plain, often one name from the Lycaeus mines: *Branne* (canon), *Agapito* (canon), *Alvarex* (canon), *Navar Hef* (canon), *Corin Dask, Arvas Teel, Kade, Solari Venn, Ilyon Shrike.* Shadow names in the field: *Rook, Wren, Gallow.*
- **Prosperine (Thousand Sons).** Egyptian and Greek: *Ahzek Ahriman* (canon), *Amon* (canon), *Sobek Tauth, Ankhu Anen* (canon), *Nephek Sehet, Imhar Kesset, Thanis Revuel.*
- **Chemosian (Emperor's Children).** Courtly: *Saul Tarvitz* (canon), *Lucius* (canon), *Lysander Vane, Cerenon Avel, Marius Vairosean* (canon), *Ilias Corvane, Demetrian Sol.*
- **Nucerian and Terran (World Eaters).** Harsh and short, later a gladiator name: *Khârn, Kargos, Skraal* (canon), *Gharak, Ulgar Thrask, Durog, Vesh the Red.*
- **Colchisian (Word Bearers).** Semitic, with Covenant titles: *Argel Tal* (canon), *Xaphen* (canon), *Hesmakhar Vel, Dahal Ibrin, Marak Zehel.*
- **Alpha Legion.** Every one is *Alpharius*; field names are code: *Herzog, Arkos* (canon), *Kell, Sheed, Phocron* (canon), invented *Varrin, Saloth, Inkar.*
- **Primaris from Terran and Martian stock (M42).** Latin from Cawl's ranks: *Castor Vorn, Iulian Darrow, Neria Sol, Valens Crix, Tertius Aule.*

## Titles and epithets
- **Heresy Legion offices:** legionary, sergeant, centurion, captain, Chapter Master, Lord Commander, First Captain, Equerry, Praetor, Consul (Chaplain, Librarian, Siege-master, Delegatus). A Legion's chapter is ~1,000 men (canon: Horus Heresy Book One).
- **Codex offices (M31–M42):** Brother, Sergeant, Lieutenant (M42), Captain, Chapter Master; Chaplain, Librarian, Techmarine, Apothecary, Ancient; Company Champion. Address in `systems/ranks-and-address/astartes.md`.
- **Epithet bank:** the Unbroken, Ironwill, Stormcaller, the Red, the Silent, Oathbound, Deathsworn, the Lantern, Ashborn, Bloodhand, the Last, Kingbreaker, Hollowheart, Grimhelm, the Saint, Two-Swords.

## Naming a new Chapter
Pick one pattern. These names already belong to canon Chapters and are taken: Crimson Fists, Black Templars, Silver Skulls, Storm Wardens, Doom Eagles, Star Phantoms, Fire Drakes (a Salamanders company), Absolvers, Mortifactors, Knights Cerulean, Necropolis Hawks, Rift Stalkers, Silver Templars, Fists Exemplar, Sable Swords, Halo Brethren, Sons of Medusa; check `factions/` for others. The examples below are free.
1. **Colour + beast or noun:** *Ash Ravens, Jade Drakes, Iron Serpents, Sable Lions, Ember Hawks, Grey Lanterns, Bronze Talons.*
2. **Virtue or vow:** *Sons of Vigil, the Penitent Host, the Unbowed, Oathwardens, the Steadfast, Brothers of Solace.*
3. **Weapon or tool:** *Swords of Solace, Spears of Ultramar, Knives of Ilium, Halberds of Thrace, Anvils of Hesiod.*
4. **Gene-father or homeworld:** *Heirs of Medusa, Lions of Caliban, Heirs of Baal, Wardens of Ostra, Children of the Forge.*
5. **Myth or omen:** *Night Vigil, Dirge Casters, Ravagers of Mirr, Grave Comets, Tidings of Ash.*
6. **M42 Primaris, Ultima Founding:** grimmer and Latinate, often tied to the Rift: *Obsidian Wardens, Umbral Lances, Riftborne, the Vigil Eternal, Knights of the Sundered Star.*
Companies take a number and an honour name (*Third Company, the Ironwinds*). Squads take the sergeant's name: *Squad Vellan.*


===== FILE: generator/names-chaos.md =====
# Generator — Chaos names
type: dossier | src: canon | last: s0000 | tags: generator, naming, chaos, warbands, daemons, cultists, traitor guard, dark mechanicum, heretic astartes
one-line: how to name traitor warbands, renegade Marines, daemons, cults, cultists and traitor regiments, by era and by god

Gods and their marks are in `factions/chaos-gods.md`; what a warband or cult wants and does is in `warbands-and-cults.md`. Chaos names are earned, stolen or given by a god. The older the traitor, the more names he wears.

## By era
- **M30–M31 (the Heresy).** Traitors are still Legions with ranks and chapters; the names are their own. Cults are *Lodges* (warrior lodges, the Davinite lodges) and hide behind Imperial words: *the Quiet Order, the Brotherhood of the Serpent, the Lectio Divinitatus* (a loyal cult, outlawed by the Imperial Truth). The first daemon names a man learns are the ones that whisper to him in the lodge.
- **M32–M36.** Legions break into warbands in the Eye; renegade Chapters are rare and named for their sin. Cults in the Imperium hide inside the Ecclesiarchy itself: *the Brotherhood of the Pale Saint, the Confraternity of the Ninth Candle.*
- **Late M41.** Thirteen Black Crusades have bred hundreds of warbands. Cults are everywhere, often feeding one Black Crusade.
- **M42.** The Rift lets everything out: warbands raid openly across Nihilus, and cults rise on world after world in the same week. Names grow louder.

## Renegade Astartes
- **A traitor keeps his old name and adds an epithet:** *Abaddon the Despoiler, Huron Blackheart, Kharn the Betrayer* (canon). Bank: the Flayer, Bloodfather, the Unclean, the Twice-Damned, Gorechild's Heir, Silkmouth, the Eyeless, Saint-Breaker, Ash-Crowned, the Thousand-Voiced, Oathripper, the Hollow, Mournblade, Rotheart.
- **Champions add a title:** Lord, Exalted Champion, Dark Apostle (Word Bearers), Warsmith (Iron Warriors), Plague Lord, Sorcerer-Lord, Daemon Prince. *Lord Vash Ultharion the Hollow, Dark Apostle Zehel Mor, Warsmith Kyros the Unyielding, Sorcerer-Lord Nephek of the Ninth Fellowship.*
- **Daemon Princes** take a new name from their god and wear it like a crown: *Doombreed, Be'lakor* (canon), invented *Vosk the Endless Gate, Ul'gharoth, Sarrathax the Smiling.*

## Warbands
Pick a pattern; the leader's name and the god's mark decide the rest.
1. **The leader's possession:** *the Hand of Vash, Sons of Malghast, Tarrok's Reavers, Ulgo's Rot.*
2. **A doom or wound:** *the Bleeding Eye, the Flawless Host* (canon), *the Scourged* (canon), *the Ninth Wound, the Broken Crown, the Hollow Sun.*
3. **A god's mark in Low Gothic:** Khorne: *Skulltakers, Red Butchers, the Brass Hounds, Eightfold Hunt.* Nurgle: *the Bloated Hand, Maggot Lords, the Sevenfold Choir, Children of the Grandfather.* Tzeentch: *the Changing Path, Ninefold Gate, the Burning Mirror.* Slaanesh: *the Exquisite Wound, the Silken Lash, Sixfold Revel, Heralds of the Last Note.*
4. **A fallen Chapter's corrupted name:** *Red Corsairs* (canon, once Astral Claws), *Purge* (canon), *Sons of Malice* (canon); invented *the Weeping Hawks* (once Ember Hawks), *the Unforgiven Host, Ashborn Lions, Black Vigil.*
5. **Legion warbands (Black Legion and the Nine):** a Legion warband bears a Legion tag and a captain's word: *Sons of Horus — the Sorrow Grey; Night Lords — the Midnight Choir; Iron Warriors — Forge-Host Kratos; Word Bearers — the Host of the Burning Book* (Word Bearers hosts are numbered too: *the 17th Host*, canon).

## Daemons
- **True names** are secrets and power; a sorcerer who knows one can bind its owner. Never say one where a mortal hears it lightly. A true name is long, ugly and unspeakable: *Ka'Bandha* (canon), *Ul-gharoth-vesh-Annakh, Zhar-Sethekki-Mor*.
- **Common names** are titles or a few syllables. By god:
  - Khorne (bloodthirsters, bloodletters): hard, with consonant clusters and blood words: *Skarbrand, Ka'Bandha* (canon); *Kar'gorath, Brazzax the Skullhewn, Vharg, Red Ushak.*
  - Nurgle (Great Unclean Ones, plaguebearers): fat, warm, rhyming: *Ku'gath Plaguefather, Rotigus* (canon); *Bubonicus the Kindly, Gutrot Mumblesweet, Fesster, Plaguebearer No. 4,912* (plaguebearers count themselves).
  - Tzeentch (Lords of Change, horrors): shifting, doubled, many-voiced: *Kairos Fateweaver, M'kachen* (canon); *Ixxal the Unwritten, Ka'tharix of the Ninth Hue, Splisspliss.*
  - Slaanesh (Keepers of Secrets, daemonettes): sweet, sibilant: *Shalaxi Helbane, N'Kari* (canon); *Syllith the Exquisite, Ves'ahn, Lyssandra Sevenfold, Sh'esh.*
- **Possessed and daemon engines** share a fused name: the host's and the daemon's: *Kesh-Varro, the Iron Hunger, Forgefiend Ulmox.*

## Cults and cultists
- **Cult names** hide in plain sight (an Imperial word with a twist) or boast once revealed: *the Pilgrims of the Sealed Gate, the Unblinking Choir, the Children of the Second Sun, the Brotherhood of the Thousand Thorns, the Order of Quiet Hands, the Fellowship of the Pale Lamp, the Cult of the Red Saint, the Joyous Brethren of the Coming Gate.*
- **Cult ranks:** Magus, Demagogue, Dark Commune, Iconward, Master of Executions, Accursed, Brother, Initiate; the leader often styles himself *Prophet* or *Father*.
- **Cultist names:** ordinary Imperial names with a cult name over them: *Ensel Varn, called the Seventh Mouth; Mother Hennick; Brother Lath, the Smiling One; Little Silas; the Butcher of Hab Twelve.*
- **Genestealer cults** are a separate thing (`factions/genestealer-cults.md`) but use the same disguise: *the Cult of the Four-Armed Emperor, the Pauper Princes* (canon), *the Bladed Cog, the Hivecult* (canon); invented *the Fourfold Dawn, Brood of the Lower Sump.*

## Traitor regiments and Dark Mechanicum
- **Traitor Guard** keep a twisted regiment name or take a new one: *the Lost and the Damned, the Sons of Sek* (canon), *Kessel 9th "the Opened", the Bloodied Ninetieth, the Iron Brotherhood, the Host of Ash.*
- **Dark Mechanicum and forges in the Eye:** the forge's name corrupted: *Medrengard* (canon, the Iron Warriors' daemon-forge world), invented *Forge-Hell Gallium Null, the Iron Womb, Vimmen's Sorrow.* Hell-forged Titans take dread names: *Dominus Mortalis, Fellbane, the Weeping Engine.*


===== FILE: generator/names-imperial.md =====
# Generator — Imperial human names
type: dossier | src: canon | last: s0000 | tags: generator, naming, imperium, hive-world, agri-world, feral-world, nobility, void-born, imperial army, astra militarum, ecclesiarchy, sororitas, administratum, inquisition
one-line: name banks for Imperial humans by world and calling, regiment names by era, and church, clerk and Inquisition names

The short rule is in `universe_naming.md`; this file is the bank. A name is worn-down Terran, Latinised or clipped. The older and richer the bearer, the longer the name; the poorer, the shorter.

## By world
- **Hive, upper spire.** House name first among their own, two or three given names, a hyphen where houses merged. *Lucan Helmawr-Ostrava, Severine d'Aquilon, Tobias Kaleth Vane, Ilsabet Marr-Corvain, Damaris Orlov-Sant.*
- **Hive, hab and factory levels.** One given name and a family or shift-block tag. *Jerin Hask, Mira Dode, Petrov Szell, Anka Rull, Tam Overby, Gessa Vorn, Hobb Kettering, Dara Slane.* Block tags stand in for surnames off-world: *Jorg of Hab 9, Nell Twelve-Down.*
- **Underhive.** A deed, a scar or a weapon, sometimes with a first name in front. *Two-Knives, Stubber Joss, Rust Annie, Six-Finger Kell, Mad Ozzie Brack, the Drip, Lame Veska, Cinder Pol.*
- **Agri world.** Plain, old and rural, the family named for a field, a trade or a grox. *Abel Marrow, Hester Combe, Jory Thresh, Ruth Oakhanger, Silas Grain, Bethan Wold, Ezra Fallow, Pell Harrow.*
- **Feral world.** A single name plus a father, a clan or a deed. *Kurgan son of Hrott, Aya of the Long Water, Tarn Bear-Killer, Ossek Grey-Hand, Hulda Who-Walked-Back.* Sky-priests and tithe-takers are named in their tongue as gods: *the Iron Men, the Fire-Fathers.*
- **Feudal world.** Knightly, with a holding. *Ser Aldric of Vantmoor, Lady Ysolde Carrow, Baron Hal Dremmond, Brother-Squire Tomas.*
- **Death world.** Short and hard, a nickname earned and kept. *Brakk, Ma Tennet, Hoss, Little Seth, Nineteen, Gilla Snakebite.*
- **Void-born.** Ship-clan and deck, sometimes the ship itself. *Jessamy Gundeck-Nine, Corwin of the Tenth Battery, Reva Lanceline, Old Ballast, Hask Vane-of-the-Indomitable.* Void-born are pale, tall, thin-boned, and never take a sky name.
- **Noble and planetary governor.** Full title, house and world: *Lord Governor Ansel Marr-Kaleth of Tarsus, Planetary Governor Lady Ophelia Sarn-Varhallow, Imperial Commander Vortigen Castamar.* In M30–M31 governors of newly compliant worlds keep their pre-Imperial titles beside the Imperial one: *Overlord Teodor Mazarin, Imperial Commander of Kronus.*
- **Rogue trader dynasties.** Old Warrant houses: *von Valancius, Saint-Croix, Haarlock, Chorda, Winterscale, Rex Shard, Arcadius Vel, Lady Calanthe Vorr-Hesk.*

## Given-name bank
- **Men:** Aldo, Ambrose, Anton, Barnabus, Benedek, Caius, Cassian, Corvin, Darius, Davor, Emeric, Gaius, Gerrit, Gideon, Hadrian, Ibram, Jaxon, Josef, Kasimir, Lucan, Lucius, Marius, Merrick, Nikolai, Osric, Quintus, Rufus, Sebastian, Silvanus, Tarquin, Tobias, Ulric, Varick, Willem, Zacharias.
- **Women:** Adela, Agathe, Ameli, Bethesda, Calpurnia, Cassia, Dalia, Elsabet, Eskara, Galatea, Hesper, Ilsa, Isolde, Jessamy, Katarin, Livia, Magda, Marisa, Ophelia, Petronella, Quila, Rhosyn, Sabine, Severa, Tasha, Ursula, Verity, Ysolde, Zenia.
- **Surnames:** Ashe, Bastien, Brask, Cortland, Drenn, Eisen, Feyde, Gant, Harrowgate, Ibsen, Kalder, Kast, Lorne, Mallory, Nestor, Orrin, Penhallow, Quist, Ravel, Sorrel, Strand, Thale, Ulven, Vasko, Wendel, Yarrow, Zeller.

## Soldiers
- **Imperial Army, M30–M31.** A regiment is named for its world, its Expedition number, or its old pre-Compliance title, and sizes vary wildly. Patterns: *<World> <number> <arm>* (*Kronus 9th Lancers*), Expedition-style (*Thirty-Second Expedition Auxilia, 63rd Fleet Foot*), or kept titles (*the Jurn Ironclads, the Hort Free Companies, the Tallarn Desert Lances, the Ardent Seventh*). Solar Auxilia cohorts take Terran names and numbers: *Solar Auxilia 12th Cohort "Lux Ferre", 3rd Ishtar Cohort, the Tal Gortha Void-Pikes.* Army men are named by world, as above.
- **Astra Militarum, M31–M42.** *<World> <ordinal>* plus an arm or nickname: *Cadian 8th, Mordian 7th Iron Guard, Tallarn 3rd Desert Raiders, Vostroyan 9th Firstborn, Krieg 143rd Siege, Valhallan 18th, Armageddon 252nd Steel Legion, Praetorian 24th.* Invented: *Hydraphur 33rd Guards, Ostravar 6th Pioneers, Kessel Crag 91st Mountaineers, Sarn Prime 4th Grenadiers, Brontian 12th Longknives, Vorr 2nd Lancers.* A first founding is Ist, the rest numbered by tithe; a nickname is earned (*"the Lost", "Gravediggers", "Ninth Hell"*).
- **M42 additions.** Indomitus-era regiments are often merged survivors with joined names: *Cadian-Valhallan 115th Amalgamated, the Vigilant Remnant (Cadia's dead), Mordant Crusade Auxilia.*
- **Krieg and Cadian men** are named in `universe_naming.md`. A Krieg trooper is *Guardsman 47-B* or *Watchmaster Kessel*; a Cadian is *Sergeant Varn Holt.*

## Church
- **Ecclesiarchy (M32–M42; never M30–M31, when religion is outlawed).** A title and a saint-or-virtue name, often a taken one: *Confessor Thrane, Cardinal Astrid Malthus, Pontifex Adelbert Grave, Deacon Amon Silt, Preacher Jodd Bellweather, Missionary Brother Fell, Drill-Abbess Hesk.* Taken names: Absolom, Ignatius, Mercy, Penance, Solace, Thaddeus, Uriel, Vigil.
- **Adepta Sororitas.** A given name, often of a saint, and a family name from the Schola: *Sister Amaryllis Ventris, Sister Superior Adrianne Coll, Palatine Vessaline Arka, Canoness Verena Vahl, Sister Hospitaller Lune, Sister Repentia Kyrie Thall.* Bank: Adelaide, Agnetha, Alyss, Celestine, Dominica, Ephrael, Genevieve, Imogen, Katherine, Lucienne, Mina, Sabina, Seraphine, Ysolde; never Vandire. New orders take a saint, a relic or a wound: *Order of the Ashen Lamp, Order of the Thorned Heart, Order of Saint Mina's Tears.* In M30–M31 there are no Sisters; the Sisters of Silence carry one name and a cadre title: *Knight-Centura Kaeria Casryn* (canon), invented *Vigilator Amendera, Oblivion Knight Hessaly Tor.*

## Clerks
Administratum adepts carry a name, a grade and a department code; colleagues use the code. *Adept Minoris Hollis Vane, Scrivener-Primaris Odo Fasch (Departmento Exacta, Tithe Desk 44-Gamma), Lexmechanic Elan Brill, Ordinate Senioris Mabe Crane, Prefect Saulus Penwright of the Officio Agricultae.* Low clerks: *Tib, Fenwick-14, Dornet Klee, Avon Scrivel, Ruff.* Their seals and stamps carry the name in High Gothic: *Ordinatus Penwrightus.*

## Inquisitors (M31–M42)
A full name, the Ordo, sometimes a title or a world: *Inquisitor Lord Hapshant Vex of the Ordo Hereticus, Inquisitor Ines Kastellan (Ordo Xenos), Inquisitor Orlando Faul, Lord Inquisitor Mathilde Saul-Vantor of the Ordo Malleus, Inquisitor Thaddeus Rook.* Acolytes and interrogators go by surname: *Interrogator Graff, Acolyte Pell, Sorrow* (a cover name). Conclaves are named for their sector: *the Calixian Conclave, the Ophidian Conclave, the Askellon Conclave.* In M30–M31 there is no Inquisition; Malcador's agents are *the Knights-Errant* (canon) and go by a single name and a Legion origin: *Nathaniel Garro, Tylos Rubio* (canon); invented *Kaz Varrow, Aethon of the Ninth.*


===== FILE: generator/names-mechanicus.md =====
# Generator — Mechanicus names
type: dossier | src: canon | last: s0000 | tags: generator, naming, mechanicus, mechanicum, tech-priest, skitarii, servitor, titans, legio, knights, forge worlds
one-line: name banks for tech-priests, skitarii and servitors, Titans and Legios, Knights and their houses, and forge worlds

In M30–M31 it is the **Mechanicum** of Mars, a sovereign ally; from the Scouring it is the **Adeptus Mechanicus** (`systems/technology-and-the-machine-cult.md`). Names work the same in both.

## Tech-priests
A rank, a name, then a hyphenated designation that the bearer chose or the forge assigned. The more augmetic the priest, the more the name becomes code. Old magi have long names with honours added over centuries.
- **Rank words:** Fabricator-General, Fabricator-Locum, Archmagos (Dominus, Veneratus, Explorator), Magos (Biologis, Genetor, Lexmechanic, Reductor, Metallurgicus, Explorator, Errant), Logis, Enginseer, Lexmechanic, Transmechanic, Rune-Priest, Fulgurite Electro-Priest, Corpuscarii, Dominus, Lector.
- **Name stems:** Adamar, Akkad, Ambrosine, Bellicus, Corvax, Dalthus, Eremon, Galvanor, Hesperax, Iridian, Kallistrate, Lanthus, Machorian, Nomenos, Ortho, Pallas, Quaestor, Ravenspur, Scaevola, Tessaric, Ulmenos, Vaskar, Xantine, Zethos.
- **Designations:** a hyphen and a code, Greek letter, number or binary fragment: *-Phi, -Aleph, -7, -Omicron-3, -IX, -1101, -Theta Kappa.*
- **Ready names.** Canon: *Belisarius Cawl, Kelbor-Hal, Zagreus Kane, Inar Satarael, Anacharis Scoria*. Invented: *Magos Galvanor Hesk-Theta, Logis Ortho Vimmen-4, Enginseer Pallas Druze-91, Archmagos Veneratus Ulmenos Tor-Ruthic, Magos Biologis Iridia Selk-Aleph, Lexmechanic Dalthus Quill-0110, Magos Explorator Corvax Vantine-IX, Transmechanic Ambrosine Lux-2.*
- **Heresy schism.** In 30005 the Mechanicum splits; the traitors are the **Dark Mechanicum** and their priests add names of power that mean nothing in binary: *Magos Ganthos the Unbound, Archmagos Vaskar Prime-Null, the Thrice-Born Corvax.*

## Skitarii and servitors
- **Skitarii (M41–M42).** A class, a forge glyph, a name-fragment and a serial: *Alpha Primus Kr-Vex/9, Ranger Sydonian Vox-Tessar 3/1, Vanguard Ush-Ka 77, Sicarian Ruststalker Hel-Ta 12, Infiltrator Mon-Hex/4.* Squads take maniple codes: *Maniple Gamma-Nine-Rho.* Skitarii of the Heresy are the **Taghmata**: legions of cybernetic soldiers named for forge and cohort (*Ryza Taghmata, Cohort Ignis-14*).
- **Servitors.** Function and number: *Servitor 23-Lift, Gun-Servitor Hesk-4, Data-Servitor Indexa, Lobo-Seven, Hydro-Unit 12.* The crew give pet names anyway: *Old Bolt, Grinder, Mutter, Two-Mouth.*
- **Electro-priests and Cult Mechanicus faithful:** a single word of power: *Voltane, Corus, Fulmen, Ignar.*

## Titans and Legios
- **Legio names.** Latin, often a beast, a fire or a weapon, with a Low Gothic nickname. Canon: *Legio Ignatum (Fire Wasps), Legio Mortis (Death's Heads), Legio Gryphonicus (War Griffons), Legio Metalica (Iron Skulls), Legio Tempestus (Storm Lords), Legio Solaria (Imperial Hunters), Legio Astorum (Warp Runners), Legio Atarus (Firebrands), Legio Fureans (Tiger Eyes), Legio Vulpa (Death Stalkers).* Invented: *Legio Pyrexis (Ash Vipers), Legio Corvidae (Black Rooks), Legio Fulgor (Storm Lanterns), Legio Cinis (Ember Dogs), Legio Nivalis (White Wolves), Legio Tharsis (Red Hounds).*
- **Titan names.** Each god-machine has a name honoured for millennia. Patterns: a virtue or deed (*Dominatus Victrix, Fides Ultima, Lux Imperatoris*); a beast or a weapon (*Ferrum Infernum, Canis Rex, Mortis Lupus*); a doom (*Invigilata, Ultor Mundi, Mors Certa*). Warhounds take quick hunting names (*Gloria Venator, Lupus Fulmen, Swift Wrath, Hound of Hesperax*); Warlords and Imperators take titles (*Imperius Dominatus, Rex Terribilis, Calamitas Victor*). Canon: *Dies Irae* (Legio Mortis), *Imperius Dominatus*.
- **Crew.** Princeps (*Princeps Maxima, Princeps Senioris*), Moderati, Steersman, Tech-priest. A Princeps carries a full name and often a sobriquet: *Princeps Senioris Ilia Vosk "the Long Walker"; Moderati Kasimir Dane.*

## Knights and their houses
- **House names (feudal worlds).** Two kinds: Imperial-aligned houses swear to the Throne, Mechanicus-aligned houses to a forge (`systems/vehicles-and-war-engines/titans-and-knights.md`). Canon: *House Terryn, House Griffith, House Hawkshroud, House Cadmus, House Mortan, House Krast, House Vulker, House Raven, House Taranis, House Coldforge, House Devine (traitor)*. Invented: *House Varrinmoor, House Astraven, House Callidar, House Morwen-Hale, House Tarrask, House Delmont, House Sorrowgate, House Ironvale.*
- **Pilots (Nobles).** Title + name + house: *Sir Halvard Terryn, Lady Ysmeine Callidar, Baron Odo Tarrask, Sacristan Pellin.* Armigers are squires: *Bondsman Edric.* The High King or Queen sits the Throne Mechanicum.
- **Knight names.** Heraldic: *Gallant Morn, Oathkeeper, Lion of Varrinmoor, Saint's Fury, Thunder of Tarrask, Wrathbearer, The Old Maid.*
- **Freeblades** keep a single dramatic title: *the Hollow Knight, Sir Nameless, the Ashen Paladin.*

## Forge worlds
- **Canon:** *Mars, Ryza, Lucius, Metalica, Stygies VIII, Gryphonne IV, Agripinaa, Graia, Triplex Phall, Voss Prime, Anvillus, Tigrus, Mezoa, Cypra Mundi, Accatran (Heresy).*
- **Patterns for new ones:** a Latin noun or a Martian survey name + Roman numeral (*Ferrum Secundus, Opis IV, Tharsis Minor, Calcedon VII*), or a Greek letter + catalogue (*Hephaestus Delta, Omicron Varrus*), or the forge's lord (*Vimmen's Anvil*).
- **Invented, ready:** *Kallinor Forge, Sarcos Ultor, Hesperax VI, Volcanis Rex, Gallium Prime, Corva Fabrica, Ostrava Mechanica, Thule Ferrus.*
- **Forge founding era.** Forge worlds of M30–M31 are Crusade foundations or Mars-pact worlds from the Age of Strife; long-age forges (M32–M36) are often captured Dark-Age sites; M42 forges of the Indomitus era include Cawl's Primaris works and shrine-forges built for the fleets.


===== FILE: generator/names-xenos.md =====
# Generator — xenos names
type: dossier | src: canon | last: s0000 | tags: generator, naming, xenos, aeldari, drukhari, harlequins, orks, tau, necrons, votann, tyranids, kroot
one-line: naming rules, syllable banks and ready names for Aeldari, Drukhari, Harlequins, Orks, T'au, Necrons, Votann and Tyranid hive fleets

Humans rarely learn a xenos name; they give their own (*the pale witch, the big green one, the blue-skins*). Which races appear in which era is in `timeline.md`: the T'au are a stone-age people until M36 and meet the Imperium as an empire in M41; Votann are the Squats until M42; hive fleets arrive from 40745.

## Aeldari (craftworlds)
- **Form.** A given name and a house or lineage name, both flowing, often with a soft apostrophe: *Eldrad Ulthran, Iyanna Arienal* (canon). A Path changes how they are called: an Aspect Warrior uses a battle-name, an Exarch a title-name kept by every wearer of the armour (*Karandras, Asurmen*), a Farseer the full name.
- **Syllables.** Given: Ael, Aran, Cael, Elar, Feyr, Ilic, Ith, Kaer, Lir, Maen, Naer, Seth, Tael, Thir, Vael, Yr. Endings: -ian, -iel, -ith, -ara, -orin, -uil, -ael, -esh. Lineage: Arienal, Ulthran, Kaerthil, Sorrowsong, Morningstar, Ashwind, Starweaver.
- **Ready names.** *Taelith Ashwind, Caerion Vaeltharn, Ilyriel Morningsong, Maenor Ithandil, Seriath Faelora, Aranel Sorrowsong, Kaelis Thiriel.* Exarch titles: *the Bladesinger of Endless Dusk, Fuegan's Echo, the Whisper of Khaine.*
- **Craftworlds.** Canon: *Ulthwé, Biel-Tan, Iyanden, Saim-Hann, Alaitoc, Altansar, Il-Kaithe, Lugganath, Mymeara, Idharae, Yme-Loc.* Invented: *Kaelor-Ith, Mir-Asheth, Ylenhar, Sentrael, Kae-Lomiel.* Exodite worlds take garden names: *Ardaneth, Faelvynn, Lir-Sairen.*

## Drukhari
- **Form.** Sharp, sibilant, with a title earned in blood: *Asdrubael Vect, Lelith Hesperax, Urien Rakarth* (canon). Archons add their Kabal; Succubi a Wych Cult; Haemonculi a Coven.
- **Syllables.** Asd, Kys, Vre, Syl, Xar, Draz, Mal, Ves, Thra, Zel; endings -ax, -esh, -ix, -rath, -ovar, -ysse.
- **Ready names.** *Archon Kysrath Velaxis, Succubus Sylvess Thrane, Haemonculus Draziel Morvax, Sybarite Xaela Venn, Kyrax the Flayed Smile.*
- **Kabals and cults.** Canon: *Kabal of the Black Heart, Kabal of the Poisoned Tongue, Kabal of the Flayed Skull, Cult of Strife, Cult of the Red Grief, Coven of Twelve.* Invented: *Kabal of the Weeping Hook, Kabal of the Silver Thorn, Cult of the Last Breath, Coven of the Ninth Scar.*

## Harlequins
- **Form.** Players take a role, not a name. The Masque is named for a myth or colour; a troupe master is *the Great Harlequin*; individuals are named by role: *Shadowseer, Death Jester, Solitaire* (canon roles).
- **Masques.** Canon: *the Frozen Stars, the Midnight Sorrow, the Veiled Path, the Silent Shroud, the Dreaming Shadow, the Soaring Spite.* Invented: *the Laughing Ruin, the Masque of Ashen Bells, the Hollow Moon.*
- **Individuals.** *the Jester of Grief, Sylandri Veilwalker* (canon), *the Black Mirror, the One Who Fell Twice.*

## Orks
- **Form.** A noun-boast, a bodily trait or a weapon, and titles that grow with size. Big names stack clan, tribe and deeds: *Ghazghkull Mag Uruk Thraka* (canon).
- **Bank.** First: Grak, Snag, Gork, Zog, Badruk, Skarr, Nazgrub, Uzgob, Krumpa, Dakka, Gitsmasha, Rotgut, Wazzok, Bugrot. Second: da Butcha, Ironjaw, Skullkrumpa, Bigteef, 'Eadstompa, Gutrippa, Mek-Fingaz, Wun-Eye, Burna.
- **Ready names.** *Warboss Badruk Skullkrumpa, Big Mek Zogwort Spannagob, Painboy Doc Grotslica, Nob Urk Bigteef, Weirdboy Zzap Gobbo, Runtherd Snikgit, Grot: Nizzit, Pikk, Grub, Lucky.*
- **Clans.** *Goffs, Evil Sunz, Bad Moons, Deathskulls, Snakebites, Blood Axes, Freebooterz* (canon). Waaagh!s take the boss's name: *Waaagh! Badruk.* Ork worlds are renamed: *Gork's Rok, Krumpworld, Dakka-Dakka.*

## T'au (M41–M42)
- **Form.** Caste + rank (joined by an apostrophe), then sept, then personal name, then honour names that grow with deeds (canon: Lexicanum T'au naming). *Shas'ui Vior'la Kais* = Fire Warrior, veteran rank, of Vior'la, called Kais.
- **Castes.** Shas (fire), Kor (air), Por (water), Fio (earth), Aun (ethereal).
- **Ranks, low to high.** 'saal (cadet), 'la, 'ui, 'vre, 'el, 'o. Shas'o is a commander; Aun'o a high Ethereal.
- **Septs.** Canon: *T'au, Vior'la, Sa'cea, Dal'yth, Bork'an, Fal'shia, Ke'lshan, Vash'ya, Tash'var, Elsy'eir, D'yanoi, Ksi'm'yen.*
- **Personal names.** Short, two syllables: Kais, Shovah, Vesu, Taun, Ro'sha, Mel, Ky, Doran, Ul, Sa'nar, Lae, Ent.
- **Honour names.** Meaning-names in T'au: *Mont'yr* (blooded), *Kauyon* (patient hunter), *Ka'vash, Ko'vash, Shi'ur*. Ready: *Shas'el Dal'yth Taun'mesu, Por'vre Vior'la Ro'sha, Fio'ui Bork'an Ky'ent, Kor'o Ke'lshan Doran'kel.* Kroot take one guttural name: *Ghaark, Krrok'tah, Vorrsk.*

## Necrons
- **Form.** A name, then a title that tells what the lord was in life or undeath: *Imotekh the Stormlord, Trazyn the Infinite, Anrakyr the Traveller* (canon). Phaerons rule dynasties; Overlords, Nemesors and Lords serve them; Crypteks carry a school title (*Psychomancer, Chronomancer, Technomancer, Plasmancer*).
- **Syllables.** Amen-, Ankh, Hek, Imo, Kha, Nem, Neph, Sek, Sut, Tet, Thoth, Zah; endings -ekh, -ar, -ankh, -tep, -mun, -ris.
- **Ready names.** *Overlord Khepran the Undimmed, Nemesor Sekhar Tal, Phaeron Khamun the Thrice-Woken, Lord Hetep the Bleak, Cryptek Thothar the Chronomancer, Lord Amenhar.*
- **Dynasties.** Canon: *Sautekh, Nihilakh, Novokh, Mephrit, Nephrekh, Szarekhan, Charnovokh, Oruscar.* Invented: *Thakhar, Khemarat, Sepulkhet.* Tomb worlds keep old names: *Mandragora, Solemnace* (canon); invented *Thakhar Prime, the Silent Crypt of Ankhet.*

## Leagues of Votann and Squats
- **Squats (M30–M41).** Short, Norse-and-miner names and a clan or Stronghold: *Grumli Ironbeard, Brokk Hearthstone, Hegga of Kaldor Stronghold.*
- **Kin of Votann (M42).** Kin keep a given name, a Kindred and often a deed: *Kâhl Ironvar of the Greater Thurian League, Grimnyr Hesk, Hearthkyn Ulla Brask, Brôkhyr Thane Oddr, Einhyr Champion Hrolva.* Ranks: Kâhl, Grimnyr, Brôkhyr, Theyn, Hearthkyn, Einhyr. Leagues: *Greater Thurian League, Trans-Hyperion Alliance, Kronus Hegemony, Ymyr Conglomerate* (canon). Ships and holds: *Kin-hold Varrsk, Ironhold Ardrak.*

## Tyranids
Tyranids have no names. The Imperium names hive fleets after sea-monsters and titans, and splinters after their parent: *Behemoth, Kraken, Leviathan, Jormungandr, Hydra, Gorgon, Colossus, Kronos, Ouroboros* (canon). Invented: *Hive Fleet Thalassa, Nidhogg, Grendel, Tethys, Cetus; splinter Kraken-Abyssal.* Hive Tyrants that survive repeat battles get a name from the soldiers: *the Old One-Eye* (canon), *the Red Scythe, the Swarmlord* (canon).


===== FILE: generator/npcs.md =====
# Generator — stock NPCs
type: dossier | src: canon | last: s0000 | tags: generator, npcs, guardsman, commissar, tech-priest, adept, preacher, noble, ganger, inquisitor, acolyte, rogue trader, navigator, astropath, sororitas, astartes, remembrancer, serf
one-line: sixteen stock Imperial characters by role and era, each with look, voice and want, plus a d20 quirk table

Each entry gives the look, the voice, and what the person wants, then what changes by era. Ranks and address come from `systems/ranks-and-address.md` and its folder; names from `names-imperial.md`, `names-astartes.md` and `names-mechanicus.md`. Add one quirk from the table at the end.

1. **Guardsman.** Flak vest, mud to the knees, lasgun with a chipped stock, a dog-eared Primer in the pocket. Talks in slang and grievance, laughs too loud. Wants a dry billet, a letter from home, to live to the rotation. *M30–M31:* an Imperial Army trooper, proud of his world's old regiment and paid in Crusade allotments; he says *Imperial Truth* instead of *Emperor protects*.
2. **Commissar.** Black greatcoat, red sash, peaked cap, a bolt pistol never far from the hand. Speaks clean High-Gothic-flavoured Low Gothic, short sentences, no slang. Wants the line held and the cowards found first. *M30–M31:* none; the role is an **Iterator**, a silver-tongued Remembrancer-trained orator who argues the Imperial Truth and never shoots anyone.
3. **Tech-priest.** Red robe over a body more brass than flesh, mechadendrites twitching, a vox-grille for a mouth. Speaks in binaric bursts, then a translated sentence in a dead voice. Wants the machine properly honoured and a sample of anything new. *M30–M31:* a **Mechanicum** priest, an ally not a servant, who reminds you of it.
4. **Administratum adept.** Grey robes, ink-stained fingers, a servo-skull carrying a candle, eyesight ruined. Speaks in forms, references and sighs. Wants the form completed correctly, and to be left alone. *Any era*; in M42 Nihilus he is still filing reports no one will read.
5. **Preacher.** Rags or vestments, a chained book, an eagle-headed maul, eyes too bright. Shouts scripture, whispers to the dying. Wants souls, and a heretic to burn. *M30–M31:* religion is outlawed; the preacher is a secret **Lectio Divinitatus** believer passing pamphlets in a hab, terrified and certain.
6. **Noble.** Silks, rejuvenat-smooth face, a perfumed handkerchief against the hive air, an ancestral laspistol inlaid with gold. Speaks in drawling High Gothic, never to servants directly. Wants the house's standing raised and a rival humiliated.
7. **Ganger.** Gang colours, tattoos, a stub gun, a crude augmetic, a sump-rat's grin. Fast hive cant. Wants turf, a rep, and to never go upstairs to the enforcers.
8. **Inquisitor.** (M31 on.) Any look at all: a nobleman's coat, a pilgrim's rags, power armour and a rosette. Quiet, patient, asks questions with no visible purpose. Wants the truth behind the truth, and will burn a world to get it. *M30–M31:* none; Malcador's **Knight-Errant** takes the place, a Marine in grey without a Legion, who says little.
9. **Acolyte.** A former guardsman, hive-scum, clerk or psyker the Inquisitor took in. Plain clothes, a concealed weapon, a haunted look. Talks carefully, knows too much. Wants to survive the master's next whim and to be trusted.
10. **Rogue trader.** A coat of xenos leather, a power sword with a family crest, rings from a hundred worlds, a cherub carrying the Warrant. Expansive, charming, ruthless. Wants profit, a new world to name, and the Warrant kept from rivals. *M30–M31:* Crusade-era traders hold Warrants from the Emperor himself, and say so.
11. **Navigator.** Tall, thin, pale; a bandana or jewelled band over the third eye; a gown of the house colours. Soft, archaic speech, aloof. Wants the house's privileges respected, and fears blindness more than death. Look at the third eye and die.
12. **Astropath.** Hollow eye-sockets, green or grey robes, a staff, the skin sallow and old before its time. Speaks seldom, of pictures and feelings. Wants rest, and fewer screaming dreams.
13. **Sister.** (Adepta Sororitas from M36, after the Age of Apostasy; the **Daughters of the Emperor** M32–M35.) Black power armour, a bolter, a fleur-de-lys, a short bob. Prays aloud while she fights; her voice is calm. Wants the heretic dead and her own soul clean. *M30–M31:* a **Sister of Silence**, a null in golden armour who speaks only in battle-sign and makes psykers sick.
14. **Astartes battle-brother.** Two and a half metres in power armour, scarred, shaven-headed, black carapace showing at the neck. Deep, flat voice; speaks to humans as to children. Wants the Chapter's honour kept and the mission done. *M30–M31:* a **legionary**, bred for the Crusade, proud of a Legion of 100,000; *M42:* often a Primaris, taller, newer and watched by the Firstborn.
15. **Remembrancer.** (M30–M31 only.) Civilian clothes too fine for a warship, a pict-recorder, a sketchbook or a lute. Enthusiastic, curious, frightened by what she sees. Wants to record the Crusade truly, and to be noticed by a Primarch. After 30005 a remembrancer is a refugee, a prisoner or a witness.
16. **Legion serf.** (M30–M31; a **Chapter serf** after.) Grey robes, the Legion mark branded or tattooed, bad teeth, steady hands. Moves aside without being asked. Wants to serve his lord well, and to be remembered after. Some serfs are aspirants who failed the Trials; they carry that.

## By era, briefly
- **M30–M31:** iterators, remembrancers, legionaries, serfs, Imperial Army troopers, Mechanicum allies; no Inquisitors, commissars or preachers in daylight.
- **M32–M36:** Codex Chapters, a young Commissariat and Inquisition (both founded after 30021), Daughters of the Emperor, Frateris militia zealots (M36).
- **Late M41:** every role above, worn and old.
- **M42:** add Primaris lieutenants, Indomitus crusade officers, Nihilus survivors who have heard nothing for a century.

## Quirk table (d20)
1. Counts under the breath, always.
2. Has a servo-skull that hates them.
3. Missing a finger and tells a different story each time.
4. Chews lho-sticks without lighting them.
5. Speaks High Gothic badly and loves it.
6. Keeps a tiny saint's relic and kisses it before lying.
7. Never sits with back to a door.
8. Laughs at the wrong moments.
9. Has a local accent they try to hide.
10. Collects something absurd: buttons, teeth, Ork glyphs.
11. Old augmetic eye that whirrs when they lie.
12. Afraid of the dark since a warp transit.
13. Calls everyone "cousin".
14. Talks to the machine spirit of their weapon.
15. Has a pet: a rat, a cyber-mastiff, a cherub.
16. Owes money to the wrong people.
17. Quotes the Primer, or (M30–M31) the Imperial Truth's lectures.
18. Has a twin who is very different.
19. Writes letters to someone long dead.
20. Has seen something they will not speak of, and goes pale near its sign.


===== FILE: generator/prices.md =====
# Generator — prices
type: dossier | src: canon | last: s0000 | tags: generator, prices, money, thrones, pennies, wages, black market, barter, weapons, augmetics, passage
one-line: everyday prices, wages and black-market rates by era, in thrones and pennies, extending the table in systems/money-and-tithes.md

The currency, scrip and the tithe are in `systems/money-and-tithes.md`; its price table is the late-M41 list and stands. This file extends it. Place cards that give local prices win for that place.

## Coin
- **The throne** divides into **12 pennies** (brass or copper bits, also called *brass*). Half- and quarter-thrones are common coins; notes come in 5, 10, 100. A day labourer's day is about a throne.
- **M30–M31.** The Crusade Administratum mints the throne on Terra and Mars, stamped with the aquila and the lightning of Unity. It is the money of compliant worlds, Army paymasters and Rogue Traders. Aboard the expeditionary fleets and in the Legions, nobody pays: crews draw **allotments** (ration-chits, berth and kit by rank), and remembrancers are issued a stipend chit. Compliant worlds keep their old coin beside it for a generation.
- **M32–M36.** The same throne, now stamped with the Emperor enthroned. In the Age of Apostasy (M36) the Ecclesiarchy taxes every coin and sells indulgences; prices on shrine and Apostate-held worlds double.
- **Late M41.** As `systems/money-and-tithes.md`.
- **M42.** In Sanctus, anything that comes by ship costs half again; Indomitus Crusade scrip (*Crusade marks*) is honoured near the fleets. In Nihilus the throne is worth only its metal; trade is in ammunition, water, medicae, food and power cells.

## Era scale
Take the late-M41 price and multiply: **M30–M31** everyday goods ×¼, weapons and ships ×½; **M32–M36** everyday ×½, weapons ×¾; **late M41** ×1; **M42 Sanctus** ×1, goods by ship ×1.5; **M42 Nihilus**: barter (table below).

## Everyday (late M41; scale by era)
| item | price |
|---|---|
| bread / a litre of clean water in a hive | 1 penny / 1 penny |
| corpse-starch and recaf in a canteen | 1 throne (as money-and-tithes) |
| hot meal with wine, good tavern | 3 thrones |
| meal in a noble's dining hall | 30 thrones |
| shot of rotgut / bottle of amasec, cheap | 2 pennies / 5 thrones |
| pack of lho-sticks | 1 throne |
| shrine candle / blessing on a weapon | 2 pennies / 5 thrones |
| an indulgence for a minor sin (M32 on) | 2 thrones |
| bunk in a hab-flop / room in a starport hostel | 6 pennies / 3–10 thrones |
| set of work clothes / a good coat | 3 / 15 thrones |
| gas mask / rebreather | 2 / 20 thrones |
| hand vox (short range) | 40 thrones |
| vox-caster (field set) | 300 thrones |
| data-slate | 25 thrones |
| servo-skull (plain) | 150 thrones |
| lumen and a week's power cells | 3 thrones |
| medicae visit / a dose of stimm | 5 / 10 thrones |

## Arms and kit (late M41, legal list)
| item | price |
|---|---|
| stub revolver | 30 thrones |
| autopistol / laspistol | 40 / 60 thrones |
| autogun | 50 thrones (money-and-tithes) |
| lasgun with two packs | 100 thrones (money-and-tithes) |
| lasgun power pack | 5 thrones |
| shotgun / hunting rifle | 40 / 80 thrones |
| bolt pistol | 500 thrones (money-and-tithes) |
| boltgun (where sold at all) | 1,500 thrones |
| bolt shells, a box of 50 | 100 thrones |
| frag grenade | 10 thrones |
| chainsword | 300 thrones |
| power sword | 5,000 thrones and a patent |
| flak vest / carapace | 50 / 500 thrones |

## Bodies, passage, ships
| item | price |
|---|---|
| minor augmetic (eye, hand) | 500–1,500 thrones (money-and-tithes) |
| augmetic arm or leg, guild work / Mechanicus-blessed | 1,500 / 4,000 thrones |
| crude hive-surgeon augmetic | 200 thrones and a gamble |
| juvenat treatment, one decade | 20,000 thrones |
| labour servitor | 2,000 thrones (money-and-tithes) |
| passage, one warp hop, steerage / cabin | 100 / 1,000 thrones (money-and-tithes) |
| passage across a sector, cabin | 5,000 thrones |
| pilgrim passage to a shrine world | a year's wages (30×12 thrones) |
| a lander or lighter, used | 40,000 thrones |
| light merchant ship | 2,000,000 thrones (money-and-tithes) |

## Wages (monthly, late M41; scale by era)
| work | pay |
|---|---|
| hive labourer, manufactorum hand | 30 thrones (money-and-tithes) |
| Guardsman | 25 thrones (money-and-tithes) |
| Guard sergeant / lieutenant / captain | 40 / 100 / 250 thrones |
| enforcer | 40 thrones |
| Navy rating / Navy officer | 15 / 300 thrones |
| scribe, low Administratum grade | 35 thrones |
| skilled artisan, guild master | 80 / 400 thrones |
| hive surgeon | 200 thrones |
| hired gun, per job | 50–500 thrones |
| noble's household guard | 60 thrones |
| a Navigator's fee, one voyage | 50,000 thrones and house privileges |

## Black market
- Military goods cost **2× list**; on a world under martial law, **4×**. Bolt weapons sold to civilians are a capital crime; their price is **5×** and an introduction.
- Forged papers: a hive transit pass 20 thrones; an off-world travel pass 50 thrones (Terra, as `places/terra/terra-surface.md`); Administratum identity that passes a precinct check 500 thrones; a Navy commission 10,000 thrones.
- Bribes: an enforcer 5–20 thrones (money-and-tithes); a dock official 50–200; an Arbitrator 1,000 and he may arrest you anyway.
- Xenos artefacts and forbidden texts: priced by the buyer's fear; 1,000 thrones and up, and the Inquisition (M31 on) buys by burning.
- **M30–M31:** the black market sells to Army deserters and new compliant worlds; Legion war-gear is not for sale at any price.

## M42 Nihilus barter
| trade good | buys |
|---|---|
| ten lasgun packs | a week's food for one |
| a full bolt magazine | a lasgun |
| a litre of clean water | a meal, in a dry hive |
| a medicae kit | a month's work |
| a working vox | a berth on a ship that is leaving |
| a working voidship | a world's loyalty |


===== FILE: generator/regiments-and-chapters.md =====
# Generator — regiments, Chapters, Legios and Knight houses
type: dossier | src: canon | last: s0000 | tags: generator, regiments, astra militarum, imperial army, solar auxilia, chapters, legions, founding, legio titanicus, titans, knights, knight houses
one-line: roll tables to build a Guard or Army regiment, an Astartes Chapter, a Titan Legio and a Knight house, by era

Names: `names-imperial.md`, `names-astartes.md`, `names-mechanicus.md`. Ranks: `systems/ranks-and-address/`. Vehicles: `systems/vehicles-and-war-engines.md`.

## A Guard regiment (M31–M42) or Army regiment (M30–M31)
Roll d10 on each column.
| d10 | homeworld | doctrine | kit | uniform | nickname |
|---|---|---|---|---|---|
| 1 | hive | massed infantry, human waves | lasgun, flak, Chimeras | grey fatigues, rebreathers | the Smokers |
| 2 | agri | dogged line infantry, trenches | lasgun, entrenching tools, Leman Russ | brown greatcoats | Grox-Eaters |
| 3 | feral | light infantry, ambush | lasgun, knives, few vehicles | tribal paint, furs over flak | the Howlers |
| 4 | death | jungle or ice specialists | lasgun, flamers, demolitions | sleeveless, bandanas, or white furs | Green Devils / Frostbitten |
| 5 | feudal | rough riders, cavalry | hunting lances, laspistols, horses or lizards | plumed helms, sashes | the Lancers |
| 6 | fortress | drilled shock troops | lasgun, mortars, Sentinels | Cadian-pattern carapace, camo | the Unbroken |
| 7 | civilised | mechanised infantry | Chimeras, autocannons, Hydras | dress blues | the Paraders |
| 8 | mining | siege and sappers | heavy stubbers, demolition charges, Hellhounds | gas masks, leather aprons | Tunnel Rats |
| 9 | void-born | drop troops, void-boarding | hellguns, grav-chutes, Valkyries | void-suits, mag-boots | the Droppers |
| 10 | penal or mixed | sacrificial assault | whatever is left | stripped of insignia, explosive collars | the Damned |
**Size** (d6): 1–2 a single battalion of 800; 3–4 a regiment of 3,000; 5 a mechanised regiment of 5,000 with armour; 6 a regiment of 10,000 or more.
**One mark** (d6): 1 a famous battle honour; 2 a heresy in its past, cleared but whispered; 3 an Ogryn or Ratling auxilia; 4 a regimental saint (M32 on) or a revered general; 5 lost most of its strength last year; 6 never been in action.
**By era.** *M30–M31:* Imperial Army regiments keep their world's old army and uniform whole; sizes run from a thousand to a million; *M32–M36:* the Codex breaks regiments into infantry, armour and artillery; no world raises all three together. *Late M41:* the classic Guard. *M42:* many regiments are merged survivors; Crusade regiments are raised in Sanctus and shipped across the Rift.

## An Astartes Chapter
| d10 | founding | gene-father | colours | homeworld | quirk |
|---|---|---|---|---|---|
| 1 | Second (30021) | Guilliman | blue and gold | feudal world | follows the Codex to the letter |
| 2 | Second (30021) | Dorn | yellow and black | fortress-monastery fleet, no world | crusades forever |
| 3 | an early founding (M31–M32) | the Lion | dark green and bone | death world | keeps a secret it would kill for |
| 4 | Ultramarines successor, M32–M35 | Guilliman | white and red | ocean world | recruits only one tribe |
| 5 | Cursed Founding (M36) | unknown, sealed | black and silver | lost world | its gene-seed is failing |
| 6 | a late-M41 founding | Sanguinius | red and black | desert world | struggles with the Thirst |
| 7 | a late-M41 founding | Vulkan or Ferrus Manus | green or black, with flames | volcanic or forge world | protects its civilians fiercely, or cuts flesh away |
| 8 | Ultima Founding (40999–41000) | Guilliman's Primaris stock, any line | grey and gold | none yet, a fleet | wholly Primaris; no Firstborn traditions |
| 9 | Ultima Founding (40999–41000) | Russ, Khan or Corax | any | Nihilus world it must hold | unknown in the Imperium, distrusted |
| 10 | Founding unrecorded | uncertain | quartered colours | a world now dead | descended from a lost Legion's line; it says so to no one |
**Size and state** (d6): 1 under strength, 300; 2–4 Codex strength, 1,000; 5 a non-Codex Chapter, 1,200; 6 near-destroyed, rebuilding with Primaris reinforcement (M42).
**Organisation:** ten companies of ~100 (veterans, four battle, four reserve, Scouts), plus Librarius, Armoury, Apothecarion and Reclusiam.
**M30–M31:** there are no Chapters, only the eighteen Legions of up to 100,000+ each and their chapters of ~1,000; build a Legion force instead (d6): 1 a single squad cut off; 2 a company of 100; 3 a chapter of 1,000 on detached duty; 4 a Legion expedition fleet of 10,000; 5 a Primarch's full host; 6 a Legion splinter of uncertain loyalty after 30005.

## A Titan Legio
| d6 | forge | strength | colours | way of war | quirk |
|---|---|---|---|---|---|
| 1 | Mars | 3 Imperators, 40 Warlords, 80 others | red and black | grand battle-line | its Princeps are linked to the forge's Fabricator |
| 2 | Ryza | 30 Titans | steel and blue | siege | refuses to leave a world once it has walked there |
| 3 | Lucius | 20 Titans | bronze and gold | fast strike with Warhounds | keeps old Heresy honours |
| 4 | Metalica | 25 Titans | silver and red | relentless advance | Titans speak in noise as they walk |
| 5 | a minor forge | 10 Titans | any | garrison | lost half its strength in the last war |
| 6 | a lost or traitor forge | 12 Titans | dark | terror | its Princeps hear the machine spirits screaming |
**Era:** *M30–M31:* the Legios are at full Crusade strength and split in the Heresy (30005–30014); traitor Legios include Mortis and Vulpa. *Late M41:* most at half strength. *M42:* a maniple of three is a great force.

## A Knight house
| d6 | world | allegiance | Knights | colours | quirk |
|---|---|---|---|---|---|
| 1 | feudal world of castles | Questor Imperialis (Throne) | 20 Knights | red and gold | its nobles duel for the right to pilot |
| 2 | forge-adjacent world | Questor Mechanicus (forge) | 15 Knights | blue and white | its Throne Mechanicum carries a dead king's voice |
| 3 | death world | Imperialis | 12 Knights | green and black | hunts megafauna as a rite |
| 4 | frontier | Mechanicus | 8 Knights | yellow and black | half its Knights are Armigers |
| 5 | fallen house | none | 5 Knights | stripped | its pilots carry a debt to someone |
| 6 | lost and found | uncertain | 3 Knights | old heraldry | its Knights are older than the Imperium |
**Era:** *M30–M31:* houses join the Crusade one by one, many through Mars; some side with Horus. *M42:* many are cut off in Nihilus.


===== FILE: generator/ships.md =====
# Generator — ships
type: dossier | src: canon | last: s0000 | tags: generator, ships, voidships, imperial navy, rogue traders, merchants, astartes, mechanicus, xenos, chaos, naming
one-line: Navy classes by era and how ships are named, merchant and rogue trader ships, Astartes, Mechanicus, xenos and Chaos ships, crews and the feel aboard

Sizes, weapons, boarding and life aboard are in `systems/voidships.md`; transit times in `systems/warp-travel/routes-and-times.md`. This file says what is in service when, what a ship is called and what she is like.

## Imperial Navy classes by era
| class | role | crew | M30–M31 | M32–M36 | late M41 | M42 |
|---|---|---|---|---|---|---|
| Cobra destroyer | torpedo escort | 15,000 | yes | yes | yes | yes |
| Sword frigate | escort | 20,000 | yes | yes | yes | yes |
| Firestorm / Falchion frigate | escort | 20,000 | — | Firestorm from M35 | yes | yes |
| Dauntless light cruiser | raider, picket | 35,000 | — | yes | yes | yes |
| Lunar cruiser | the line cruiser | 95,000 | yes, the Crusade's workhorse | yes | yes | yes |
| Gothic / Dominator / Tyrant cruiser | line variants | 90,000 | — | yes | yes | yes |
| Mars / Overlord battlecruiser | heavy cruiser | 100,000 | — | Mars from M32 | yes | yes |
| Avenger / Vengeance grand cruiser | heavy line | 120,000 | yes | yes, aging | rare relics | rare relics |
| Retribution / Emperor / Oberon battleship | fleet flagship | 250,000–300,000 | Retribution | all three | yes | yes |
| Gloriana battleship | a Primarch's flagship | 1,000,000+ | yes (twenty built) | lost or held as relics | Vengeful Spirit with Abaddon | Macragge's Honour returns |
| Cawl-pattern refits | Indomitus fleets | as hull | — | — | — | refitted older hulls, faster and better-shielded |
In M30–M31 the Navy is the Army's fleet arm, and the Legions' own fleets outgun it. From 30021 it is a separate service with battlefleets per Segmentum and sector.

## Navy and Imperial names
- **Patterns:** a virtue or verb (*Indomitable, Unbreakable, Vigilant, Dominion, Resolute*); a saint or hero (*Saint Thor's Mercy, Lord Solar Macharius, Admiral Hesk*); a battle or world (*Gethsemane, Battle of Hydra, Macragge's Fury*); *X of Y* (*Hammer of Thrace, Light of Ages, Sword of Retribution*). Canon: *Indomitable, Lord Daros, Imperial Wrath, Emperor's Wrath.*
- **M30–M31.** Crusade ships carry Terran or Legion-given names, no saints: *Hand of Light, Lux Victorum, Steadfast Terran, Reason's Lamp.* Army transports carry numbers: *Transport 1104-K.*
- **Invented, ready:** *Ultor's Reckoning, Saint Mina's Shield, Vigilant Sentinel, Honour of Gallium, Wrath of Hydraphur, Eternal Rectitude, Lord Admiral Vosk, Gate of Dawn.*

## Merchants and Rogue Traders
- **Merchant hulls** (bulk freighters, pilgrim ships, ore-haulers) are 1–4 km long, crew 2,000–20,000, rarely armed beyond turrets. Names are a house's boast, a prayer for safe passage or a joke: *Fortune's Mercy, Emperor's Bounty, Third Tithe, Heavy Grain, Pilgrim's Penance, Sixty Days, Old Ostrava, Indenture.* Free traders' names: *Lucky Heron, Rust Saint, Margin of Error, Last Candle.*
- **Rogue Trader vessels** are cruisers or light cruisers bought, inherited or stolen, often with xenos tech aboard and a Navigator family sworn to the house. Names are grand: *Emperor's Light, Sovereign's Pride, Spirit of Ambition, Wayward Daughter, Gilded Lance, Pax Varrine.* A Warrant names the ship as well as the man.
- **Pilgrim and penal ships** (M32 on) carry saints' names: *Our Lady of the Long Night, Saint Celestine's Path, the Ninth Penance.*

## Astartes ships
- **Heresy Legion fleets:** battle-barges, strike cruisers, Gloriana flagships, plus Navy hulls seconded to them. Names by Legion: Sons of Horus wrathful-classical (*Vengeful Spirit, Warmaster's Hammer*), Night Lords nightmares (*Nightfall, Covenant of Blood*), Dark Angels knightly (*Invincible Reason, Sword of Caliban*), Ultramarines civic (*Macragge's Honour, Samothrace*), Iron Hands iron (*Ferrum, Sisypheum*), World Eaters (*Conqueror*) (canon names except *Warmaster's Hammer, Sword of Caliban*).
- **Chapter ships (M31–M42):** a Chapter has 2–3 battle-barges and 6–20 strike cruisers, plus escorts. Names honour the Chapter's founder, homeworld or a vow: *Eternal Crusader* (canon), *Ironwind, Sword of Vigil, Pride of Thrace, Heart of Hesiod, Oath of Ancients, Remembrance.*
- **Feel.** Silent corridors of serfs bowing, chapel-decks heavy with banners, the armorium hammering, Marines training through the night; gene-seed vaults locked deep. Serfs know the ship as a monastery.

## Mechanicus ships
Ark Mechanicus (forge-ships up to 15 km, crew in hundreds of thousands, mostly servitors), Explorator vessels and forge-tenders. Names are Latin and hymnal: *Speranza* (canon), *Omnissiah's Grace, Ferrum Sanctus, Veritas Mechanicum, Lex Inviolata, Gloria Fabricae.* Inside: red light, binaric choirs, incense of oil; whole decks are machine shrines; servitors outnumber the living a hundred to one.

## Xenos ships
- **Aeldari:** solar-sailed wraithbone, silent, fast: *Flame of Asuryan* (canon), *Swift Sorrow, Starlit Grief, Ithandil's Song.* Crew small, ship partly alive.
- **Drukhari:** blade-hulls and raiders: *Whispering Agony, the Ninth Barb.*
- **Orks:** kroozers and roks built of scrap, named by their boss: *Da Kroozer, Gork's Rok, Badruk's Big Smasha, Kill Kan Krooza.* Crew thousands, shouting, fires everywhere.
- **T'au (M41–M42):** clean, gravitic hulls of the Explorer and Custodian classes (canon); names honour virtue: *Ky'nar Path, Spirit of Mont'ka.*
- **Necron:** tomb-ships and harvest ships, titles not names: *the Silent Harvest, Scythe of Szarekh.*
- **Votann (M42):** clan-holds with ancestor names: *Ironhold Ardrak, Grimnyr's Hearth.*

## Chaos ships
Old Imperial hulls defiled, or Hell-forged anew in the Eye. Names corrupted or dread: *Terminus Est, Planet Killer, Conqueror* (canon), *Black Ash, Saint's Bane, the Flayed Mother, Iron Vigil (once Imperial), Mouth of the Abyss, Sorrowmonger.* Crew: slaves in chains, mutants, cultists, daemon-bound machine spirits.

## Feel aboard (d12)
1. The air recyclers fail on one deck every third shift, and the crew pray through it.
2. The Navigator has not been seen in years; meals go to his sealed door.
3. A gun deck is a hereditary clan with its own dialect, saints and justice.
4. The machine spirit resents the captain; doors open slowly for him.
5. A cult meets in the bilge, and the Armsmen know.
6. The ship has a ghost: a dead officer seen on the bridge before every battle.
7. Gellar field flickers during transit; the walls are painted with wards.
8. The Commissar or ship's Confessor (M32 on) or Iterator (M30–M31) hangs a man every month.
9. Rats as large as dogs in the lower decks, eaten by the ratings.
10. The officers' decks are a lord's palace; the ratings' decks are a slum.
11. Astropaths' choir sings the same dream night after night.
12. The ship is older than the sector, and her records name a captain who is listed as still aboard.


===== FILE: generator/warbands-and-cults.md =====
# Generator — warbands and cults
type: dossier | src: canon | last: s0000 | tags: generator, chaos, warbands, heretic astartes, cults, genestealer cults, traitor guard, lodges, heresy
one-line: roll tables to build a traitor warband or a cult on an Imperial world, what each wants and how it shows itself, by era

Names come from `names-chaos.md`; the gods from `factions/chaos-gods.md`; how heresy is judged from `systems/law-and-heresy.md`. A warband or cult that will recur gets a faction card.

## A traitor warband
| d10 | origin | god | leader | ship | wants |
|---|---|---|---|---|---|
| 1 | a Sons of Horus / Black Legion company | undivided | an Exalted Champion seeking a Black Crusade's favour | a strike cruiser | slaves and a prize to bring Abaddon |
| 2 | a Night Lords claw | undivided, by contempt | a raptor-captain with a ruined voice | a frigate that runs dark | terror: a world that begs |
| 3 | Iron Warriors grand battery | undivided | a Warsmith | a grand cruiser and a siege train | a fortress to break, an engine to build |
| 4 | World Eaters warband | Khorne | a champion who no longer speaks | a battered cruiser | blood; the strongest foe in the system |
| 5 | Death Guard plague company | Nurgle | a Plague Lord, kindly and dreadful | a rot-hulled cruiser | a world to make a garden of |
| 6 | Thousand Sons cabal | Tzeentch | a Sorcerer with a Rubric host | an ancient grand cruiser | a library, a psyker, a relic |
| 7 | Emperor's Children host | Slaanesh | a Noise Marine lord | a gilded battleship | perfection: a singer, a duellist, a pain |
| 8 | Word Bearers host | undivided, as faith | a Dark Apostle | a battle-barge and a cult fleet | a world converted, and a daemon summoned |
| 9 | renegade Chapter | undivided or one god | a Chapter Master who broke his oath | the Chapter's old strike cruisers | revenge on the Chapter or Inquisitor who betrayed them |
| 10 | a mixed rabble | any | a warlord who murdered his way up | whatever ships they took | loot, ships, and to be noticed by a god |
**Size** (d6): 1 a squad of 10; 2 a company of 50; 3 100 Marines; 4 300 with cultist hordes; 5 1,000 and Traitor Guard; 6 a host under a Daemon Prince. **Sign before they strike** (d6): 1 the astropaths dream of a red eye; 2 a merchant ship comes in with no crew; 3 a moon goes dark; 4 the dead walk the sump for a night; 5 a cult rises at the same hour; 6 nothing at all.
**By era.** *M30–M31:* traitors are whole Legions with orders, logistics and the Warmaster's war plan; warbands do not exist until after the Siege (30014), when the routed Legions scatter into the Eye during the Scouring. *M32–M36:* warbands raid from the Eye and the Maelstrom; renegade Chapters are rare and hunted. *Late M41:* Black Crusades gather hundreds of warbands at once. *M42:* the Rift opens every route; warbands strike Nihilus at will, and Sanctus through the Nachmund Gauntlet.

## A cult on an Imperial world
| d10 | front (what it looks like) | true aim | leader | sign of it |
|---|---|---|---|---|
| 1 | a charitable society of the upper spire | Slaanesh: indulgence, a summoning at a ball | a widowed noblewoman | mirrors veiled, perfume too sweet |
| 2 | a guild or union | Khorne: a riot that drowns the hive in blood | a shift-boss | cut marks counted on forearms |
| 3 | a prayer circle (M32 on) or reading society (M30–M31) | Tzeentch: a secret to sell, a door to open | an archivist | blue fire seen in sealed rooms |
| 4 | a medicae hospice | Nurgle: plague to end all fear | a kindly surgeon | a sweet rotten smell, and the sick happy |
| 5 | a dock or water guild | undivided: control the hive | a guild-master | his men everywhere |
| 6 | a regiment's officer lodge | undivided: a mutiny | a colonel | handshakes and a sign |
| 7 | an underhive gang | any god | a mutant prophet | graffiti of an eight-pointed star |
| 8 | a noble house | ambition: power bought with daemon-pacts | the heir | ill luck for every rival |
| 9 | a Mechanicus faction | the Dark Mechanicum: forbidden knowledge | a magos | machines that run without rites |
| 10 | the Ecclesiarchy itself (M32 on) or the iterators (M30–M31) | any | a preacher | sermons that drift from scripture |
**Size** (d6): 1 a dozen; 2 a hundred; 3 a thousand; 4 a hab-district; 5 a hive's ruling class; 6 the whole world, already. **Stage** (d6): 1 hidden and recruiting; 2 testing the enforcers; 3 murders; 4 open rising begins in the sump; 5 the governor is theirs; 6 the summoning is tonight.
**By era.** *M30–M31:* cults are **lodges**: warrior lodges in the Legions and Army (Davin's spread before 30005), and secret believers in the Emperor-as-god (Lectio Divinitatus), a heresy under the Imperial Truth but loyal at heart. *M32–M36:* cults hide inside the young Ecclesiarchy; in the Age of Apostasy whole churches turn. *Late M41:* every world has one. *M42:* they rise together when the Rift opens.

## A Genestealer Cult (any era; the Imperium learns of them in M41)
| d6 | generation | front | what's happening |
|---|---|---|---|
| 1 | first: a single Patriarch below a mine | miners' sickness | workers go missing |
| 2 | second: hybrids in families | a miners' guild | mothers hide their children |
| 3 | third: hybrids in the enforcers | a church of the Four-Armed Emperor | the cult worships openly in the sump |
| 4 | fourth: purestrain-like children in the upper hive | a noble house | the governor's heir has strange eyes |
| 5 | Day of Ascension near | everywhere | the cult rises the night a hive fleet's shadow arrives |
| 6 | crushed but not dead | none | the Inquisition burned it, but one brood survived |

## Traitor Guard
Roll a regiment on `regiments-and-chapters.md`, then (d6): 1 mutinied under a cult commander; 2 sold by its colonel; 3 broke under daemonic terror; 4 a world's whole PDF turned; 5 a penal legion freed itself; 6 they believe they are still loyal. *M30–M31:* traitor Army regiments are the Warmaster's majority; Imperial Army units follow their Legion's oath.


===== FILE: generator/worlds-trouble.md =====
# Generator — what's wrong on this world
type: dossier | src: canon | last: s0000 | tags: generator, worlds, trouble, hooks, heresy, cults, rebellion, tithe, xenos, warp
one-line: a d100 table of what is wrong on a world, with an era table that replaces it for M30–M31, M32–M36, late M41 and M42

Every Imperial world has something wrong with it. Roll d100 on the main table, then d10 for your era: on a 1–3 the era table's entry of that number replaces the main result; on 4–10 the main result stands. The trouble is what is happening when the visitors arrive, and it gets worse while they stay. People and places it touches get names from the other generator files.

## Main table (any era, d100)
| d100 | what's wrong |
|---|---|
| 01–04 | The tithe is due and the world is short: the governor is emptying a hab-district or a province to make up the soldiers or the grain. |
| 05–08 | The governor is dead, mad or a child, and three relatives are raising private armies. |
| 09–12 | A cult has the water, the power or the dock guild, and nobody can prove it. |
| 13–16 | The astropath went silent or died; the world has heard nothing from outside for months. |
| 17–20 | A plague moves through the lower levels; the upper city has sealed the lifts. |
| 21–24 | The harvest, ore yield or manufactorum output has failed, and the Administratum will not accept the reason. |
| 25–28 | Xenos raiders have struck the outer settlements; the governor calls them pirates so he will not have to ask for help. |
| 29–32 | A wild psyker has manifested; the Black Ship is late and the mob is hunting anyone with odd dreams. |
| 33–36 | The guilds have struck. Shifts are idle, the enforcers are shooting, and the strikers' leader is decent and doomed. |
| 37–40 | A Rogue Trader or noble house is buying the world's loyalty with off-world goods; the governor sees a rival. |
| 41–44 | An archeotech dig turned up something the Mechanicus want, the governor wants, and nobody should touch. |
| 45–48 | A Navy press-gang swept the docks; half a district's men are gone and their families riot. |
| 49–52 | The Arbites precinct and the local enforcers are at open war over a jurisdiction. |
| 53–56 | A warp storm is close: dreams are bad, ships are late, a child spoke in a voice not his own. |
| 57–60 | A feral or mutant underclass has risen in the sumps, the wastes or the old quarter. |
| 61–64 | A regiment raised here has deserted or been reported lost, and the families want the truth. |
| 65–68 | Two great families are in a blood feud; duels, assassins and burned estates. |
| 69–72 | Water, air or food is being rationed after a reactor, recycler or crop failure; the rich are not rationed. |
| 73–76 | Something has woken in the deep places: a tomb, a hulk-crash, a sealed vault from the Dark Age. |
| 77–80 | A saint, prophet or Imperial-Truth zealot preaches in the streets and the crowds are growing. |
| 81–84 | The governor is secretly selling to xenos or the black market; his tithe accounts do not add up. |
| 85–88 | A murderer is loose in the high spire, and the victims are all connected to one office. |
| 89–92 | An Imperial force (a regiment, a Chapter, a Titan maniple) is billeted here, and its demands are ruining the world. |
| 93–96 | The world's records are wrong: it has been listed as dead, or as a different world, for a century. |
| 97–99 | Daemonic incursion has begun in one place; the governor has sealed the district and told no one. |
| 00 | Roll twice; the two troubles are the same trouble seen from two sides. |

## M30–M31: the Great Crusade and the Heresy (d10)
1. The world was brought to compliance last year; the old priests are hiding the temples' idols and the iterators are losing the argument.
2. Before 30005: a Legion's warrior lodge has drawn in the garrison's officers. After 30005: the governor has declared for Horus and has not told the people.
3. The Army garrison is due to leave with the Expedition fleet; the governor fears the old dynasty will rise the day it goes.

## M32–M36: the long age (d10)
1. (M32) A Second-Founding Chapter has arrived to claim this world as its recruiting ground, and the nobility resents it.
2. (M33–M34) The world declared for Nova Terra's Ur-Council in the Interregnum, and Terra's agents are coming to judge it.
3. (M35–M36) The Ecclesiarchy's tithe-collectors and Frateris militia are taking everything; Vandire's purge-lists name the governor.

## Late M41 (d10)
1. A Black Crusade is coming through the nearest warp route; refugees from the last world are camped at the spaceport.
2. A Genestealer Cult has reached its fourth generation; the governor's own guard has hybrids in it.
3. An Ork Waaagh! is building two systems away, or a Tyranid splinter's shadow in the warp has already silenced the astropaths.

## M42: the Era Indomitus (d10)
1. (Sanctus) An Indomitus fleet has arrived to take a war-tithe twice the world's grade, and a Primaris Chapter is billeted in the capital.
2. (Nihilus) The world has been cut off since 40999; a local saint, warlord or cult now rules, and the first Imperial ship in a century has just arrived.
3. (Either) The Rift's light in the night sky is driving people mad; Nurgle's plague, a Necron awakening or a Leviathan splinter is a month away.


===== FILE: generator/worlds.md =====
# Generator — worlds
type: dossier | src: canon | last: s0000 | tags: generator, worlds, hive-world, forge-world, agri-world, feudal-world, feral-world, death-world, shrine-world, knight-world, fortress-world, tithe, governance, sectors, naming
one-line: world types, tithe grades by type, population and governance tables, how sectors and worlds are named, by era; trouble on a world is in worlds-trouble.md

Tithe grades are defined in `systems/money-and-tithes.md`; local texture per world type is in `universe_texture.md`. Roll or pick a type, then population, governance and a trouble (`worlds-trouble.md`). File the result as a place card.

## World types
| d20 | type | what it is | usual tithe grade | typical population |
|---|---|---|---|---|
| 1–4 | hive | a few spire-cities on a poisoned crust; industry and soldiers | Exactis Tertius | 10–100 billion |
| 5 | forge | a Mechanicus world of manufactoria; owes the Imperium by treaty only | Adeptus Non | 1–20 billion |
| 6–8 | agri | one vast farm feeding hive worlds; few people, huge machines | Exactis Particular (food) | 50 million–1 billion |
| 9 | feudal | medieval kingdoms under an Imperial governor; levies and grain | Solutio Tertius | 100 million–2 billion |
| 10 | feral | tribes, no machines; the Imperium is a sky-god that takes children | Solutio Prima or Aptus Non | 1–100 million |
| 11 | death | jungle, ice, poison or fire that kills; tithes its survivors as soldiers | Decuma Particular (soldiers) | 1–50 million |
| 12 | shrine | a world of cathedrals, saints and pilgrims (M32 on) | Adeptus Non | 100 million–5 billion |
| 13–14 | civilised | ordinary towns and cities, mixed economy | Decuma Prima | 500 million–10 billion |
| 15 | mining | one ore, one company town or a thousand pits | Exactis Particular (ore) | 1–100 million |
| 16 | frontier | newly settled or retaken; outposts and prospectors | Aptus Non | 50,000–5 million |
| 17 | knight | a feudal world ruled by a Knight house in its Sacristan-forge citadels | Decuma Particular (Knights) or Adeptus Non | 100 million–1 billion |
| 18 | fortress | a garrison world on a border, bunkers and training grounds | Exactis Extremis (soldiers) | 1–5 billion |
| 19 | dead | depopulated by war, plague or Exterminatus; salvagers, relics, ghosts | none | 0–10,000 |
| 20 | roll twice: a hive on a death world, a shrine on a mining world, a forge-agri treaty world | — | the heavier | the larger |

## By era
- **M30–M31.** No shrine worlds (the Imperial Truth forbids worship; old temples are museums or barracks). Every world is either *compliant* (brought in by the Great Crusade, with an Imperial Commander and an Army garrison), *in compliance* (newly conquered, being rebuilt, iterators preaching), or *unbowed*. Tithes are set by the Crusade's Administratum and are lighter than later. Knight houses are new allies, often Mechanicum-sworn. After 30005, any world may have declared for Horus: the governor's choice decides it.
- **M32–M36.** The Codex splits sectors and fleets. Shrine worlds spread from M32; in the Age of Apostasy (M36) the Ecclesiarchy owns them outright and tithes doubled. Many frontier worlds are lost in the Nova Terra schism or the Reign of Blood and found again centuries later as feral.
- **Late M41.** Every type at its most worn. Fortress worlds face the Eye (Cadia's ring). Grades are centuries out of date: a hive pays as a civilised world, an agri world starves feeding a hive that died a century ago.
- **M42.** South of the Rift (Sanctus), worlds carry Indomitus war-tithes (one grade heavier) and Crusade garrisons. North (Nihilus), most worlds are cut off: they pay no tithe, run on their own law, and half believe the Emperor is dead. A dead world is far more common: roll d20 twice and take any 19.

## Population and governance
| d10 | population of the capital | governance | in the governor's way |
|---|---|---|---|
| 1 | 10,000 | a hereditary Imperial Commander from an old house | his own family |
| 2 | 100,000 | an elected council under a Lord Mayor, tolerated by the Adepta | the Arbites |
| 3 | 1 million | a military governor (a fortress or reconquered world) | the Munitorum |
| 4 | 5 million | a Mechanicus magos (forge or mining world) | the guilds |
| 5 | 20 million | a cardinal or abbess (shrine world, M32 on) | the Navy |
| 6 | 50 million | a Knight High King or Queen | a cult |
| 7 | 200 million | a guild or trading house (Navigator- or Rogue-Trader-backed) | a rival noble house |
| 8 | 1 billion | a governor appointed from off-world, hated as an outsider | the Ecclesiarchy (M32 on) or the Iterators (M30–M31) |
| 9 | 5 billion | a regency council (the governor is a child, mad or missing) | an Inquisitor (M31 on) |
| 10 | 20 billion | an Astartes Chapter (a Chapter world) or a Legion's war-council (M30–M31) | nobody dares |
A world's government answers to its sector's Lord Sector and to the Adeptus Terra; in daily life only the tithe ship, the Arbites precinct and the Navy picket are the Imperium.

## Naming sectors, subsectors and worlds
- **Sectors** take a star, a founder, a saint or a battle: *Calixis, Gothic, Jericho Reach, Koronus Expanse, Ophidian, Askellon* (canon). Invented: *Hesperax Sector, Sector Varrine, the Morrow Reach, Thule Sector, Sector Solace, the Ashen Marches.* Subsectors are the sector's quarters: a compass word or a ruling world (*the Drusus Marches, Malfian subsector, Varrine Spinward, Thule Coreward*). Segmentum directions: Spinward, Rimward, Coreward, Trailing.
- **Worlds** take one of:
  - a catalogue name + Roman numeral, the Administratum form: *Ostrava IV, Kessel VII, Hydra Cordatus* (canon), *Tarsus Primus, Gallium Minoris.*
  - a founder or saint: *Saint Mina's Rest, Drusus, Castellan's Hope, Vel's Landing.*
  - a word from Old Night kept by the locals: *Cadia, Krieg, Fenris, Catachan, Mordian* (canon); invented *Hollerith, Varn, Ystrad, Kallis, Bracken, Dovemoor.*
  - a description, often grim: *Hope's End, Grey Haven, Reprieve, Grave's Furrow, Penitence, Ashfall.*
  - **M30–M31 only:** a Crusade fleet's compliance number until renamed: *Sixty-Three Nineteen* (canon), *Thirty-Two Fourteen, One-Forty Twenty.*
- **Hives and cities** take a founder, a function or a direction: *Hive Primus, Hive Tarsus, Spire Vallance, Hive Ostrava Secundus, Lowtown, the Sumpwards, Gallowgate, Northpike.*

