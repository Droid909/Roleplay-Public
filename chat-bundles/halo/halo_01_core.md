# halo library — core
Part of this universe's library for chat play. Each original file begins with a `===== FILE: <path> =====` line; paths match the folder version (`universes/halo/<path>`).


===== FILE: universe.md =====
# Halo
type: universe | src: canon | last: s0000 | tags: military-science-fiction, games, novels

## Identity
Bungie's and 343 Industries' shooter series (Halo: Combat Evolved 2001 through Halo Infinite 2021, with Halo Wars, Reach and ODST) and its tie-in novels (The Fall of Reach, The Flood, First Strike, Contact Harvest, Ghosts of Onyx, Halo: Evolutions, The Cole Protocol, Halo: Fractures and others). The twenty-sixth century: humanity has spread across hundreds of colony worlds under the United Nations Space Command, fought its own rebels for thirty years, and in 2525 meets the Covenant, an alien theocracy that declares humanity an affront to its gods and burns world after world. Canon tiers: the games as played, then the main novels, then the remaining books and comics; Halopedia's cited pages settle the rest. Depth: the Insurrection and the Human–Covenant War (2490–2552), the years after it to Zeta Halo (2553–2560), and the Forerunner era, all at full detail.

## Sources
1. https://www.halopedia.org/<Page> — cited wiki (Halopedia); years, ranks, ship classes, characters, battle pages with day-dates. Works through WebFetch and curl.
2. https://en.wikipedia.org/wiki/<Page> — game and novel synopses, release order.
3. https://halo.fandom.com/wiki/<Page> — second wiki; blocked to fetch (403), use WebSearch snippets only.

## Calendar
Earth's Gregorian calendar on every human world and ship; real dates, leap years, weekdays (calendar.json, `"gregorian": true`). Header form `3 February 2525`. Clocks are 24-hour Military Time (`0600 hours`); ships and fleet orders run on Zulu time. Colonies keep Earth dates whatever their own day and seasons. The Covenant counts in Ages (the current one is the Age of Reclamation, proclaimed by the Hierarchs who took office in 2525), cycles and units; Covenant characters speak in those terms, headers never do.

## Rendering
- **UNSC voice.** Rank and surname (`Lieutenant Commander Keyes`, `Chief`), `sir` and `ma'am` regardless of sex for officers, Navy ranks aboard ship, Marine ranks on the ground. Radio: call sign first, then message; `copy`, `Oscar Mike` (on the move), `Charlie Mike` (continue mission), `Bravo Foxtrot`, `solid copy`. Military Time spoken as `zero-six-hundred`. Acronyms are said as words or letters the way soldiers say them: ODST (`O-D-S-T` or "Helljumpers"), MAC (`mack`), ONI (`oh-nee`).
- **Spartans** carry a name and a three-digit number, written `John-117`, `Kelly-087`; Spartan-IIIs `Lucy-B091`, `Kat-B320`. Fellow Spartans and close officers use the first name; a Marine says `Chief`, `Spartan` or `sir`. MJOLNIR armour is described by what it does on the page: a shield shimmer of gold that flares and collapses with a falling whine, a recharge chime, a visor HUD with motion tracker and shield bar the POV reads. A Spartan's speed, size (over two metres in armour, half a ton) and silence are shown, never measured in narration.
- **Weapons and effects.** UNSC guns are ballistic and loud: the MA5B rifle's chatter and ammo counter, the shotgun's boom, the sniper's crack, brass on deck. Covenant plasma is light and heat: green-blue bolts from a plasma rifle, a pistol's overcharge glowing green, needles of pink crystal that home in and burst, the blue-white sizzle of an energy sword, a plasma grenade that sticks and glows blue. Plasma melts armour and cooks flesh; a stuck grenade is death. Figures (rounds, shield percentages, reactor output) are spoken by a person or read off a HUD, never stated by narration.
- **Ships and space.** UNSC ships: `UNSC Pillar of Autumn`, class plain (Halcyon-class light cruiser), name italic in prose: *Pillar of Autumn*. Slipspace: a ship opens a rupture, a black-violet tear, and drops out with a flash; human jumps are slow and imprecise (see systems/travel.md), Covenant jumps fast and exact. The MAC gun fires with a hull-deep thud and the lights dim; Covenant plasma torpedoes arc and steer. Covenant ships are purple-blue curved hulls lit from inside; humans call them by class (CCS-class battlecruiser), the Covenant by name (`the Truth and Reconciliation`). Glassing: orbiting ships pour plasma until the ground turns to a smoking, cooling plain of glass.
- **AI.** Smart AIs are holograms on a pedestal, a few inches to a person's height, with a chosen look and a voice of their own; they speak in roman type and answer instantly. Cortana is blue-violet with data scrolling over her skin. Dumb AIs are voices or plain icons.
- **Covenant speech.** Each species speaks its own tongue, reported in English: Sangheili formal, archaic, contemptuous (`Demon` for Spartans, `heretic`, `the Great Journey`); Unggoy squeaky, fearful, comic through methane masks; Jiralhanae boastful, guttural. Words kept as is: Sangheili, Unggoy, Kig-Yar, Jiralhanae, Mgalekgolo, Yanme'e, Huragok, San'Shyuum; to UNSC troops they are Elites, Grunts, Jackals, Brutes, Hunters, Drones, Engineers, Prophets. Sangheili names carry their honour suffix (`'ee` for a warrior in service, `'ee` dropped and `'Vadam` kept when disgraced). The Forerunners are gods to the Covenant, a lost race to the few humans who learn of them; the Flood is unknown to the UNSC until Installation 04; before it, only the lost crew of the Spirit of Fire meet it (2531).
- **Money and units.** Credits (`cR`, `two hundred credits`) on the colonies; metric distance (`klicks`, metres, kilos); kilometres per second in space; astronomical units and light-years in briefings.

## Peoples
- **Humans**, about 39 billion before the war across Earth, the Inner Colonies (dense, industrial, near Earth) and the Outer Colonies (frontier farm and mining worlds, the first to burn). Colonists speak English with local accents and borrowed Hindi, Spanish, Mandarin and Pashto; the Insurrection is strongest in the Outer Colonies.
- **San'Shyuum** (Prophets): thin, long-necked, frail; ride gravity thrones; rule the Covenant through the Hierarchs and the Ministries.
- **Sangheili** (Elites): over two metres, four-mandibled jaws, reverse-jointed legs, energy shields; the Covenant's warrior aristocracy, clan-bound, ruled by kaidons on Sanghelios; fight for honour.
- **Unggoy** (Grunts): short, squat, breathe methane through rebreathers, carried in their millions as cannon fodder; superstitious, kept low.
- **Kig-Yar** (Jackals): bird-like raiders and snipers, carry wrist shields, sail as privateers; despised mercenaries.
- **Jiralhanae** (Brutes): huge furred apes, pack-ruled by chieftains; brought late into the Covenant and rising through the war; they harvested Harvest's colonists from the start.
- **Mgalekgolo** (Hunters): colonies of Lekgolo worms in heavy armour plate, always in bonded pairs, fuel-rod cannon arm.
- **Yanme'e** (Drones): insectile hive workers and fliers.
- **Huragok** (Engineers): floating, gas-sac tinkerers who only fix things; they treat any machine, human or Covenant, alike.

## Geography
- Earth (Sol), with Mars, Luna and the Jovian moons; UNSC HQ at Sydney, ONI HQ at Sydney's Bravo-6, HIGHCOM.
- Reach (Epsilon Eridani), 10.5 light-years from Sol: the UNSC's fortress world, its shipyards, Spartan training and Fleet Command; falls August 2552.
- Inner Colonies: Reach, Sigma Octanus IV, Tribute, New Harmony, Jericho VII.
- Outer Colonies: Harvest (Epsilon Indi, first contact), Arcadia (Procyon), Madrigal (23 Librae), Eridanus II, Biko, Draco III, Sargasso.
- Covenant space: High Charity (the holy city), Sanghelios (Urs), Doisac, Balaho, Eayn, Joyous Exultation.
- Installation 04 (Alpha Halo), a ring 10,000 km wide orbiting Threshold in the Soell system.

## Naming
In universe_naming.md, with the texture banks per region.

## Register
A war story of loss and grim professionalism, written grounded and real. Planets die in an afternoon; most people in a glassing do not escape. Marines swear freely (`hell`, `damn`, crude jokes); Johnson is profane and funny. Spartans are spoken of with awe and some fear; their abduction as children is ONI's darkest secret. Death is final: no returns, no cloning. Humour lives in Marines and Grunts; despair lives under the official line that the war is being won.


===== FILE: calendar.json =====
{
  "name": "Gregorian calendar (Earth reckoning, kept by the UNSC on every colony)",
  "months": [
    {"name": "January", "days": 31},
    {"name": "February", "days": 28},
    {"name": "March", "days": 31},
    {"name": "April", "days": 30},
    {"name": "May", "days": 31},
    {"name": "June", "days": 30},
    {"name": "July", "days": 31},
    {"name": "August", "days": 31},
    {"name": "September", "days": 30},
    {"name": "October", "days": 31},
    {"name": "November", "days": 30},
    {"name": "December", "days": 31}
  ],
  "seasons": [],
  "weekdays": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
  "times_of_day": ["dawn", "morning", "midday", "afternoon", "evening", "night"],
  "format": "{day} {month} {year}",
  "gregorian": true,
  "epoch_note": "Years are Earth years AD; the year number is the real one (first contact with the Covenant at Harvest falls in February 2525; the Fall of Reach in August 2552). Real Gregorian dates, leap years included, weekdays computed. Every human world and ship keeps Earth's calendar and the 24-hour clock in Military Time (Zulu on ships); a colony's local day and seasons are in its place entry. Seasons are left empty because they differ by world. Scene header form: 3 February 2525. Covenant reckoning (Ages, cycles, units) is in universe.md and is never used for headers."
}


===== FILE: generator.md =====
# Generator — Halo
type: dossier | src: canon | last: s0000 | tags: generator, naming, prices, colonies, ships, npcs
one-line: quick rules for inventing names, prices, colonies, ships, worlds and stock NPCs that fit Halo, 2490s–2552

Use it for whatever canon leaves unnamed. Pick from a table or roll on it, then record the result as fact in the campaign's save. Elsewhere in the library:
- `universe_naming.md`: the short naming rule per species and the texture banks. The full banks are in `generator/names-human.md` and `generator/names-covenant.md`.
- `systems/money-and-prices.md`: the credit, pay and the canon price list. The table below only adds to it.
- `systems/travel.md`: every transit time. Never work one out from light-years.
- `systems/unsc-ships.md`, `systems/covenant-ships.md`: class sizes, crews, weapons. `generator/ships.md` covers names and the feel aboard.
- `systems/unsc-ranks-and-structure.md`: ranks, unit sizes, forms of address.

## Prices quick table
These are everyday prices on a loyal colony, 2525–2552, and they agree with `money-and-prices.md`. Before 2525 take a fifth off. A world under threat pays double for anything that comes in by ship. The black market charges about 1.5× list for military goods, and 3× when a garrison is nearby.

| item | price |
|---|---|
| beer, colony bar / imported Earth bottle | cR 4 / cR 11 |
| shot of local hooch / real Earth whisky | cR 3 / cR 18 |
| bottle of colony-made liquor | cR 15 |
| coffee, cantina | cR 1.50 |
| meal in a diner / good restaurant | cR 12 / cR 45 |
| moa burger combo | cR 12.99 (canon: Halopedia Credit) |
| pack of cigarettes or cigars | cR 6 / cR 20 |
| bunk in a spaceport hostel | cR 25 a night |
| night in a colony hotel | cR 60–150 |
| bus or maglev fare / cab across town | cR 2 / cR 15 |
| ticket to the next colony over, awake, freighter cabin | cR 900 |
| same trip in a cryo berth | cR 400 |
| passage, Outer to Inner Colony | cR 3,000 |
| hydrogen fill for a truck | cR 40 |
| used civilian Warthog-pattern truck (unarmed, no turret) | cR 14,000 |
| new civilian Warthog-pattern truck | cR 30,000 |
| work jacket and boots | cR 90 |
| data pad / cheap comm handset | cR 300 / cR 80 |
| clinic visit / biofoam canister, black market | cR 80 / cR 250 |
| hunting rifle, licensed | cR 800 |
| M6 pistol, black market | cR 2,400 (list cR 1,615) |
| MA5-series rifle, black market | cR 2,500 |
| crate of 7.62 mm ammunition (1,000 rounds) | cR 600 |
| M9 grenade, black market | cR 120 |
| forged colonial ID that passes a colony check | cR 4,000 |
| forged ID that passes a UNSC checkpoint | cR 15,000 |
| bribe for a dockmaster or customs clerk | cR 200–1,000 |
| smuggler's run, one system, no questions asked | cR 20,000 and up |
| hiring a used freighter with crew for a month | cR 60,000 |
| hostess's company in a dive bar | cR 500 (canon: Halopedia Credit) |

## Quick rules for inventing things that fit
1. UNSC technology is ballistic, heavy and repaired with spare parts: brass, tape, stencilled numbers, nothing new.
2. Covenant technology is plasma, curved and purple. Its users never repair it or understand it; Huragok do the repairs, and the rest pray over it.
3. No human understands Forerunner technology before 2552. ONI hoards every scrap and nothing it finds works the way it was meant to.
4. Before 2525 every colony has an insurgent angle: a cell, a sympathiser on the council, a bombed depot. After 2525 every Outer Colony has a glassing clock.
5. Humans lose almost every space battle. A win costs three ships for one, and the ground war buys time.
6. When the Covenant arrives at a world it scouts with a few ships, lands troops to hunt relics, kills everything it meets, and then glasses the world from orbit.
7. News moves only as fast as ships. A colony learns of a battle weeks after it happens (`communications.md`).
8. Since the Cole Protocol, every human ship that runs purges its navigation data. No Covenant force can be led to Earth.
9. Covenant species stay in their castes. A Sangheili commands, the Unggoy and Kig-Yar die first, the Jiralhanae resent it, and nobody questions a San'Shyuum.
10. Civilians have no armour and little warning. Evacuation is the drama: too few ships, too many people.
11. ONI is behind anything strange. A ship that isn't on the registry, a quarantined valley or a missing colony all lead back to Section Three.
12. Marines talk, joke and swear. Covenant soldiers chant, boast and bark. Spartans say almost nothing.

## Dossier
- `generator/names-human.md`: human names by world and role, insurgent aliases and cells, Spartan names, team names, call signs.
- `generator/names-covenant.md`: full naming rules, syllable banks and ready names for every Covenant species.
- `generator/npcs.md`: twenty stock NPCs by side, each with look, tic and want, and how rank shows on them.
- `generator/ships.md`: ship names (UNSC by class, Covenant word bank, civilian), quick-builds for six ship types and a quirk table.
- `generator/worlds.md`: naming stars and colonies, roll tables for Inner and Outer Colony worlds, and a stock settlement layout.
- `generator/names-by-region.md`: twenty regions of Earth and the colonies, each with given names and surnames.
- `generator/names-covenant-ranks.md`: Covenant figures by species and rank, with armour, ready names and forms of address.
- `generator/npcs-more.md`: twenty more stock NPCs with look, voice and want: CMA and CAA, rebels, ONI, civilians, Covenant.
- `generator/ships-by-period.md`: what each navy flies in each period 2490–2552, with canon and ready names and fleet sizes by year.
- `generator/colony-worlds.md`: twenty canon colonies with star, climate, industry, people and fate by year.
- `generator/colony-worlds-roll.md`: sixteen ready-made colonies with fates, for worlds canon leaves blank.
- `generator/encounters-human-space.md`: random encounters for a colony town, a UNSC ship, a rebel cell and the Rubble.
- `generator/encounters-war.md`: random encounters at the front and aboard a Covenant ship.
- `generator/news-and-rumours-2490-2524.md`, `generator/news-and-rumours-2525-2552.md`: what people hear year by year, news and rumour.
- `generator/jobs-and-cargo.md`: jobs and contracts with pay and twist, and cargoes with value and trouble.
- `generator/weather-and-terrain.md`: terrain, weather and hazards by world type, and the day's weather.
- `generator/callsigns-and-radio.md`: unit and craft call signs, UNSC and Covenant radio chatter, brevity words.
- `generator/insurrection-cells.md`: twenty rebel cells with world, leader alias, method and signature.


===== FILE: universe_naming.md =====
# Naming and texture — Halo
type: dossier | src: canon | last: s0000 | tags: naming, texture, species, colonies
one-line: how names are formed per species and culture, and texture banks per region

## Naming
Full banks and rules: generator/names-human.md, generator/names-covenant.md, generator/ships.md, generator/worlds.md.
- UNSC personnel: any Earth name, often mixed heritage: `Avery Johnson`, `Jacob Keyes`, `Miranda Keyes`, `Preston Cole`, `Jilan al-Cygni`. A new Marine is named the same way: a first name and surname from any Earth culture.
- Spartan-IIs: a first name, abducted at six: `John`, `Kelly`, `Fred`, `Linda`, `Will`. Spartan-IIIs: a first name and `B` or `G` plus three digits.
- Sangheili: one personal name and a clan name with a suffix of rank: `Thel 'Vadamee`, `Rtas 'Vadumee`, `Ripa 'Moramee`.
- Unggoy: two short syllables, often doubled: `Yayap`, `Dadab`, `Kwassass`. Kig-Yar: harsh short names: `Reth`, `Krith`; the prefix `Chur'R-` marks a shipmistress: `Chur'R-Yar`. Jiralhanae: Latin-sounding: `Tartarus`, `Maccabeus`, `Bracktanus`. San'Shyuum Hierarchs take titles: `the Prophet of Truth`, `of Mercy`, `of Regret`. Huragok: a descriptive phrase: `Lighter Than Some`, `Easy Rising`.
- Ships: UNSC by virtue or place: *Pillar of Autumn*, *Iroquois*, *Everest*, *Gettysburg*; Covenant by religious phrase: *Truth and Reconciliation*, *Long Night of Solace*, *Rapid Conversion*.

## Texture
- Colony worlds, their climates, cities and what they make: generator/worlds.md.
- Outer Colonies farm worlds (Harvest): grain belts to the horizon, JOTUN agricultural machines tended by AI, a space elevator (Tiara) to orbit, Utgard and Gladsheim cities, county fairs, militias in mismatched gear.
- Reach: pine-forested highlands and stormy seas, military fortress cities (Viery, New Alexandria), the orbital MAC platforms, Spartan training in the Highland Mountains under Chief Petty Officer Mendez.
- Ships: recycled air, grey decks, cryo bays humming, MREs and coffee, the hum of the reactor, red alert klaxons, Marine joking in the mess.
- Covenant: purple and blue light, curved alloy walls, chanting, gravity lifts, methane tanks, the smell of ozone after plasma.
- Sayings: `Semper Fi`; ODST `We go feet first`; `Were it so easy`; Covenant `Wort wort wort` (an Elite's warcry as Marines hear it).


===== FILE: generator/callsigns-and-radio.md =====
# Generator — unit call signs and radio chatter
type: dossier | src: canon | last: s0000 | tags: generator, call-signs, radio, comms, brevity, unsc, covenant, insurrection
one-line: call signs for units, ships and aircraft, and sixteen lines of radio chatter for each side, ready for a battle scene

How radio sounds on the page and how fast messages travel: `systems/communications.md`. Naming patterns for teams and personal call signs: `generator/names-human.md`.

## Unit and craft call signs (d16)
| d16 | unit | pattern | canon | ready |
|---|---|---|---|---|
| 1 | Navy dropship | letter word + three digits | Echo 419, Bravo 022, Echo 216 | Kilo 330, Victor 104, Lima 562 |
| 2 | ODST squad | letter word + number word | Alpha-Nine | Bravo-Six, Delta-Four, Foxtrot-Two |
| 3 | Marine platoon or section | letter word + number | Bravo-Two | Charlie-One, Hotel-Three |
| 4 | Army fireteam | number + letter word | 3 Charlie | 2 Bravo, 6 Delta, 4 Echo |
| 5 | Spartan-II team | colour | Blue, Red, Gold, Green, Gray, Black | Silver, Amber, White |
| 6 | Spartan-III team | single word | Noble, Katana, Saber, Gladius | Lantern, Hatchet, Ember |
| 7 | Spartan in a team | team + number | Noble Six, Blue One (John-117) | Lantern Three |
| 8 | Fighter squadron | animal or weapon + number | Longsword Squadron Delta | Wolfhound Two, Lancer Five |
| 9 | Sabre flight, Reach | word + number | Noble Six in a Sabre | Falchion One |
| 10 | Command post or base | place + "Actual" or a word | Sword Base, Camp Hathcock, Crow's Nest | Hilltop Actual, Anvil Base |
| 11 | Ship on the net | the ship's name | Pillar of Autumn, In Amber Clad | — |
| 12 | Commander of any unit | "Actual" after the call sign | — | Bravo-Six Actual |
| 13 | Ship's AI | its name | Cortana, Sekmet, Auntie Dot | Ardent, Molly |
| 14 | Covenant unit, as UNSC hears it | Covenant word mangled by translators | — | "Blessed Lance," "Third Scythe" |
| 15 | Rebel cell on the net | bird, tool or place word | — | Sparrow, Halyard, Plowshare |
| 16 | Civilian freighter | its registry name | Bulk Discount, Floral Express | Mother's Patience |

## UNSC radio chatter (d16)
1. "Contact front, multiple hostiles, Grunts and Jackals, two hundred metres."
2. "Bravo-Two, Kilo 330, two minutes out, pop smoke and I'll find you."
3. "Banshees, Banshees, inbound from the north, low and fast!"
4. "Command, Alpha-Nine Actual, we are pinned, request fire mission, grid follows."
5. "Negative, no air support, all birds are tasked, you are on your own."
6. "Man down, man down, corpsman up!"
7. "Hunters on the bridge, I say again, Hunters on the bridge, we need a rocket."
8. "All units, fall back to Phase Line Bravo, I say again, Bravo."
9. "This is Pillar of Autumn, all stations, Cole Protocol is in effect, purge your nav data."
10. "Sniper, three o'clock, the tower, he's got a beam rifle."
11. "Lima Charlie, I read you five by five."
12. "Phantom dropping troops behind us, they're flanking!"
13. "Fire in the hole!"
14. "WINTER CONTINGENCY is declared, all personnel to battle stations."
15. "Say again your last, you're breaking up, Covenant are jamming."
16. "Oscar Mike, let's go, move, move!"

## Covenant chatter, as heard or translated (d16)
1. "The Demon is here!" (Unggoy, fleeing a Spartan)
2. "For the Great Journey!"
3. "Wort wort wort!" (Sangheili battle cry, untranslated)
4. "Find them! Leave none alive!"
5. "Heretics! You will burn with your world!"
6. "Grenade! Run!" (Unggoy)
7. "The Prophets will not forgive this!"
8. "Hold the line, brothers; the Hierarchs are watching."
9. "Bring me the human's head, and I will grant you honour."
10. "Hunters, crush them!"
11. "The shields fail! We must withdraw!"
12. "Glassing begins at the next turn. Withdraw all warriors."
13. "Do not fire on the relic. Take it whole."
14. "Brute, you forget your place." (Sangheili to Jiralhanae, before 2552-11)
15. "The split-lips betray the Prophets!" (Jiralhanae, after 2552-11-3)
16. "Methane! I need methane!" (Unggoy)

## Brevity words
Contact, Tango (enemy), Oscar Mike (on the move), Lima Charlie (loud and clear), Actual (the commander), Danger close, Winchester (out of ammunition), Bingo (low fuel), Broken arrow (position overrun), Splash (target destroyed), Wilco, Say again.


===== FILE: generator/colony-worlds-roll.md =====
# Generator — ready colony worlds to roll
type: dossier | src: canon | last: s0000 | tags: generator, colonies, worlds, invented, fates, outer-colonies, inner-colonies
one-line: sixteen ready-made colony worlds, each with star, climate, industry, people, temper and fate year, for any scene canon leaves blank

Use these when a scene needs a world canon does not name. Once used, a world's line is fact; file it as a place. Fates are set so they never clash with canon worlds (`generator/colony-worlds.md`). Before its fate year a world is at peace; its rebel temper matters most before 2525.

| d16 | world | star | climate | industry | people | temper before 2525 | fate |
|---|---|---|---|---|---|---|---|
| 1 | Kestrel's Rest | Gliese 667 | windy grass steppe | cattle ranching | 400,000 | quiet; a URF arms cache in the hills | glassed 2529 |
| 2 | Port Ilium | HD 40307 | warm archipelago | fish and kelp processing | 1.5 million | smugglers' haven | evacuated 2533; glassed 2534 |
| 3 | Thessaly | Beta Hydri | dry, mountainous | copper and titanium mines | 900,000 | strikes; a mine union with rebel ties | glassed 2537 |
| 4 | New Dakota | Gliese 581 | cold prairie | grain, rail | 3 million | loyal; one rebel bombing in 2519 | glassed 2540 |
| 5 | Selene's Gate | 61 Virginis | temperate, two moons | slipspace relay hub, trade | 12 million | loyal | defended 2541; glassed 2544 |
| 6 | Okavango | Mu Arae | wet savannah | livestock, safari tourism | 800,000 | rebel country in the north | glassed 2536 |
| 7 | Halcyon Reach | Epsilon Reticuli | cool oceans and islands | shipping, desalination | 2 million | loyal | evacuated 2546; abandoned |
| 8 | Vashti | Gliese 832 | hot desert under domes | deuterium refining | 300,000 | company town, unrest | glassed 2531 |
| 9 | Lisbon Minor | Iota Horologii | mild coast | wine and orchards | 1 million | sympathisers on the council | glassed 2539 |
| 10 | Corinth Deep | 70 Ophiuchi | forested canyons | timber, resins | 600,000 | open rebellion 2510–2516 | glassed 2542 |
| 11 | Hallam | Delta Pavonis | cold, glaciers | research stations, ONI site | 50,000 | loyal; quarantined valley | bombed by ONI 2547 to deny data |
| 12 | Saint-Ombre | Gliese 433 | jungle moon of a gas giant | xenobotany, pharmaceuticals | 4 million | quiet | glassed 2548 |
| 13 | Calder's World | Eta Cassiopeiae | temperate, Inner Colony | foundries and Army depots | 80 million | loyal | stands; refugees swell it in 2552 |
| 14 | Ingrid's Landing | Gliese 876 | short summers, long winters | dairy and fish, Norwegian charter | 250,000 | quiet | glassed 2527 |
| 15 | Nueva Valencia | Gliese 86 | warm plains | cotton, cattle | 1.8 million | rebel cells in the towns | glassed 2532 |
| 16 | Arkhangel | Sverdlovsk | arid canyons near Talitsa | mining, prison labour | 700,000 | rises with Talitsa 2493, 2516, 2520 | glassed 2538 |

## Using a world
- Give it a capital (the colony ship's landing site or the spaceport), a garrison from `generator/worlds.md`, and one hook.
- Before 2525, ask who the rebels are; after, ask how long until the glassing clock runs out and how many ships there are to leave on.


===== FILE: generator/colony-worlds.md =====
# Generator — colony worlds and their fates
type: dossier | src: canon | last: s0000 | tags: generator, colonies, worlds, inner-colonies, outer-colonies, glassing, fates
one-line: twenty human worlds with star, climate, industry, people and the year each falls, so a GM knows what still stands in any year

Roll d20 for a world, or pick one. A world is whole and peaceful before its fate year unless the row says otherwise; after it, its people are refugees and its name is a memorial. Read the place file where one exists for layout and roster (`places/_index.md`). Stars, climates and fate years are canon where the place file gives them (canon: Halopedia, per world); the rest is fixed here. Invented worlds to roll: `generator/colony-worlds-roll.md`.

| d20 | world | star | climate | industry | people | fate by year |
|---|---|---|---|---|---|---|
| 1 | Harvest | Epsilon Indi | temperate plains, short summers | grain under JOTUN machines; the Tiara's freight | 300,000 (2525) | first contact 2525-2-11; glassed 2525–2531; retaken by Cole 2531 |
| 2 | Madrigal | 23 Librae | warm valleys, high plateaus | farming, mining, the arts | 2 million | glassed 2528; survivors build the Rubble |
| 3 | Biko | Kolaqoa | pink-tinged farmland, mild | farming, orbital shipyards | 8 million | falls 2526-3 after five days; atmosphere set alight |
| 4 | Bliss | Faelith | mild, settled | trade and farming | 500 million | glassed in an hour 2526-2-13 |
| 5 | Etalan | Igdras | cold steppe under a shield volcano | nomad herding | 10 million in 100,000 camps | glassed and smothered in ash 2526-3 |
| 6 | Circinius IV | Circinius | forested river valleys | timber and shipping; Corbulo Academy | 40 million | overrun and part-glassed 2526-4-26 |
| 7 | Arcadia | Procyon | jungle and resort coasts | tourism, farming | 3 million (2531) | attacked 2531-2; held; glassed 2549-9 |
| 8 | Eridanus II | Eridanus | rural, clean, cool | farming; fine schools | 4 million | rebel haunt 2494–2525; glassed 2530 |
| 9 | Dwarka | Chosolor | half-terraformed forest | logging; a rebel camp | 1 million | besieged and glassed 2530 |
| 10 | Jericho VII | Lambda Serpentis | green seas and palm-grass plains | fishing, light farming | 600,000 | rebel ground 2522–2525; first raided 2532; glassed 2535 |
| 11 | New Harmony | Constance | cold continental | heavy industry, Slavic charter | 60 million | naval victory 2537; glassed 2538 |
| 12 | Alluvion | its own sun, first of the Outer Colonies | warm ocean world | fishing, kelp, trade | 30 million | glassed 2542–2543 |
| 13 | Actium | Erem | dense jungle | timber, resins; tower city in the canopy | 6 million in Erem City | the 53rd Armored's last stand; glassed 2545-5 |
| 14 | Draco III | Draco | water world with gold-lit seas | fishing, leisure | 15 million | invaded 2545; a Covenant hunting ground after |
| 15 | Sansar | Sweorice | cold, quiet | farms, Swedish charter | 2 million | glassed 2546 |
| 16 | Meridian | Hestia (moon of Hestia V) | green jungle moon | farming; Chalybs tank works | 50 million | Sundered Legion war 2495 on; invaded 2548; glassed 2551-12-20 |
| 17 | Fumirole | Volanus | geothermal: basalt plateaus, steam fields, hot lakes | geothermal power, minerals | 90 million | rebel haunt; glassed spring 2552 |
| 18 | Sigma Octanus IV | Sigma Octanus | humid jungle and warm coasts | leave world, trade; Côte d'Azur | 25 million | held 2552-7-18; spared to the war's end |
| 19 | Tribute | Epsilon Eridani | old volcanic country, smoky factory skies | foundries, factories, a ship graveyard in polar orbit | 400 million | rebel bombing front 2524; half destroyed 2552-8-6 to 11-3; survives |
| 20 | Reach | Epsilon Eridani | temperate continents, highlands, cold seas | the UNSC's military heart; shipyards, academies | 703 million (2535) | falls 2552-8-30; glassed to 2552-9-27 |

## Earth and the core
Earth (Sol): about 10 billion; the UEG's capital at Sydney; untouched until 2552-10-20. Mars: industrial, home of the ODSTs; raided 2552-11. Luna: domed cities and ONI's far-side base. The Inner Colonies around Epsilon Eridani stand until Reach; the Covenant never find Earth by searching, only by a Forerunner portal.

## How fast the frontier falls
- 2525–2531: the Covenant burn the Outer Colonies nearest Harvest, one every few months.
- 2532–2545: one or two worlds a year; UNSC wins are rare and costly.
- 2546–2551: the Covenant reach the Inner Colonies; whole sectors are evacuated.
- 2552: Reach falls; by year's end the Covenant are at Earth.


===== FILE: generator/encounters-human-space.md =====
# Generator — encounters in human space
type: dossier | src: canon | last: s0000 | tags: generator, encounters, colony-town, unsc-ship, rebel-cell, rubble
one-line: random encounters for a colony town, a UNSC ship, a rebel cell and the Rubble, twelve each, with the years they fit

Roll d12 on the table for where the scene is. Read each result against the year: a line marked "pre-2525" or "war" only fits then. Each line is a situation, not an ending: it needs a person (`generator/npcs.md`, `generator/npcs-more.md`) and a reason to care.

## Colony town (d12)
1. A militia patrol in mismatched kit stops strangers at the edge of town and asks for papers they cannot read.
2. A JOTUN harvester has stalled across the main road; its farmer is arguing with the colony AI.
3. Pre-2525: a rebel leaflet drop at dawn; by noon colonial police are searching every barn.
4. War: the evacuation siren is tested at noon; half the town ignores it, half starts packing.
5. A CAA census clerk with a tablet and a Marine escort wants to count every adult.
6. A freighter crew in the cantina is paying for drinks with Earth credits and asking about the old mine road.
7. Funeral procession for a local boy killed with the Marines; his mother wants to know how he died.
8. ONI-looking strangers in clean boots buying land around a dig site nobody is told about.
9. A storm knocks out the comms relay; the town is cut off for three days and rumours fill the gap.
10. A black-market dealer sells "real Marine armour" out of a truck; half of it is stolen, half fake.
11. War: refugees from a glassed world arrive by freighter, hungry and too many for the town.
12. A recruiting officer sets up in the square with a holo of Spartans and a stack of forms.

## UNSC ship (d12)
1. Battle stations drill at 0300; a green crewman freezes at a hatch.
2. Two Marines are fighting in the mess over a card game; the gunny arrives first.
3. The ship's AI asks a strange question it says is "for a study."
4. A cryo pod fails on wake-up; the sleeper is alive but does not remember who they are.
5. A sealed ONI crate in the hold is humming; the quartermaster has orders not to open it.
6. War: a distress call on an open channel from a colony freighter; the captain must choose between orders and lives.
7. The Cole Protocol drill: the navigator must purge the nav data in ninety seconds while the clock runs.
8. Pre-2525: a search of an Outer Colony freighter finds weapons hidden under grain.
9. A Pelican comes back with battle damage and one crewman missing.
10. A chaplain holds a service for a ship lost with all hands; the crew who knew them stand at the back.
11. Rumour that Spartans are aboard in a sealed section; nobody has seen them.
12. A reactor fault cuts power to one deck; red light, cold air, and something moving in the dark.

## Rebel cell (d12)
1. The cell's safe house has a new tenant downstairs, and he asks too many questions.
2. A weapons drop arrives short: half the crates are full of scrap.
3. A member's brother has just enlisted in the Marines.
4. Pre-2525: orders come from the URF for a bombing that will kill civilians; the cell splits.
5. A wounded fighter needs a doctor who will not report the gunshot.
6. The cell's money courier has vanished with the take.
7. ONI posters with the leader's face go up overnight; the reward is life-changing.
8. War: a UNSC officer comes under a white flag to ask the cell to fight beside the Marines.
9. A Kig-Yar trader offers plasma weapons for slipspace parts.
10. A teenage recruit wants to prove himself with a job far too big for him.
11. The cell's radio picks up a UNSC broadcast naming one of them as an informer.
12. War: the cell's homeworld is next on the glassing list, and its leader still will not run.

## The Rubble, 2528–2535 (d12)
1. A council vote by net decides whether a newcomer may stay; the count is close.
2. A docking tube between two rocks springs a slow leak; everyone near it hurries.
3. Juliana speaks over the speakers, too long and too strangely, and people go quiet.
4. A UNSC deserter is made to swallow the tracking pill and sit review.
5. In Eddie's In The Rock, a smuggler sells Covenant plasma rifles from a Kig-Yar trade.
6. Kig-Yar traders in the outer rocks want to see the cargo bays nobody shows them.
7. A Madrigal survivor recognises a rebel who left people behind in the evacuation.
8. The Rubble Defence Force drills on the mass drivers; one shot goes wide toward a rock.
9. Garden rock harvest day: fruit grown under lamps, shared out by ration card.
10. Someone has found a ship whose nav data still points to an Inner Colony.
11. A Kig-Yar is found dead in a human rock; the traders demand a life for a life.
12. 2535: Covenant warships are on the long-range scope, and the council calls an emergency vote.


===== FILE: generator/encounters-war.md =====
# Generator — encounters at the front and aboard Covenant ships
type: dossier | src: canon | last: s0000 | tags: generator, encounters, frontline, covenant-ship, war, glassing
one-line: random encounters for a human frontline and for a Covenant ship, sixteen each, 2525–2552

Roll d16 on the table for where the scene is. Results fit the war years; on a Covenant ship before 2525 they fit any year. Covenant voices and ranks: `generator/names-covenant-ranks.md`.

## Frontline, 2525–2552 (d16)
1. A Covenant dropship spirals down in flames; whatever survived it is between you and the road.
2. A squad of Grunts asleep around a methane tank, one sentry awake and frightened.
3. Jackal snipers in a bell tower; the Marines below are pinned and out of smoke.
4. A Banshee patrol crosses the valley at dawn; everyone lies flat in the mud.
5. A field hospital is moving; the corpsmen need hands to carry stretchers.
6. Civilians who refused to leave, hiding in a cellar; they will not go without their old man.
7. The sky turns violet on the horizon: the glassing has begun, thirty kilometres off.
8. A Hunter pair holds a bridge the convoy must cross.
9. A wounded Elite, alone, sword still in hand, waiting to die well.
10. Lost Marines from another unit, short on ammunition and sure the rest are dead.
11. ODSTs drop in, cocky, with orders that override everyone else's.
12. A Brute pack's camp, trophies hung on stakes; the Brutes are out hunting.
13. The radio picks up a Spartan's voice on a frequency nobody is cleared for.
14. A Covenant artifact dig under shields, guarded by Zealots in gold.
15. The last Pelican is leaving and it has room for half of you.
16. Supply drop lands in no-man's-land: ammo, rations, and a Shiva warhead with no paperwork.

## Aboard a Covenant ship (d16)
1. Unggoy in methane-misted quarters arguing about rations; a Deacon is reading the Writ at them.
2. A Sangheili Major disciplines a Jackal with the flat of his hand.
3. A Huragok floats through a wall panel fixing something nobody broke yet.
4. Shift-turn chanting fills the corridors; everyone stops to pray.
5. Jiralhanae and Sangheili meet in a corridor and neither steps aside.
6. A prisoner is marched to the shipmaster's dais for questioning.
7. Kig-Yar crew loot a captured human container, hiding the best for themselves.
8. A gravity lift malfunctions; a squad hangs in the beam, shouting.
9. A San'Shyuum Prelate's gravity throne glides past with Honour Guards; everyone kneels.
10. Yanme'e swarm over the hull mending battle damage, buzzing on every channel.
11. In the hangar, Banshees are blessed before a sortie.
12. A Silent Shadow operative appears beside an officer who did not hear him come.
13. Grunts hold a quiet funeral for a friend, against orders.
14. A relic from a human world is carried in procession to a shrine chamber.
15. Methane alarm: a tank leak and panicked Unggoy everywhere.
16. After 2552-11-3: Brutes hunt Elites through the corridors, and a Grunt must choose a side.


===== FILE: generator/insurrection-cells.md =====
# Generator — Insurrection cells
type: dossier | src: canon | last: s0000 | tags: generator, insurrection, rebels, cells, urf, aliases, outer-colonies
one-line: twenty rebel cells, canon and ready, with world, size, leader alias, method and signature, 2490–2552

How cells work, their money and arms, and the UNSC's methods against them: `factions/insurrection/structure.md`. Aliases and group-name patterns: `generator/names-human.md`. After 2525 most cells either fight the Covenant beside the UNSC, sell to the Covenant, or die with their worlds.

| d20 | cell | world | size | leader | method | signature |
|---|---|---|---|---|---|---|
| 1 | Gao Liberation Force (canon: Halopedia Insurrection) | Gao | thousands | its council | open war, then bargaining | at the Little Nelek conference, 2526 |
| 2 | Biko Independence Army (canon: Halopedia Insurrection) | Biko | hundreds | its council | militia raids | sells UNSC secrets to the Covenant, 2526 |
| 3 | Harvest for Harvesters (canon: Halopedia Insurrection) | Harvest | dozens | People's Occupation wing | tax strikes, sabotage | painted wheat sheaf |
| 4 | Sundered Legion (canon: Halopedia Insurrection) | Meridian | an army | its commanders | open war since 2495 | holds whole districts |
| 5 | Freedom and Liberation Party (canon: Halopedia Insurrection) | Outer Colonies | a political front | spokesmen | propaganda, funding | pamphlets and broadcasts |
| 6 | Freedom League (canon: Halopedia Insurrection) | Jericho VII | hundreds | Bahito Noti | hill war | holds the hills 2522–2525 |
| 7 | Galodew Emancipation (canon: Halopedia Insurrection) | Galodew | dozens | unknown to ONI | bombings | warning calls one hour before |
| 8 | Eridanus Twelve (canon: Halopedia Insurrection) | Eridanus II | twelve | Watts's lieutenants | ship theft | lifted the freighters of 2495 |
| 9 | Cell Nine | Tribute | eight | "the Teacher" | bombings of rail and depots | timers made from school clocks |
| 10 | Hammer Cell | Mamore | twenty | "Major Kestrel" | ambushes on convoys | a hammer scratched on the wreck |
| 11 | The Plowshares | Harvest-type farm worlds | thirty, scattered | "Brother Ash" | arms smuggling in grain | rifles under seed bins |
| 12 | Free Madrigal | Madrigal, then the Rubble | forty | "Comrade Juniper" | evacuation and smuggling | saved thousands in 2528 |
| 13 | Tributary | Tribute and Reach | six | "Halyard" | intelligence from inside the yards | stolen ship schedules |
| 14 | Sons of Eridanus | Eridanus sector | fifty | "Mister Gray" | revenge raids after TREBUCHET | the Eridanus star on a black flag |
| 15 | The Liberty Watch | Talitsa | a hundred | "Sparrow" | canyon raids, mine sabotage | rises 2493, 2516, 2520 |
| 16 | The Lantern Society | Inner Colony universities | a dozen students | "the Archivist" | leaks and pamphlets | ONI files posted on public boards |
| 17 | Ashfall | Fumirole | thirty | "Vesper Moll" | geothermal plant sabotage | steam cut-offs in winter |
| 18 | The Quiet Shore | Alluvion | fifteen | "Captain Tide" | boat smuggling | kelp-boat runs at night |
| 19 | Red Furrow | Andesia | two hundred | a strike council | general strikes, then rifles | rises 2523 against the corporate council |
| 20 | Last Light | any world on the glassing list, 2526–2552 | a handful | a former rebel officer | fights the Covenant alone, refuses the UNSC | leaves ships and people to evacuate first |


===== FILE: generator/jobs-and-cargo.md =====
# Generator — jobs, contracts and cargo
type: dossier | src: canon | last: s0000 | tags: generator, jobs, contracts, cargo, smuggling, freight, mercenary
one-line: sixteen jobs and contracts with pay, and sixteen cargoes with value and trouble, for freighter crews, mercenaries and soldiers

Pay and value are in credits (cR) at 2525–2552 prices; take a fifth off before 2525 (`generator.md`, `systems/money-and-prices.md`). Each job has a twist the hirer does not mention.

## Jobs and contracts (d16)
| d16 | job | who hires | pay | the twist |
|---|---|---|---|---|
| 1 | Run a cargo of grain to a besieged colony | a colonial governor | cR 40,000 | the Navy has already written the colony off |
| 2 | Escort a mining survey to an uncharted moon | a mining firm | cR 25,000 | ONI wants the moon too |
| 3 | Find a missing freighter on the Outer Colony lanes | its owner's widow | cR 15,000 | the crew sold it to rebels |
| 4 | Smuggle medicine past a UNSC quarantine | a colony doctor | cR 20,000 | the quarantine is for a real plague |
| 5 | Pre-2525: deliver a crate to a rebel cell, no questions | a fixer in a dockside bar | cR 30,000 | it is a nuclear trigger |
| 6 | War: evacuate a family from a world on the glassing list | a rich Inner Colony uncle | cR 60,000 | they will not leave their grandmother |
| 7 | Salvage a wrecked UNSC frigate's reactor | a scrap dealer | cR 35,000 | the wreck still has a live crew in cryo |
| 8 | Guard a CAA tax convoy | the CAA | cR 10,000 | the convoy is bait for a rebel ambush |
| 9 | Recover a stolen colony AI core | a corporate security chief | cR 50,000 | the AI does not want to go back |
| 10 | Track a deserter for the Military Police | a UNSC provost | cR 5,000 | the deserter saw something ONI wants buried |
| 11 | War: carry Covenant wreckage to a research station | ONI, through a front company | cR 80,000 | it is not dead |
| 12 | Train a colony militia in six weeks | a frightened council | cR 12,000 | half the recruits are rebels |
| 13 | Ferry a journalist to the front | a news service | cR 8,000 | she is a Section Two plant |
| 14 | Retrieve a body from a glassed world | a grieving officer | cR 30,000 | the glassing is still going on |
| 15 | Run slipspace drive parts to Kig-Yar traders | a Rubble councillor | cR 45,000 | the Jackals want coordinates, not parts |
| 16 | Hold a farmstead against raiders for a season | a JOTUN-farm cooperative | cR 6,000 and keep | the raiders are the farmers' own sons |

## Cargo (d16)
| d16 | cargo | value | trouble |
|---|---|---|---|
| 1 | grain and seed stock in sealed bins | cR 30,000 | weevils, or rifles under the grain |
| 2 | JOTUN harvester parts | cR 45,000 | a prototype the maker wants back |
| 3 | titanium ingots | cR 90,000 | too heavy for the drive to jump clean |
| 4 | selenium and technetium (slipspace metals) | cR 200,000 | illegal to carry to the Outer Colonies before 2525 |
| 5 | medical stores and biofoam | cR 60,000 | black-market buyers at every stop |
| 6 | colonists in cryo, 200 pods | fares cR 80,000 | three pods are failing |
| 7 | Misriah small arms, crated | cR 120,000 | the paperwork is forged |
| 8 | luxury goods: Earth whisky, real coffee, silk | cR 40,000 | the crew drinks some |
| 9 | ore samples from a survey | cR 15,000 | one sample is Forerunner metal |
| 10 | a sealed ONI container | none stated | it must never be opened |
| 11 | livestock (moa, cattle) | cR 25,000 | they need feeding and get loose |
| 12 | deuterium in pressure tanks | cR 70,000 | one tank leaks |
| 13 | refugees' belongings, one bag each | worthless, priceless | thieves aboard |
| 14 | Covenant plasma weapons, traded | cR 150,000 | they run hot and draw ONI |
| 15 | mail and data cores for a colony | cR 5,000 | one core holds rebel codes |
| 16 | a smart AI in a transit crystal | cR 300,000 | it talks to the ship's AI at night |


===== FILE: generator/names-by-region.md =====
# Generator — human names by region
type: dossier | src: canon | last: s0000 | tags: generator, naming, humans, earth, colonies, regions
one-line: ready given names and surnames for every human region from Earth to the Outer Colonies, 2490–2552

Roll d20, or pick the row for where the person grew up, then take one given name and one surname. Colony charters keep their founders' languages for centuries, but every colony mixes: one name in five comes from another row. Spartan-IIs lose their surnames at six; Spartan-IIIs are usually orphans who keep only a given name. Rules for naming patterns are in `generator/names-human.md`.

| d20 | region | given names | surnames |
|---|---|---|---|
| 1 | Earth, East Africa (Kenya, Tanzania, New Mombasa) | Kojo, Wanjiru, Baraka, Amani, Zawadi, Daniel, Nia, Juma | Agu, Endesha, Mwangi, Otieno, Kamau, Odhiambo, Njoroge, Wekesa |
| 2 | Earth, Southern Africa and Biko | Thandi, Pieter, Sipho, Anika, Johan, Lerato, Andile, Marike | Mokoena, de Klerk, Dlamini, van Wyk, Ndlovu, Botha, Khumalo, Pretorius |
| 3 | Earth, East Asia and the Pacific Rim | Jun, Mei, Hiro, Soo-ah, Kenji, Lin, Daisuke, Yuna | Tanaka, Watanabe, Chen, Park, Nakamura, Zheng, Kim, Ito |
| 4 | Earth, South Asia | Pranav, Anjali, Rohan, Kavya, Arjun, Meera, Vikram, Isha | Sabanis, Rao, Iyer, Chaudhry, Mehta, Banerjee, Singh, Pillai |
| 5 | Earth, Western Europe | Helena, Jonas, Margot, Lukas, Elodie, Henrik, Clara, Matthias | Strauss, Delacroix, Brandt, Laurent, Haas, Moreau, Keller, Vogt |
| 6 | Earth, Eastern Europe and Russia | Dmitri, Irina, Ádám, Katya, Pavel, Zsofia, Yuri, Ludmila | Petrenko, Virág, Ivanova, Kovács, Sokolov, Novak, Horváth, Volkov |
| 7 | Earth, the Americas | Avery, Miranda, Jacob, Rosa, Tyler, Gabriela, Marcus, Dolores | Johnson, Keyes, Miles, Morales, Reyes, Hayes, Garcia, Whitfield |
| 8 | Earth, the Middle East and North Africa | Jilan, Yusuf, Layla, Omar, Samira, Karim, Nadia, Tariq | al-Cygni, Haddad, Nasser, Mansour, Khalil, Saleh, Farouk, Aziz |
| 9 | Mars (Tharsis, Shoreline, Kenosha) | Preston, Ada, Corbin, Tess, Marcus, Ilse, Garrett, Vesna | Cole, Tharsis, Okonkwo, Lindgren, Varga, Steele, Moreno, Quist |
| 10 | Luna and the orbital stations | Jonathan, Sela, Marek, Inez, Bram, Talia, Orrin, Petra | Doherty, Crisium, Halloran, Navarro, Sato, Brandauer, Kell, Ruiz |
| 11 | Reach (Viery, New Alexandria, the Highlands) | Catherine, Ádám, Kat, Laszlo, Emile, Noémi, Bence, Réka | Varga, Sorvad, Farkas, Szabó, Tóth, Lukács, Nagy, Kertész |
| 12 | Reach's sister worlds: Tribute, Circumstance | Kalvin, Ilona, Rafael, Priya, Constantin, Dóra, Mattias, Yasmin | Achterberg, Hallström, Abiodun, Szűcs, Okafor-Lindqvist, Benedek, Castellanos, Weiss |
| 13 | Harvest and the Epsilon Indi farms (Scandinavian, Midwestern) | Nils, Wallace, Maddie, Rolf, Ingrid, Dell, Ruth, Bo | Thune, Jenkins, Pedersen, Haugen, Lund, Ekdahl, Pruitt, Svensson |
| 14 | Madrigal, the Rubble (Andean, Hispanic) | Diego, Maria, Ignatio, Rosa, Tomás, Lucía, Esteban, Paz | Esquival, Delgado, Bonifacio, Quispe, Huaman, Mamani, Vargas, Condori |
| 15 | Arcadia and Mediterranean-charter colonies | Gianni, Lena, Marco, Sofia, Dimitri, Elena, Paolo, Chiara | Russo, Petrakis, Ferrara, Costa, Galanis, Bianchi, Marinos, Lombardi |
| 16 | Eridanus II and the Eridanus sector (rural Anglo) | John, Sam, Kelly, Fred, Linda, Robert, Joanna, Hugh | Watts, Jiles, Carver, Bellamy, Ashdown, Pike, Merriweather, Holt |
| 17 | New Harmony, Talitsa, Sverdlovsk (Slavic charters) | Vasily, Nadia, Oleg, Mila, Bohdan, Zoya, Anton, Lada | Gorodin, Petrov, Lysenko, Kuznetsova, Bondar, Orlov, Savchenko, Zima |
| 18 | Outer Colony mining and company towns (mixed) | Jax, Mara, Cutter, Lisle, Dusty, Hana, Rook, Tamsin | Graves, Kable, Saal, Kef, Hollister, Bracken, Stroud, Mercer |
| 19 | Jericho VII, Alpha Corvi II, ocean and island colonies | Kai, Leilani, Mateo, Noa, Ari, Moana, Teo, Liana | Noti, Kahale, Akana, Salave'a, Palakiko, Tuilagi, Mahoe, Kealoha |
| 20 | Sansar, Sweorice and Nordic charters | Naomi, Erik, Sigrid, Anders, Freja, Lars, Astrid, Mikkel | Sentzke, Sandberg, Holm, Dahl, Nyström, Berg, Lindahl, Ek |

## Name habits
- Officers and spacers use surnames; Marines use call signs; colonists use given names and nicknames.
- Double-barrelled surnames mark old Inner Colony families (Okafor-Lindqvist, Strauss-Ito).
- Rebels drop surnames for an alias (`generator/names-human.md`). ONI agents use codenames in capitals (COALMINER, SURGEON).
- Colony children are often named for the founding ship or the first governor of their world.


===== FILE: generator/names-covenant-ranks.md =====
# Generator — Covenant names by species and rank
type: dossier | src: canon | last: s0000 | tags: generator, naming, covenant, ranks, sangheili, unggoy, kig-yar, jiralhanae, san'shyuum, yanmee, huragok, mgalekgolo
one-line: a rank-by-rank roll table of Covenant figures with ready names, armour colour and how they are addressed

Roll d20 for a Covenant figure, or pick by rank. Each row gives the rank, how it shows, three ready names and how others address it. Naming rules and syllable banks: `generator/names-covenant.md`. Before 2552-11 Sangheili command and Jiralhanae serve under them; after the Schism the Brutes hold the ranks marked †.

| d20 | species and rank | how it shows | ready names | addressed as |
|---|---|---|---|---|
| 1 | Unggoy Minor | orange harness, methane tank, plasma pistol | Yabip, Kwassa, Zawaz | "you," by everyone |
| 2 | Unggoy Major | red harness, a needler | Bapdib, Pumjam, Flimflim | "Major," by other Unggoy only |
| 3 | Unggoy Heavy or Ultra | black or white harness, fuel rod gun | Gudyab, Wipwip, Hubhub | by name, rarely |
| 4 | Unggoy Deacon | ceremonial robes over the tank, a Writ scroll | Dadab, Ang'napnap, Bopbap | "Deacon" |
| 5 | Kig-Yar Minor | point-defence gauntlet, plasma pistol | Zek, Krak, Jun'kal | by name or a click |
| 6 | Kig-Yar Major or sniper | orange gauntlet; beam rifle, eye lens | Reth, Tukk, Skell | "Hunter" by its crew |
| 7 | Kig-Yar Shipmistress | harness of rank, the Chur'R- prefix | Chur'R-Yar, Chur'R-Mut, Chur'R-Vesk | "Shipmistress" |
| 8 | Jiralhanae Minor | blue armour, spiker, no helmet | Facius, Orsun, Tullus | by name, with a snarl |
| 9 | Jiralhanae Major or Captain † | red or gold armour, brute shot or mauler | Licinus, Vorenus, Hammadus | "Captain" |
| 10 | Jiralhanae Chieftain † | ornate power armour, gravity hammer | Maccabeus, Parabum, Pellius | "Chieftain" |
| 11 | Sangheili Minor | blue armour, plasma rifle | Avu 'Sahamee, Tul 'Kuramee, Haso 'Nadumee | "Minor" or by name |
| 12 | Sangheili Major | red armour, plasma rifle or carbine | Vosa 'Vrenamee, Kaar 'Sinumee, Oru 'Xelumee | "Major" |
| 13 | Sangheili Ultra | white armour, sword or fuel rod | Dhro 'Hutamee, Teha 'Mortumee, Sel 'Kusovai | "Ultra" |
| 14 | Sangheili Spec Ops or Silent Shadow | black armour, active camouflage, face hidden | Jega 'Rdomnai, Tel 'Szatulai, Inslaan 'Gadogai | not at all; they speak first |
| 15 | Sangheili Zealot | gold armour, energy sword | Orsu Lar 'Ahtalee, Ardo 'Moretumee, Bako 'Ikaporamee | "Zealot," "Field Marshal" when Lar |
| 16 | Sangheili Honour Guard | ornate crimson armour, energy stave | Usze 'Taham, N'tho 'Sraom, Rhu 'Vaterai | "Honour Guard" |
| 17 | Sangheili Shipmaster | officer's harness aboard ship, no helmet | Rtas 'Vadumee, Thon 'Talamee, Kantar 'Utaralee | "Shipmaster" |
| 18 | Sangheili Fleetmaster or Supreme Commander | the Nar title; a fleet's flagship | Thel 'Vadamee, Rho 'Barutamee, Voro Nar 'Mantakree | "Supreme Commander," "Fleetmaster" |
| 19 | San'Shyuum Minister, Vice Minister or Prelate | gravity throne, robes, a guard of Lights of Sanghelios | Ord Casto, Lod Mron, Boru'a'Neem | "Minister," "Your Eminence" |
| 20 | Other castes: Yanme'e, Mgalekgolo, Huragok | swarm, bonded pair, floating Engineer | Yanme'e hive-names unspoken; Lekgolo pairs by bond; Huragok Lighter Than Some, Quick to Adjust, Ponders What Is Lost | Yanme'e by click; Hunters as "the pair"; Huragok by full name |

## How they speak of rank
- Sangheili speak of "the Ministry," "the Hierarchs" and "my blade"; the higher the rank, the shorter the order.
- Unggoy grumble, count methane and call any officer "Your Holiness" when frightened.
- Kig-Yar call humans "meat" and haggle over who gets the kill.
- Jiralhanae boast of the pack and call Sangheili "split-lips" behind their backs, and to their faces after the Schism.
- San'Shyuum never use a lesser species' name if a title will do.


===== FILE: generator/names-covenant.md =====
# Generator — Covenant names
type: dossier | src: canon | last: s0000 | tags: generator, naming, sangheili, unggoy, kig-yar, jiralhanae, san'shyuum, huragok, mgalekgolo, yanmee
one-line: full naming rules, syllable banks and ready names for every Covenant species

## Sangheili
- **Form.** A personal name of one or two syllables, then an apostrophe, then the badge (clan) name, then a suffix. *Thel 'Vadamee* breaks down as Thel + 'Vadam + -ee (canon: Halopedia Sangheili). The apostrophe is a click.
- **Suffixes.** -ee is added on entering Covenant military service. -ai marks one who has dedicated his life to the sword (*Bero 'Kusovai*). An honorary prefix, *Ika-*, marks a former aide to a Prophet (*Bako 'Ikaporamee*). A title can stand between the names: *Nar* (fleet master, as in *Voro Nar 'Mantakree*) and *Lar* (field marshal, as in *Orsu Lar 'Ahtalee*) (canon: Halopedia Sangheili).
- **Disgrace and leaving.** A Sangheili disgraced by the Hierarchs is stripped of his name and honour and branded with the Mark of Shame. Thel was stripped this way in 2552 before he became the Arbiter. Those who break with the Covenant drop the -ee, so Thel 'Vadamee became *Thel 'Vadam* and Rtas 'Vadumee became *Rtas 'Vadum* (canon: Halo 2). Rank never changes a name. The armour shows it: Minor blue, Major red, Ultra white, Zealot gold, Honour Guard ornate red.
- **Syllable bank.** Personal names: Thel, Rtas, Ripa, Zuka, Fal, Sesa, Usze, Jega, Avu, Orsu, Voro, Bako, Tul, Haso, Vosa, Kaar, Nizat, Rho, Sel, Oru, Teha, Dhro. Badge names: Vadam, Moram, Zamam, Refum, Chavam, Kvaros, Barutam, Taham, Saham, Kusov, Mortum, Kuram, Nadum, Vrenam, Sinum, Hutam, Xelum.
- **Ready names.** Canon: *Ripa 'Moramee, Zuka 'Zamamee, Fal 'Chavamee, Sesa 'Refumee, Nizat 'Kvarosee, Rho 'Barutamee, Jega 'Rdomnai* (canon: Halopedia Sangheili). Invented: *Tul 'Kuramee, Haso 'Nadumee, Vosa 'Vrenamee, Kaar 'Sinumee, Dhro 'Hutamee, Oru 'Xelumee, Teha 'Mortumee, Sel 'Kusovai, Bako Nar 'Taramee* (fleet master), *Usze 'Sahamee*.

## Unggoy
- **Form.** A doubled consonant across two syllables (*Yayap, Dadab*), a single clipped syllable (*Flim*) or a palindrome (*Zawaz*). There is no family name. An Unggoy names himself by a famous patriarch and a birthplace: "Yayap, son of Pum, of Balaho's scablands" (canon: Halopedia Unggoy). Deacons sometimes gain an epithet, as in *Ang'napnap the Enlightened* (canon: Halopedia Unggoy).
- **Bank.** Syllables: yap, dab, bip, bap, dib, zaw, pum, jam, gud, yab, kwa, sass, flim, nap, hub, wip, bop.
- **Ready names.** Canon: *Yayap, Dadab, Kwassass, Bipbap, Dibdib, Hamyap, Bibjam, Zawaz, Yabda, Flim* (canon: Halopedia Unggoy). Invented: *Pupip, Gagab, Wipwap, Nunab, Bobub, Tatap, Hubhub, Zizaz, Klup, Snerk, Jajam, Mumap*.

## Kig-Yar
- **Form.** Usually one hard syllable (*Reth, Krith, Zhar, Yeg, Jak, Bok*). Longer names are split by an apostrophe (*Cao'mar, Dahk'rah*). Under the Covenant a Kig-Yar is allowed one name only. *Chur'R-* marks a shipmistress (*Chur'R-Yar, Chur'R-Mut*) (canon: Halopedia Kig-Yar).
- **Bank.** Kri, Zha, Reth, Vek, Thak, Sil, Yar, Mut, Kesh, Ghra, Tsik, Rah, Mor, Fel, Kul.
- **Ready names.** Canon: *Reth, Krith, Zhar, Barroth, Chur'R-Yar, Chur'R-Mut* (canon: Halopedia Kig-Yar). Invented: *Vek, Thak, Tsik, Kesh, Ghra'vel, Sil'kah, Rahk, Zhek'tor, Chur'R-Kesh* (shipmistress), *Chur'R-Sil* (shipmistress), *Mott, Kril'yar*.

## Jiralhanae
- **Form.** Latin-sounding. The ending *-us* is an honorific for maturity or battle experience, and *-um* belongs to the Rh'tol skein (canon: Halopedia Jiralhanae). A young Jiralhanae goes by a bare stem (*Rukt*) and earns the *-us*. A pack is named for its chieftain or its oath. Rank shows as armour and a mane gone silver with age.
- **Bank.** Stems: Tartar, Macca, Brackt, Ceth, Pav, Parab, Mel, Dec, Lyd, Av, Vor, Gnav, Sabin, Corv, Hort, Grac, Strab.
- **Ready names.** Canon: *Tartarus, Maccabeus, Bracktanus, Cethegus, Decimus, Melchus, Lydus, Avitus, Pavium, Parabum, Rukt* (canon: Halopedia Jiralhanae). Invented: *Vorenicus, Gnavus, Sabinus, Corvanus, Hortensus, Gracchum, Strabus, Ulpianus, Tavorum, Ruktus* (Rukt once grown).

## San'Shyuum
- **Form.** A birth name and a surname, two short words (*Ord Casto, Hod Rumnt, Lod Mron, Kafo Dein, Zo Resken, Dovo Nesto*), or one word split by apostrophes (*Tem'Bhetek, Boru'a'Neem*) (canon: Halopedia San'Shyuum). Once one rises in office, the title replaces the name. Hierarchs take a virtue, as in the Prophets of *Truth, Mercy, Regret*. Ministers are "Minister of <ministry>", and lesser prophets "Prophet of <quality>" (*Prophet of Inner Conviction*, *Prophet of Clarity*) (canon: Halopedia San'Shyuum).
- **Ready titles.** *Prophet of Restraint, Prophet of Consolation, Prophet of Stillness, Vice Minister of Tranquility, Minister of Fortitude's Second Deputy, Prelate of the Eleventh Ring*. **Birth names:** *Sar Venno, Ilo Paskhet, Teo Marrund, Uvo Desk, Phel'Ondar*.

## The others
- **Huragok.** A Huragok is named for its buoyancy at birth: *Lighter Than Some, Far Too Heavy, Easy to Adjust, Drifts Randomly, Quick to Adjust, Prone to Drift, Requires Adjustment, Sometimes Sinks, Rises High* (canon: Halopedia Huragok). Invented: *Hangs Still, Never Settles, Slow to Lift, Barely Floats, Tilts Left*.
- **Mgalekgolo.** Three names: a personal name, a bond name shared with the bond brother, and a line name from the most successful ancestor. The canon pair is *Igido Nosa Hurru* and *Ogada Nosa Fasu*, bond brothers (canon: Halopedia Mgalekgolo). Invented pairs: *Ruvo Teka Malsu and Dakan Teka Ivro; Ombu Sira Pallo and Kesu Sira Gonno*. Humans call them Hunters and never learn the names.
- **Yanme'e.** A Yanme'e is almost never named. It is its hive, caste and rank: a worker or a protector, a Minor or Major, a Captain, a Hiveward, under a Queen (canon: Halopedia Yanme'e). Humans call them Drones or Buggers. When one must be named, the name is a hiss and a click: *Tek'ch* (canon: Halopedia Yanme'e), *Zzik'ta, Kesh'k, Vrr'it*.


===== FILE: generator/names-human.md =====
# Generator — human names
type: dossier | src: canon | last: s0000 | tags: generator, naming, humans, spartans, insurrection, call signs
one-line: how to name humans by world and role: colonists, insurgents, Spartans, teams, call signs

## By world and role
- **Inner Colonies (Reach, Tribute, Sigma Octanus IV, New Harmony).** Mixed Earth names, often from old Earth families and often double-barrelled. Given names are formal. *Adrian Okafor-Lindqvist, Mei-Lin Castellanos, Rafael Achterberg, Priya Hallström, Constantin Abiodun, Helena Strauss-Ito, Jonas Delacroix-Mbeki, Yusuf Taniguchi.*
- **Outer Colony farm and mining worlds.** Names reflect the colony's founding charter. Harvest is Scandinavian and Midwestern, Biko is South African, Madrigal is Andean, Arcadia is Mediterranean. People use short names and nicknames. *Nils Haugen, Sven Lund, Thandi Mokoena, Pieter de Klerk, Rosa Quispe, Tomás Huaman, Gianni Russo, Lena Petrakis, Dell Pruitt, Ruth Ekdahl, Bo Svensson, Ma Carver.*
- **Insurrectionist aliases.** A rank they gave themselves plus a single word: *Colonel Watts (canon: Halopedia Insurrection), General Garvin (canon: Halopedia Insurrection)*, and invented ones such as *Major Kestrel, the Teacher, Comrade Juniper, Brother Ash, Sparrow, Halyard, Mister Gray*. ONI invents some too: *FERO (canon: Halopedia Insurrection)*.
- **Insurgent groups.** The pattern is "<Place> Liberation/Independence <Army/Force/Front>" or a slogan. Canon groups are the *Gao Liberation Force*, *Biko Independence Army*, *Harvest for Harvesters*, *Sundered Legion*, *Freedom and Liberation Party* and *Galodew Emancipation* (canon: Halopedia Insurrection). Cells go by code words: *Cell Nine, Hammer Cell, the Plowshares, Free Madrigal, Tributary, Sons of Eridanus, the Liberty Watch*.
- **Spartan-IIs.** A plain first name, taken at age six, and a three-digit number from 001 to 150: *Kelly-087, Fred-104, Linda-058, Kurt-051, Grace-093, Isaac-039, Daisy-023, Malcolm-059, Vinh-030, Solomon-069, Adriana-111, Joshua-029, Li-008, Naomi-010, Kai-125, Cal-141* (canon: Halopedia SPARTAN-II program). An invented Spartan-II uses one of the numbers the program left unfilled.
- **Spartan-IIIs.** A first name plus the company letter (A for Alpha, B for Beta, G for Gamma) and three digits: *Carter-A259, Jun-A266, Lucy-B091, Tom-B292, Olivia-G291, Mark-G313, Ash-G099* (canon: Halopedia SPARTAN-III program). Invented: *Nadia-B114, Ravi-A208, Holt-G340, Mira-B276*.
- **Team names.** Spartan-II teams take colours: *Blue, Red, Gold, Green, Gray, Black, Silver, Yellow, Omega* (canon: Halopedia SPARTAN-II program). Spartan-III teams take a word, such as *Noble* or *Katana*. ODST squads take a NATO letter and a number, such as *Alpha-Nine*, and so do Marine sections (*Bravo-Two*). Navy aircraft take a letter and two or three digits, such as *Echo 419* and *Bravo 022* (canon: Halopedia Echo 419). Invented: *Kilo-Six, Victor 291, Sierra-Four, Team Ash, Team Lantern*.
- **Personal call signs and nicknames.** Squadmates hand these out, and they stick like a second name: *Foe Hammer, Cookie, Smokes, Hocus, Iron Fist (canon: Halopedia Call sign); Dutch, Mickey, Romeo, Rookie (canon: Halo 3: ODST)*. They come from a habit, a hometown, an accident or the opposite of the truth: *Tiny, Preacher, Doc, Sparky, Hollywood, Twitch, Grandma, Lucky, Kansas, Ghost, Bones, Slim, Tex, Padre, Hotshot*.


===== FILE: generator/news-and-rumours-2490-2524.md =====
# Generator — news and rumours, 2490–2524
type: dossier | src: canon | last: s0000 | tags: generator, rumours, news, insurrection, colonies, 2490s, 2500s, 2510s
one-line: what ordinary people hear in each stretch of the Insurrection years: the official news and the rumour beside it

Each row is what a colonist, spacer or soldier can know at the time: the news as the UEG and the colonial press give it, and the rumour as it goes round the cantinas. It never runs ahead of events. A rumour may be true, half true or false; the GM knows which from the timelines. News reaches a colony weeks after it happens (`systems/communications.md`).

| d20 | when | the news | the rumour |
|---|---|---|---|
| 1 | 2490–2491 | Human space passes eight hundred worlds; new colony charters are signed every month. | The Outer Colonies are taxed to pay for Earth's luxuries, and the CAA's audits are rigged. |
| 2 | 2492 | Far Isle's "insurrection is ended" by the CMA. | Far Isle's cities were nuked flat, colonists and all, under a code name nobody will say. |
| 3 | 2493 | Talitsa's miners rise; the new super-heavy cruiser Valiant launches from Mars. | The Valiant was built to bombard colonies, not aliens; there are no aliens. |
| 4 | 2494 | A CMA blockade at 26 Draconis ends in a hijacked corvette and a "terrorist" ambush. | Levosia was selling slipspace metals to the rebels, and a lieutenant named Cole outfoxed them. |
| 5 | 2494–2495 | Colonel Watts's Secessionist Union seizes Eridanus II. | The CMA handed Watts its own arsenal; half its officers are rebels. |
| 6 | 2496–2497 | Operation CHARLEMAGNE retakes Eridanus II; the CMA's ties to the rebels are exposed. | The UNSC has a secret unit of supersoldiers who kill rebel leaders in their beds. |
| 7 | 2499 | The UEG withdraws from Meridian for lack of funds. | Meridian's Sundered Legion now runs the moon and sells passports to anyone. |
| 8 | 2501 | Insurgents seize the frigate Bellerophon. | The rebel captain of the Bellicose is a woman the Navy's best officer knows well. |
| 9 | 2502 | Major Jerald Ander of Harvest is shot dead by an unknown sniper; the Secessionist Union collapses. | ONI killed Ander from a kilometre away and the shooter was a Marine corporal. |
| 10 | 2503–2504 | Rebel leaders keep turning up dead across the colonies. | There is a list, and someone at ONI is crossing names off it. |
| 11 | 2505 | Threshing on Sequana is destroyed in a rebel attack. | The rebels had nukes meant for Earth, and the Marines walked into a trap. |
| 12 | 2506 | Scientists clone a complete human brain; smart AI is coming. | Every new AI is a dead person's brain in a box. |
| 13 | 2509–2510 | The URF is named as the main rebel front; General Garvin deserts to it. | Garvin took a whole regiment's codes with him; the war will last a hundred years. |
| 14 | 2511 | The Haven arcology on Mamore is bombed by rebels; two million die. | The rebels never meant to kill that many, or the UNSC did it and blamed them. |
| 15 | 2513–2516 | Operation TREBUCHET clears the Eridanus lanes; the URF moves into an asteroid. | Watts lives like a king inside a hollow rock, with steak and champagne. |
| 16 | 2517 | A strange illness kills children on several colonies; officials blame a virus. | Children are being taken at night and replaced by copies that sicken and die. |
| 17 | 2520–2521 | Talitsa rises again; insurgents hack and destroy the UNSC Persephone. | The rebels have an AI of their own now, smarter than the Navy's. |
| 18 | 2522–2523 | The Freedom League takes Jericho VII's hills; Andesia rises against its corporate council. | Half the Outer Colonies will declare independence within five years. |
| 19 | 2524 | Bombings on Tribute; the National Holiday bombing is called an accident. | It was no accident, and ONI wrote the report before the dust settled. |
| 20 | 2524 | Freighters on the Harvest run go missing; pirates or rebels are blamed. | Something out past Epsilon Indi is taking ships, and it is not human. |


===== FILE: generator/news-and-rumours-2525-2552.md =====
# Generator — news and rumours, 2525–2552
type: dossier | src: canon | last: s0000 | tags: generator, rumours, news, covenant-war, colonies, glassing, spartans
one-line: what ordinary people hear in each stretch of the war: the official news and the rumour beside it

Each row is what a colonist, spacer or soldier can know at the time. ONI Section Two shapes the news: losses are smaller and victories bigger than they were, Inner Colony citizens are told the war is far away, and no Spartan is ever listed killed (Directive 930). The rumour is what people say anyway. News reaches a colony weeks after the event.

| d20 | when | the news | the rumour |
|---|---|---|---|
| 1 | 2525-2–10 | Harvest has gone silent; rebel jamming is blamed. | A ship came back from Epsilon Indi with burn marks no human weapon makes. |
| 2 | 2525-11 | The UNSC is on full alert against "a hostile alien force"; the CMA is placed under UNSC command. | The aliens spoke English before they killed the fleet. |
| 3 | 2526 | Bliss and Biko are lost; the word "glassing" enters the news. | They burn a world in an hour; the rebels are selling them our secrets. |
| 4 | 2526–2527 | Admiral Cole's battle group wins at Harvest. | He lost a third of his ships to kill one alien vessel. |
| 5 | 2528 | Madrigal is lost. | Madrigal's rebels got thousands out and hid them somewhere the Navy can't find. |
| 6 | 2530 | Eridanus II and Dwarka are glassed. | Watts's old home is gone, and the rebels are begging the UNSC for ships. |
| 7 | 2531 | Harvest is retaken; the Cole Protocol orders every ship to purge its nav data before capture. | A ship called Spirit of Fire never came home from Harvest. |
| 8 | 2532–2534 | UNSC "holding actions" on the frontier. | The aliens are worshipping something, and humans are in their way. |
| 9 | 2535 | Jericho VII is glassed. | Rebels on an asteroid city were trading with Jackals until the Jackals turned on them. |
| 10 | 2537 | A naval victory at New Harmony. | We won one battle in ten years and they still came back. |
| 11 | 2538–2540 | New Harmony falls; recruiting drives on every Inner Colony. | The UNSC is drafting teenagers on the frontier worlds. |
| 12 | 2542–2543 | Alluvion, the first Outer Colony, is lost. | Admiral Cole died taking half the alien fleet with him at Psi Serpentis. |
| 13 | 2545 | Actium's 53rd Armored makes a heroic last stand; Draco III is invaded. | The aliens hunt people on Draco III for sport. |
| 14 | 2546–2547 | The SPARTAN-II programme is announced: armoured supersoldiers who never lose. | The Spartans were children, and some of them are dead whatever ONI says. |
| 15 | 2548–2549 | Meridian is invaded; Arcadia is glassed. | There are more Spartans, younger ones, who never come back. |
| 16 | 2550–2551 | Concord holds; the front is "stable." | The Covenant are digging on Reach-side worlds for something old. |
| 17 | 2551-12 | Meridian is glassed. | The aliens found something on Meridian that points somewhere they want badly. |
| 18 | 2552-1–6 | Fumirole lost; Earth's defences to full readiness in May. | Fleet officers say the next target is an Inner Colony. |
| 19 | 2552-7–8 | A great victory at Sigma Octanus IV; then silence from Reach. | Reach is burning, and Tribute is cut off. |
| 20 | 2552-9–10 | The Home Fleet gathers; the Colonial Cross is awarded at Cairo Station. | Reach is gone, the Master Chief is alive, and the aliens know where Earth is. |


===== FILE: generator/npcs-more.md =====
# Generator — more stock NPCs, by period and side
type: dossier | src: canon | last: s0000 | tags: generator, npcs, cma, caa, oni, rebels, refugees, covenant, civilians
one-line: twenty more stock characters with look, voice and want, filling the gaps in npcs.md: the CMA years, civilians, rebels, ONI and the Covenant

Same form as `generator/npcs.md`: look, then voice and habit, then want. A line marked with years fits only then. Names: `generator/names-by-region.md`, `generator/names-covenant-ranks.md`.

| d20 | type | look | voice and habit | wants |
|---|---|---|---|---|
| 1 | CMA patrol officer, 2490–2525 | faded blue colonial uniform, old sidearm, a ship's cap | weary, by-the-book, apologises while searching your hold | to finish his tour without shooting anyone |
| 2 | CAA colonial administrator | good suit gone shiny, data pad, a Marine bodyguard | soft, bureaucratic, quotes regulation numbers | the tax figures to balance and the governor's chair |
| 3 | Colonial governor | sash of office, tired eyes, farmer's hands | plain-spoken, calls people by first names, hates Earth's forms | a ship's worth of evacuation berths |
| 4 | Freighter captain | patched flight jacket, three-day beard, a dumb AI on a wrist pad | drawling, haggles over everything, swears by the drive | one clean run and the loan paid off |
| 5 | Dockside fixer | rings on every finger, a coat with too many pockets | quick, friendly, never says the cargo's name | a cut of everything that moves through the port |
| 6 | Rebel cell leader, pre-2525 | work clothes, a scar from a CMA baton, a hunting rifle | quiet, idealistic, quotes Ander or Sabinus | his world free in his lifetime |
| 7 | Rebel quartermaster | grease-stained overalls, a tally book | suspicious, counts every round out loud | more guns than promises |
| 8 | Teenage recruit, either side | boots too big, cropped hair, a borrowed rifle | eager, loud, laughs at the wrong moment | to matter |
| 9 | ONI field agent | plain civilian clothes, perfect posture, no tan | polite, exact, answers questions with questions | what you know, and for you to forget it |
| 10 | ONI scientist | lab coat over Navy blues, a stylus behind one ear | brilliant, absent, talks about subjects not people | one more sample |
| 11 | Navy chaplain | dress greys with a cross or crescent, a worn book | gentle, steady, knows every sailor's family | for no one to die alone |
| 12 | Army trooper on Reach | grey-green armour, a Reach Highland accent | dry, unhurried, proud of the Army's ground | to hold the line until the Navy comes |
| 13 | Refugee mother | dust-coated coat, one suitcase, two children | flat voice, asks only practical questions | a berth on the next ship |
| 14 | Colony doctor | rolled sleeves, blood under the nails, a cigarette | brusque, gallows humour, never sits down | supplies, sleep, and the truth about the plague |
| 15 | War correspondent | camera rig, press armband, borrowed helmet | curious, pushy, writes everything down | the story Section Two won't let her file |
| 16 | Spartan, seen by others | two metres of armour, gold visor, no face | says almost nothing; "Affirmative," a nod, gone | the mission done |
| 17 | Unggoy deacon | ceremonial robes over a methane rig | squeaky, pious, quotes the Writ when frightened | to be noticed by the Prophets |
| 18 | Kig-Yar trader | crest flared, bead-hung harness, gauntlet | clicking, wheedling, insults you while smiling | the better side of every bargain |
| 19 | Sangheili shipmaster | officer's harness, a scar across the mandibles | deep, measured, never repeats an order | to win with honour and lose no warriors to fools |
| 20 | Jiralhanae pack captain | mane braided with trophies, spiker at the hip | loud, boastful, laughs at Sangheili caution | glory, meat, and a chieftain's hammer |


===== FILE: generator/npcs.md =====
# Generator — stock NPCs
type: dossier | src: canon | last: s0000 | tags: generator, npcs, marines, navy, oni, colonists, insurgents, covenant
one-line: twenty one-line stock characters by side, each with a look, a tic and a want

Each line gives the look, then a tic, then what the person wants. Where rank matters, write it as `systems/unsc-ranks-and-structure.md` gives it. Marines and soldiers wear it as a chevron patch on the chest and the collar. Navy crew wear collar insignia and nametapes. Covenant rank shows as armour colour.
1. **Marine private, rifleman.** Twenty, helmet scrawled with slogans, chewing gum. Calls everything "a cakewalk" until it isn't. Wants to get home with a story.
2. **Marine corporal, fireteam leader.** Sleeves rolled, cigar unlit. Counts his people off before he answers you. Wants all four of them back.
3. **Gunnery sergeant.** Grey stubble and a voice like gravel, and he says "Marines" as a full sentence. Wants the officer to stay out of his way.
4. **Corpsman.** Biofoam canisters on a bandolier and a red cross scuffed to pink. Asks "where does it hurt" while already cutting cloth. Wants one shift where nobody dies.
5. **ODST.** Black armour, mirrored visor, a skull painted on the shell. Calls Spartans "freaks" and drop pods "coffins". Wants a fight that counts.
6. **Pelican pilot.** Flight suit, coffee in a squeeze bulb. Gives her call sign instead of a name and swears at the weather. Wants to bring the bird back.
7. **Navy bridge officer, lieutenant.** Pressed dress greys and a data pad held like a shield. Calls everyone "sir" and talks in bearings. Wants a command of his own.
8. **Ship's chief petty officer.** Coveralls smeared with grease, and knows every frame number. Answers "Aye" and does it her own way. Wants the reactor kept out of the brass's hands.
9. **ONI officer.** Plain black uniform with no unit patch. Answers a question with a question. Wants what you know and wants you to forget it.
10. **Colonial administrator, CAA.** Rumpled suit, three comms going at once. Quotes the charter by section. Wants the census filed and his transfer to an Inner Colony.
11. **Militia captain.** A farmer in a mismatched flak vest with an old rifle. Calls the UNSC "the Navy boys" with a sniff. Wants to defend his own county his own way.
12. **Outer Colony farmer.** Sunburnt neck, a JOTUN cap. Talks yields and weather and distrusts Earth. Wants the next harvest in and his kids kept off the recruiting list.
13. **Smuggler captain.** Leather jacket over a ship suit, and a dumb AI with a pet name. Haggles in round numbers. Wants cash, fuel, and nobody looking at the cargo.
14. **Insurgent cell leader.** Looks like the schoolteacher or mechanic he is. Asks what ship you came on. Wants Earth out, and before 2525 he will kill to get it.
15. **Spartan.** Seven feet of green-grey armour that does not take its helmet off. Short answers, and stillness. Wants the mission done.
16. **Sangheili Zealot.** Gold armour and an energy sword at the hip. Speaks of the Great Journey and of the "demons". Wants a worthy death or a relic.
17. **Sangheili Minor.** Blue armour, nervous mandibles. Brags of his clan's keep. Wants to earn the Major's red.
18. **Unggoy Deacon.** A robe over the methane pack, a reedy chanting voice. Recites the Writ in a sing-song. Wants his flock to stop running, and a nap.
19. **Kig-Yar shipmistress.** Quill crest dyed bright, rings on her talons. Clicks when she sees a bargain. Wants relics, salvage and payment in advance.
20. **Jiralhanae pack chieftain.** Silver-grey mane, a gravity hammer, armour plates riveted on. Laughs before he strikes. Wants the Sangheili humbled and his pack fed.


===== FILE: generator/ships-by-period.md =====
# Generator — ships by navy and period
type: dossier | src: canon | last: s0000 | tags: generator, ships, unsc, cma, covenant, insurrection, freighters, periods
one-line: what ships each navy flies in each period, 2490–2552, with canon and ready names, so a fleet can be rolled to fit its year

Roll d20, or pick the row for the navy and year. Class sizes and guns are in `systems/unsc-ships.md` and `systems/covenant-ships.md`; name patterns and quick-builds in `generator/ships.md`. A ship from an older row can turn up later, worn and refitted; a ship from a later row never turns up earlier. Every name in the canon column is a ship of the games and novels (canon: Halopedia List of UNSC ships; List of Covenant ships).

| d20 | navy and period | classes in service | what they do | canon names | ready names |
|---|---|---|---|---|---|
| 1 | CMA Navy, 2490–2525 | corvettes, light destroyers, scouts | colonial patrol, customs, convoy guard | Heracles, Arabia, Vostok, Argo (canon: The Fall of Reach ch. 11) | Tarragon, Bristol Bay, Ostrava, Pelion |
| 2 | UNSC Navy, Insurrection, 2490–2524 | corvettes, light destroyers, Halcyon cruisers, Epoch carriers | blockades, searches, anti-rebel raids | Callisto, Las Vegas, Buenos Aires, Jericho (canon: Halopedia Callisto Incident) | Valparaíso, Kandahar, Silver Spring, Ardennes |
| 3 | UNSC Navy, 2510s builds | Halcyon light cruisers (from 2510), destroyers | line and escort | Pillar of Autumn | Halcyon Days, Cape Horn, Bellerophon |
| 4 | ONI prowlers, all periods | Razor, Point Blank, Sahara | insertion, scouting, black operations | Vanishing Point, Starry Night, Night Watch, Athens, Dusk, Circumference | Quiet Hour, Ash Lily, Small Talk, Glass Owl |
| 5 | UNSC, early war, 2525–2531 | old destroyers, frigates, Marathon and Halcyon cruisers, Valiant super-heavy cruiser | Cole's battle groups, Harvest campaign | Everest, Commonwealth, Pioneer, Atlas, Prophecy, Austerlitz, Gorgon | Montevideo, Tharsis Rise, Corunna, Spindrift |
| 6 | UNSC Phoenix colony ships refitted, 2525–2531 | Phoenix-class support vessels | troop and armour carriers, mobile bases | Spirit of Fire | Long Way Home, Second Eden, Hope of Callisto |
| 7 | UNSC, middle war, 2532–2545 | Paris heavy frigates, Halberd destroyers, Marathon cruisers | border fleets, colony defence, evacuations | Iroquois, Midsummer Night, Kayenta, Chaco, Cibola | Wichita Falls, Navajo Song, Brandywine, Agincourt Rise |
| 8 | UNSC, late war, 2546–2552 | Paris and Charon frigates, Stalwarts, Autumn cruisers, Epoch carriers | last-ditch defence of the Inner Colonies and Earth | Grafton, Savannah, Gettysburg, Forward Unto Dawn, In Amber Clad, Say My Name, Canberra, Stalingrad | Lundy's Lane, Sparrowhawk, Brave Return, Kestrel Wing |
| 9 | UNSC fighters and dropships, all war | Longsword, Sabre (Reach), Pelican, Falcon | strike, escort, ship-to-surface | Echo 419, Bravo 022, Echo 216 | Victor 291, Sierra 117, Foxtrot 440 |
| 10 | Civilian freighters, 2490–2552 | bulk haulers, container ships, tankers | trade, colony supply, evacuation | Bulk Discount, This End Up, Two for Flinching, Floral Express, Horn of Plenty | Net Thirty Days, Cash On Delivery, Mother's Patience |
| 11 | Civilian liners and colony transports | passenger liners, cryo-transports | migration, evacuation convoys | Mona Lisa (later a prison ship) | Southern Cross, Golden Hind, Coral Queen |
| 12 | Insurrection ships, 2494–2552 | stolen frigates, armed freighters, Chiroptera-class stealth ships | raids, smuggling, blockade-running | Bellicose, Beatrice, Emmeline, Laden | Free Lantern, Juniper's Debt, Ashfall |
| 13 | Covenant, early war, 2525–2531 | CCS battlecruisers, CPV destroyers, SDV corvettes, frigates, bladder ships | scouting, colony glassing, relic hunting | Rapid Conversion, Unrelenting, Radiant Arrow, Pious Rampage, Sacred Whisper | Steadfast Contrition, Lantern of the Journey |
| 14 | Covenant Kig-Yar privateers, all war | 400–700 m raiders | missionary scouting, looting, trade | Minor Transgression, Infinite Spoils, A Psalm Every Day | Small Avarice, Pardonable Theft, Venial Hunger |
| 15 | Covenant, middle war, 2532–2545 | CCS, CPV, CAS assault carriers | fleet actions, mass glassing | Seeker of Truth, Truth and Reconciliation, Retribution's Thunder | Song of Penance, Radiant Vigil |
| 16 | Covenant, late war, 2546–2552 | CAS, CCS, supercarriers, Kewu supercruiser | Reach, Earth, the Halo rings | Long Night of Solace, Ardent Prayer, Ascendant Justice, Solemn Penance, Day of Jubilation | Sublime Reverence, Promised Splendor |
| 17 | Jiralhanae-crewed, 2549–2552 | CCS, CAS taken over from Sangheili | the Schism's loyalist fleets | Valorous Salvation, Triumphant Declaration, Harbinger of Piety | Hammer of Ascension, Wrath of the Pack |
| 18 | Sangheili separatist, 2552-11–12 | CAS, CCS | the Schism, Earth, the Ark | Shadow of Intent, Eternal Reward, Pious Inquisitor | Unbroken Oath, Keep's Return |
| 19 | Rubble craft, 2528–2535 | patched freighters, fighters, propelled rocks | defence, trade with the Kig-Yar | Distancia, Kestrel | Paloma, La Esperanza, Old Bolivar |
| 20 | Forerunner and wrecks, any year | derelicts, keyships, ancient hulks | salvage, mystery, ONI interest | the Dreadnought | a nameless hulk in a gas giant's rings |

## Quick fleet by year
- **2490–2524.** A UNSC blockade: one Halcyon cruiser, two destroyers, three corvettes; a CMA patrol is two corvettes and a scout.
- **2525–2531.** A UNSC battle group: 15–40 ships, a Marathon or Everest flagship, frigates and old destroyers. A Covenant fleet: 1–3 battlecruisers wipe it out.
- **2532–2545.** A UNSC border group: a carrier, two cruisers, eight frigates. A Covenant glassing fleet: 10–30 ships with a CAS.
- **2546–2552.** UNSC defence fleets of 50–150 ships hold the Inner Colonies; Covenant fleets of 300 end them.


===== FILE: generator/ships.md =====
# Generator — ships
type: dossier | src: canon | last: s0000 | tags: generator, ships, unsc, covenant, freighters, naming
one-line: naming UNSC, Covenant and civilian ships, quick-builds for six common ship types, and a quirk table

Classes, sizes and weapons are in `systems/unsc-ships.md` and `systems/covenant-ships.md`. This file covers what each ship is called and what it is like on board.

## UNSC names by class
| class | theme | canon names | invented |
|---|---|---|---|
| *Paris* heavy frigate | cities, battles, rivers; or crew slang | *Paris, Gettysburg, Saratoga, Savannah, Commonwealth, Cascadia, Grafton, Andraste; Blank Check, Hazard Pay, Easy Does It, Get My Drift* (canon: Halopedia Paris-class) | *Antietam, Valparaíso, Columbia, Rainy Day, Overtime* |
| *Stalwart* / *Charon* frigate | poetic phrases, explorers | *In Amber Clad, Midsummer Night, Stalwart Dawn, Meriwether Lewis* (canon: Halopedia Stalwart-class); *Forward Unto Dawn* | *Evening Tide, Shackleton, Second Spring, Ever Onward* |
| *Halberd* destroyer | American Southwest, native peoples, histories | *Iroquois, Chaco, Cibola, Kayenta, Mesa Verde, Rio Grande, Herodotus, Pioneer, Burden of Proof* (canon: Halopedia Halberd-class) | *Shiprock, Navajo Dawn, Tularosa, Canyon de Chelly, Thucydides* |
| *Halcyon* / *Marathon* / *Autumn* cruiser | great cities, generals, legends | *Pillar of Autumn; Marathon, Canberra, Dresden, Hannibal, Leviathan, Prophecy; Feeling Lucky, Say My Name* (canon: Halopedia Marathon-class) | *Carthage, Scipio, Behemoth, Lucky Strike* |
| *Epoch* carrier | titans, myth, lost lands | *Atlas, Epoch, Lyonesse, Ozymandias* (canon: Halopedia Epoch-class) | *Hyperion, Avalon, Prometheus* |
| prowler | dull names, yacht names | *Lark, Applebee, Circumference, Wink of an Eye, Port Stanley, Red Horse* (canon: Halopedia Prowler) | *Tuesday, Pocket Change, Wren, Quiet Hours* |
| colony ship (*Phoenix*) | hope, journeys | *Spirit of Fire* | *Long Way Home, New Covenant of Ohio, Second Eden* |

## Civilian names
Freighters carry trade puns and owners' whims: *Bulk Discount, Contents Under Pressure, This End Up, Wholesale Price, Horn of Plenty, Finnegan's Wake, Mighty Sparrow, Mona Lisa, Pilgrims' Pride, Floral Express* (canon: Halopedia Freighter). Invented: *Net Thirty Days, Fragile Handle With Care, Late Again, Second Mortgage, Kristina Marie, Old Faithful, Dutch Courage*. Colony ships carry their founders' dream, as *Skidbladnir* did for Harvest. Rebel ships take defiant names, as with the *Bellicose*, once the *Bellerophon* (canon: Halopedia Insurrection).

## Covenant names
Every Covenant ship name is a devotional phrase. Build one from a pattern and the banks.
- **Patterns.** *X and Y* (*Truth and Reconciliation*). *X of Y* (*Long Night of Solace, Harbinger of Piety, Sword of Harmony, Dagger of Mercy*). *Adjective Noun* (*Ascendant Justice, Rapid Conversion, Blameless Conceit, Infinite Succor, Upright Chalice, Glorious Advance, Brilliant Gift*). A single virtue (*Penance, Esteem, Reverence, Contrition*) (canon: Halopedia Fleet of Particular Justice; Covenant frigate; Ket-pattern battlecruiser).
- **Adjectives.** Ascendant, Blameless, Brilliant, Certain, Glorious, Infinite, Long, Pious, Promised, Pure, Radiant, Rapid, Sacred, Steadfast, Sublime, Triumphant, Undiminished, Unflinching, Upright, Vengeful, Bloodied, Twilight.
- **Nouns.** Truth, Reconciliation, Solace, Justice, Conviction, Piety, Penance, Contrition, Reverence, Succor, Chalice, Revelation, Redemption, Resolve, Prophecy, Splendor, Light, Declaration, Inquisitor, Transcendence, Harmony, Mercy, Advance, Gift, Strike, Deed.
- **Heads for X of Y.** Harbinger, Sword, Dagger, Hammer, Night, Indulgence, Sanctity, Purveyor, Seeker, Song, Vigil, Lantern.
- **Kig-Yar ships** take names that admit a sin: *Minor Transgression, Rampant Perdition* (canon: Halopedia Kig-Yar). Invented: *Small Avarice, Pardonable Theft, Venial Hunger*.
- **Jiralhanae ships** late in the war take blunt names: *Hammer of Ascension, Bloodied Oath, Wrath of the Pack*.
- **Invented, ready to use:** *Radiant Vigil, Song of Penance, Sanctity of the Path, Steadfast Contrition, Lantern of the Journey, Sublime Reverence, Promised Splendor, Unflinching Mercy*.

## Quick-builds
- **UNSC frigate.** About 600 crew and a Marine platoon or company. She carries Pelicans, a few Warthogs, cryo bays and a ship's AI. The decks are grey, the bulkheads are stencilled, the corridors are narrow, the hatches have high sills, and the lighting is red at battle stations. She smells of recycled air, hydraulic fluid and burnt coffee. The reactor hums everywhere, the lights dim when the MAC fires, and the hull pings as it cools.
- **UNSC destroyer.** About 300 crew. Leaner and more cramped, with bunks three-high and a mess that doubles as a briefing room. One MAC, Archer pods, a single Pelican. The crew are young and the captain knows every name.
- **Civilian freighter.** A crew of 4–20, with a dumb AI flying most of it. Mostly cargo bay: containers chained in rows and a rusty gantry crane. Thin plating, no guns, one cramped galley. She smells of machine oil, old sweat and whatever the cargo is. The cryo pods are second-hand and one is always broken.
- **ONI prowler.** 20–60 crew, almost no weapons, black stealth coating. Lights are kept low, everyone talks quietly, and an operation gets no names in the log. A spook in the passenger berth and sealed cargo nobody may ask about. She smells of ozone and new electronics.
- **Covenant corvette (SDV).** About 40 Sangheili crew, 200 Unggoy and Kig-Yar, Huragok for repairs, two Spirits and a few Banshees. Its curved purple corridors have no corners, and the light comes out of the walls. Methane-misted Unggoy quarters are kept apart from the rest. It smells of ozone, alien spice and Unggoy musk, and the drive is felt more than heard. Gravity lifts serve instead of ladders.
- **Covenant cruiser or carrier.** A CCS carries thousands of warriors (`covenant-ships.md`). A cathedral of a hangar, prayer chambers, Jiralhanae and Sangheili barracks kept apart, Grunt pens and a shipmaster's dais. Chanting comes at the shift-turn. A carrier is a moving city with shrines on its decks.

## Quirk table (d12)
1. One deck section always smells of burning, and nobody can find the cause.
2. The ship's AI tells bad jokes, or a Covenant ship's Huragok rebuilds a corridor nightly.
3. A cryo pod or methane line leaks, and everyone avoids that bay.
4. The captain is new and the crew still salute the old one's portrait.
5. A still runs somewhere in engineering; the chief knows.
6. The gravity plating flutters near frame 40.
7. The hull carries the scars of a past battle, and old hands point at them.
8. The crew keep a mascot: a cat, a stolen Grunt mask, a painted Elite helmet.
9. The MAC or the energy projector is temperamental and fires late.
10. The mess sergeant or Unggoy cook is the ship's real power broker.
11. Half the crew are from one colony, which was glassed last year.
12. The ship carries something ONI or the Ministry has sealed, and the crew are uneasy about it.


===== FILE: generator/weather-and-terrain.md =====
# Generator — weather and terrain by world type
type: dossier | src: canon | last: s0000 | tags: generator, weather, terrain, worlds, climate, glassing, hazards
one-line: terrain, weather and hazards for each kind of world humans and Covenant fight on, and a day's weather roll

Pick the world's type, then roll the day. Canon world types come from the places of the war: Harvest's plains, Reach's highlands, Arcadia's jungle, Fumirole's steam fields, Etalan's ash, Netherop's heat.

## World types (d16)
| d16 | type | terrain | usual weather | hazards | canon examples |
|---|---|---|---|---|---|
| 1 | temperate farm world | flat plains, shelterbelts, irrigation canals | short hot summers, long autumns, early frost | dust storms at harvest | Harvest, Eridanus II |
| 2 | highland military world | pine forest, cliffs, glacial lakes | cold, wet, fog in the valleys | avalanches, sudden storms | Reach's Highlands |
| 3 | tropical jungle world | canopy, rivers, ruins under vines | daily downpours, steam | flash floods, disease | Arcadia, Actium, Sigma Octanus IV |
| 4 | ocean and archipelago | reefs, stilt towns, kelp beds | warm, then hurricanes | tidal surges, storms | Alluvion, Jericho VII, Alpha Corvi II |
| 5 | arid canyon world | mesas, slot canyons, salt pans | blazing days, freezing nights | heatstroke, rockfall | Talitsa |
| 6 | geothermal world | basalt plateaus, fumarole fields, hot lakes | steam fogs, acid drizzle | scalding vents, toxic gas | Fumirole |
| 7 | volcanic ash world | cinder plains, a shield volcano | ash fall, red sunsets | ash choking engines and lungs | Etalan |
| 8 | cold mining world | tundra, open pits, company towns | wind, snow, white-outs | frostbite, mine collapse | Concord |
| 9 | industrial world | sprawl, foundries, freight yards | smog, acid rain | chemical spills | Tribute |
| 10 | forest river world | old forest, river valleys, logging roads | rain, mist | swollen rivers, mud | Circinius IV |
| 11 | jungle moon | dense canopy under a gas giant in the sky | humid, long dusks | predators, parasites | Meridian |
| 12 | dead hot world | cloud-shrouded rock | furnace heat, crushing air | death without a suit | Netherop |
| 13 | asteroid habitat | hollow rock, docking tubes | none; recycled air | leaks, spin failure | the Rubble, Eridanus Secundus |
| 14 | airless moon | regolith, craters, domes | none; hard light and black shadow | vacuum, micrometeors | Luna, Pegasi Delta |
| 15 | half-terraformed world | patchwork forest and bare rock | wild, unstable seasons | thin air on the heights | Dwarka |
| 16 | glassed world | black glass plains, melted cities | ash-dark sky, superheated winds, then cold | radiation, glass dust, collapse | any world after its fall |

## Today's weather (d12)
1. Clear and still: sound carries far; snipers love it.
2. Overcast, low cloud: no air cover, Banshees come out of the murk.
3. Steady rain: mud, slow vehicles, wet rifles.
4. Thunderstorm: lightning masks plasma flashes; comms crackle.
5. Fog at dawn: visibility fifty metres until mid-morning.
6. High wind: no Pelican lifts; grit in every joint.
7. Heat wave: water rationing, armour cooking its wearer.
8. Snow or ash fall: tracks show; engines choke.
9. Dust storm: navigation by instrument only.
10. Night, two moons up: bright enough to fight without lamps.
11. Night, no moon: thermal sights or nothing.
12. Violet glow on the horizon: a glassing under way somewhere; the air smells of burnt stone.


===== FILE: generator/worlds.md =====
# Generator — worlds and colonies
type: dossier | src: canon | last: s0000 | tags: generator, colonies, worlds, star systems, settlements, inner-colonies, outer-colonies, naming
one-line: how stars and colony worlds are named, roll tables for an Inner and an Outer Colony, and a stock colonial settlement

Who governs a colony, and the split between Inner and Outer Colonies, are in `systems/colonial-government.md`. Transit times are in `systems/travel.md`. A new colony is placed relative to a world on that table: "two weeks past Madrigal".

## Naming stars and worlds
- **The star** keeps its Earth catalogue name. That can be a Bayer letter plus a constellation (*Epsilon Indi, Epsilon Eridani, Lambda Serpentis, Psi Serpentis, Zeta Doradus, Alpha Aurigae, Sigma Octanus*), a Flamsteed number (*23 Librae, 18 Scorpii*) or a survey catalogue (*Groombridge-1830, XI Boötis A*). Invented: *Kappa Fornacis, 61 Ursae, Theta Pictoris, Gliese-412, 47 Leonis, Delta Caeli*.
- **The planet** is the star or constellation name plus a Roman numeral for its orbit (*Sigma Octanus IV, Jericho VII, Charybdis IX, Paris IV, Gamma Pavonis VII, Kroedis II*), until the colonists give it a name of its own. Official files keep the number and the people use the name: Harvest is Epsilon Indi IV.
- **Colony names** come from four sources (canon: Halopedia Human-Covenant War):
  - Earth places, often with "New": *New Harmony, New Constantinople, New Jerusalem, New Llanelli, Paris IV, Skopje, Hat Yai, Victoria, Troy, Ruthersburg*.
  - Myth and legend: *Arcadia, Draco III, Atlas Moons, Eirene, Titus*.
  - A virtue or hope: *Bliss, Concord, Promise, Bounty, Harvest, Meridian, Criterion*.
  - The land itself, plainly: *Estuary, Verge, Ballast, Sargasso, Mesa*.
  - Invented: *New Tallinn, Kessler's Rest, Plenty, Gideon, Avalon IV, Constancy, Hollow, Lindisfarne, Nova Lagos, Temperance*.
- **Towns and features** follow the founders' culture, as with Harvest's Norse *Utgard*, *Gladsheim* and *Bifrost*. A world named for a virtue gets plain frontier town names such as *Landing*, *First Ridge* and *Kellerton*.

## Outer Colony world (roll d6 on each line)
| roll | economy | population | climate | capital | garrison | insurgent temperature (pre-2525) |
|---|---|---|---|---|---|---|
| 1 | grain belt, JOTUN-farmed | 50,000 | temperate plains, fast seasons | prefab town around the scrapped colony ship | none; volunteer militia | quiet, but they hate the tax |
| 2 | livestock and orchards | 300,000 | cold, long winters | spaceport town | militia and a CMA Marine post | protests and one jailed organiser |
| 3 | mining (titanium, deuterium) | 800,000 | dusty, thin air | company town around the refinery | colonial police only | an active cell, with sabotage at the mine |
| 4 | fishing and kelp | 1.2 million | warm water world, storms | stilt-city on a reef | militia and one corvette in orbit | URF arms come in through the docks |
| 5 | timber and resins | 2 million | wet jungle | river port | UNSC Army company | open rebellion in the hills |
| 6 | resort or trade hub | 4 million | mild, seaside | glass-towered city with a space elevator | UNSC battalion and a frigate on call | car bombs in the capital, and ONI informers everywhere |

After 2525, replace the insurgent column with a glassing clock (d6): **1–2** the Covenant is already in the system; **3–4** a neighbouring world fell this year; **5** refugees are arriving; **6** quiet, and the UNSC is drafting the militia.

## Inner Colony world (roll d6)
| roll | economy | population | climate | capital | garrison | temperature |
|---|---|---|---|---|---|---|
| 1 | shipyards and orbital docks | 50 million | engineered, temperate | arcology city | fleet base, orbital MAC | loyal, proud |
| 2 | heavy industry, foundries | 200 million | polluted, ochre skies | sprawl of mag-lev districts | Army corps | strikes, no rebellion |
| 3 | finance and administration | 400 million | mild, ordered | spired capital and parliament | ONI regional office | loyal, rich, nervous |
| 4 | research and universities | 90 million | cool, forested | campus city | Navy research station | loyal, with ONI watching the labs |
| 5 | agriculture for the core | 30 million | broad river valleys | rail hub | militia, plus Marines | quiet |
| 6 | military training world | 120 million | rugged highlands | fortress city | division-strength garrison | loyal; recruiting posters on every wall |

## Hooks (d10)
1. A JOTUN machine has been disabled on purpose, and the AI blames a person.
2. A freighter is three weeks overdue.
3. The governor has quietly sent his family off-world.
4. An ONI team has quarantined a dig site.
5. A militia armoury was emptied overnight.
6. A Kig-Yar ship trades in secret at a farmstead.
7. A Spartan was seen at the spaceport, and nobody admits it.
8. A census clerk was found dead with a forged list.
9. Strange lights over the hills; the old-timers call them Forerunner.
10. The last evacuation ship has room for only half.

## Stock colony town
- **Spaceport.** A polycrete pad field and a control tower. A customs shed where the CAA clerk checks IDs. A freighter depot with gantry cranes. A spaceport bar (`the Hangar`, `the Pad`, `Gravity's`). Fuel tanks behind a chain-link fence.
- **Colonial Administration office.** A low prefab with the UEG flag. Inside: the census office, land registry, permit desk and the governor's or administrator's suite. There is always a queue, and the air conditioning is broken.
- **Militia armoury.** A converted grain store or a hardened shed: old MA5s and rifles in racks, a few civilian Warthogs, a radio mast. The key is held by the militia captain, and the sergeant has a copy.
- **Constabulary.** Three cells, a dispatcher, two patrol trucks and a CMA or UNSC liaison desk.
- **JOTUN depot.** Repair shops for agricultural machines, a dumb-AI dispatch office, parts warehouses and the town's best mechanics. The machines park in rows like sleeping cattle.
- **Main street.** A general store (`Mercantile`), a diner, a chapel or two (any Earth faith), a school, a clinic with one doctor, a grain or ore co-op, and the water tower.
- **Bar.** Local beer and imported Earth bottles behind the counter, a news screen running weeks-old reports, militia on one side and spacers on the other.
- **Outskirts.** Farmsteads or mine heads, a maglev or highway to the capital, a comm relay hill, and a landing strip for crop-dusters or smugglers.
- **After 2525.** Sandbags at the CAA office, a UNSC recruitment booth, evacuation notices on the boards, and a bunker under the school.

