# star-trek library — core
Part of this universe's library for chat play. Each original file begins with a `===== FILE: <path> =====` line; paths match the folder version (`universes/star-trek/<path>`).


===== FILE: universe.md =====
# Star Trek
type: universe | src: canon | last: s0000 | tags: science-fiction, space-opera, television, film

## Identity
The Prime timeline of Star Trek, from First Contact (2063) to 2414, and the 32nd century from the Burn (3069) to 3196. Screen canon covers 2063–2401 and 3188–3196: *Enterprise* (ENT), *Discovery* (DSC), *Strange New Worlds* (SNW), the original series (TOS, TAS) and its films, *The Next Generation* (TNG), *Deep Space Nine* (DS9), *Voyager* (VOY), the TNG films, *Lower Decks* (LD), *Prodigy* (PRO), *Picard* (PIC) seasons 1–3 and *Starfleet Academy* (SFA) (canon: Memory Alpha Portal:Main). *Star Trek Online* (STO) is canon from 2402 to 2414; where screen canon and STO both speak, screen canon wins. Novels and games fill the gaps; the Kelvin timeline is excluded. Every era is told phase by phase in its period timeline (`timeline.md` lists them). This file's rendering, calendar and peoples are the 24th century's; `systems/earlier-centuries.md` overrides them for 2063–2363 and `systems/32nd-century.md` for the 32nd century.

## Sources
1. https://memory-alpha.fandom.com/wiki/<Page> — screen-canon wiki, episode summaries and stardates.
2. https://memory-beta.fandom.com/wiki/<Page> — licensed novels and games, for gaps.
3. https://en.wikipedia.org/wiki/List_of_Star_Trek:_Deep_Space_Nine_episodes (and the Voyager and TNG lists) — air order.
4. https://www.ex-astris-scientia.org — ship classes and registries, and its stardate tables for dating episodes.
5. https://memory-alpha.fandom.com/api.php?action=parse&page=<Page>&prop=wikitext&format=json and https://memory-beta.fandom.com/api.php?action=parse&page=<Page>&prop=wikitext&format=json — the same wikis' raw page text through their API.
6. https://stowiki.net/wiki/<Page> — Star Trek Online: missions, arcs, characters and dates, 2402–2414.
7. http://www.chakoteya.net — episode transcripts, for checking what happens on screen.

## Calendar
Earth's Gregorian calendar, years AD, with real weekdays (`calendar.json`, gregorian). Scene header `14 June 2373`. Federation ships and stations keep Federation Standard time on a 24-hour clock (`0800 hours`), with three duty shifts: alpha 0800–1600, beta 1600–2400, gamma 0000–0800. Stardates mark logs and orders: 1,000 units per year from 2323, so stardate 47000.0 is 1 January 2370, 50000 is 1 January 2373, 52000 is 1 January 2375; one unit is about 8 h 46 min. A log line opens `Captain's log, stardate 50564.2.` Bajor keeps its own calendar and seasons; Cardassians, Klingons and Romulans name dates in their own reckonings, rendered as reported speech.

## Rendering
- **Ships**: classes plain, names italic with prefix and registry on first mention: *USS Defiant* (NX-74205), Galaxy-class. Klingon *IKS*, Romulan *IRW*. Warp speeds as `warp six`; impulse `full impulse`; "drop out of warp". The stars stretch and snap; the deck hums higher.
- **Bridge talk** is clipped and formal. Orders in quotation marks with the acknowledgment: "Helm, bring us about, heading two-one-five mark one-four." "Aye, sir." Shield and hull percentages, torpedo counts and damage reports are dialogue, never narration. Red alert is a klaxon and red light; yellow alert a tone.
- **Weapons**: phasers are beams (orange-red on Starfleet ships, a single pulse burst from the *Defiant*'s cannons), hand phasers a thin beam with a whine; heavy stun drops a man without a mark, kill settings burn and at the top settings vaporize. Photon torpedoes are red-orange bolts; quantum torpedoes blue-white. Disruptors (Klingon, Cardassian, Romulan) are green or yellow bolts. Jem'Hadar weapons are polaron beams, purple, and their wounds carry an anticoagulant that keeps them bleeding.
- **Transporters**: a shimmer of light and a falling chime, the body dissolving top to bottom; Cardassian ones amber, Klingon red. Shields up means no beaming.
- **Comms**: a tap on the combadge, a chirp, `Sisko to Ops.` Answer `Go ahead.` Subspace calls appear on the viewscreen; distance brings lag only across sectors. The universal translator renders aliens in English in roman type; an untranslated word stays in its tongue in italics (*qapla'*, *jumja*).
- **Changelings**: in narration they flow; their liquid state is a golden-orange gel with a soft amber glow. Odo's face is smooth and unfinished. A shapeshifter is found only by blood screening or phaser sweep; the narration never confirms a disguised Changeling before the characters learn it.
- **Ranks** by title and surname (`Captain Sisko`, `Commander Worf`); a female captain is "Captain" and may be called "sir" by some crews. Bajorans give family name first (`Kira Nerys`, called Major Kira, or Nerys by intimates). Klingons by name and house (`Martok, son of Urthog`); Cardassians by rank and name (`Gul Dukat`, `Legate Damar`).
- **Money**: Federation citizens use no money at home; replicators and housing are free. Outside it, gold-pressed latinum: slips, strips, bars (100 slips = 1 strip, 20 strips = 1 bar). Prices from `systems/`.
- **Logs** may open or close a chapter in the speaker's voice, stamped with stardate.

## Peoples
- Humans: Federation core, Earth-born or colonial. Vulcans: logic, outward calm, pointed ears, no lies without reason. Andorians, Tellarites, Betazoids (telepaths, black irises), Trill (spots down the sides; some carry symbionts who keep lifetimes of memory). Bolians (blue, ridged).
- Bajorans: nose ridges, earring on the right ear, faith in the Prophets of the wormhole; fifty years of Cardassian occupation ended 2369.
- Cardassians: grey skin, neck ridges, spoon on the forehead; discipline, family, the state; love of argument and of enigma tales.
- Klingons: forehead ridges, honour, houses, the High Council, *bat'leth*; death in battle is the good death, the body only an empty shell.
- Romulans: Vulcan cousins with V-browed ridges; secrecy, the Tal Shiar, cloaked warbirds.
- Ferengi: large ears, latinum, the Rules of Acquisition; women clothed and kept from business by law until reform.
- The Dominion: Founders (Changelings) who rule; Vorta (pale, violet eyes, poor taste, cloned, obsequious diplomats); Jem'Hadar (grey, horned, bred soldiers addicted to ketracel-white, live less than twenty years).
- Breen: refrigeration suits and helmets, a garbled electronic speech no one parses.

## Geography
The galaxy in four quadrants. Alpha: the Federation core (Earth, Vulcan, Andor, Betazed, Tellar), Cardassia to its spinward, Bajor beside it, the Badlands between them, the Ferengi Alliance. Beta: the Klingon Empire and the Romulan Star Empire beyond the Neutral Zone. The Bajoran wormhole joins Bajor's system to the Idran system in the Gamma Quadrant, 70,000 light-years away, where the Dominion rules. *Voyager* is in the Delta Quadrant. Distances and times: `systems/travel.md`.

## Naming
Names, ships, prices and stock people for inventing new things: universe_generator.md.

## Texture
- Starfleet: carpeted corridors, LCARS panels in orange and lilac, the hum of a warp core, replicated coffee, "Earl Grey, hot", turbolifts, mess-hall view of the stars; uniforms: `systems/starfleet-uniforms-and-insignia.md`.
- DS9: Cardassian architecture, brown and amber, dim light, oval doors that roll aside, the Promenade, Quark's dabo wheel and holosuites, the Replimat, the Bajoran temple, the ore-processing stink; *raktajino*, *hasperat*, *jumja* sticks, *kanar*, root beer for the curious.
- Klingon ships: red light, steam, blood wine, gagh, songs at the table. Cardassian: grey and brown, cool, "the state is the people". Romulan: green-lit, quiet, eyes on everyone.
- Wartime: casualty lists on the Promenade, starbases crowded with damaged ships, the Ninth and Second Fleets, shore leave measured in days.
- Sayings: "Qapla'!" (success); "Walk with the Prophets"; "Make it so"; Ferengi "Once you have their money, you never give it back".

## Register
Grounded and real, no softening added. War kills crews by the thousand; death is permanent unless the source undoes it (transporter or temporal undoings are rare and costly). Starfleet officers rarely curse on duty; mild words ("hell", "damn") pass; Klingons curse with *petaQ*, Ferengi call humans hew-mons. Humour dry, mostly from character; technical talk only as much as the source uses.


===== FILE: calendar.json =====
{
  "name": "Earth Standard calendar (Gregorian, years AD) with Starfleet stardates",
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
  "seasons": [
    {"name": "Winter", "months": [12, 1, 2]},
    {"name": "Spring", "months": [3, 4, 5]},
    {"name": "Summer", "months": [6, 7, 8]},
    {"name": "Autumn", "months": [9, 10, 11]}
  ],
  "weekdays": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
  "times_of_day": ["dawn", "morning", "midday", "afternoon", "evening", "night"],
  "format": "{day} {month} {year}",
  "gregorian": true,
  "epoch_note": "Real Gregorian dates, years AD (2373 = the year the Dominion War opens). Stardates of the 24th century run 1,000 units per Earth year from 2323: stardate 47000.0 is 1 January 2370 at 00:00, 48000.0 is 1 January 2371, and so on; the decimal part of the thousand is the fraction of the year elapsed (stardate 51247 = 30 March 2374). Scene headers give the Earth date; logs and orders also carry the stardate. Seasons are Earth's Northern Hemisphere; ships and stations keep Federation Standard time and have no seasons."
}


===== FILE: universe_generator.md =====
# Generator — Star Trek
type: dossier | src: canon | last: s0000 | tags: naming, generator, prices, ships, colonies, npcs
one-line: names, ships, prices, places, stock people and quick rules for inventing new things that fit any era from 2063 to 2414

## Names
- **Human**: given + surname from any Earth culture, often mixed. Lena Okafor, Tomas Varga.
- **Vulcan**: one name, two syllables, hard consonants; men often S-, women T'. Sovek, Stelan, Skorrin, T'Rinn, T'Vera.
- **Andorian**: given + clan surname with a th'/sh'/ch'/zh' prefix by gender. Thelin th'Vasek, Ravi sh'Doran, Keth zh'Amar.
- **Tellarite**: one gruff syllable or two. Brakk, Gorv, Teshk, Narv.
- **Betazoid**: liquid vowels, given + family. Mirela Tavan, Ilanna Rhee, Dovan Aster.
- **Trill**: given + family; a joined Trill drops the family name for the symbiont's. Mareth Vosh, joined: Mareth Ilus; Selvan Krae, joined: Selvan Teru.
- **Bolian**: one or two clipped syllables. Brix, Hoyt, Melk, Tavo Rosk.
- **Benzite**: M-names ending in a consonant, from one geostructure so they look alike. Morvoc, Mendrel.
- **Bajoran**: family name first; titles before it (Vedek, Prylar, Ranjen). Halan Teo, Jessa Varis, Tarel Avi, Mereth Kovi.
- **Cardassian**: one or two names, hard endings; women's often end in -a. Gul Tarvok, Glinn Oruk, Gul Ravek.
- **Klingon**: harsh consonants, apostrophes, women often K'- or B'-; named as son/daughter of the father and of a house named for its founding patriarch. Torvek, son of Kahr; K'Vessa, daughter of Drath, of the House of Drath.
- **Romulan**: sibilant or Latinate. Commander Taveth, Senator Valdis, Sub-commander Ilvar.
- **Ferengi**: short, guttural. Vrek, Dosh, Plek, Grax, Nilt.
- **Vorta**: soft, doubled vowels or soft stops; clones carry a number only in Dominion files (Kelath Six). Kelath, Tevrin, Ovenna, Lirah.
- **Jem'Hadar**: two parts joined by an apostrophe; seniority, not family. Torak'tan, Kesat'oran, Vorak'tal.
- **Breen**: almost never named; officers by rank Thot. Thot Vrell.
- **Orion**: short, sharp, often with V, S or sh. Sevra, Kelsh, Vashti Doru.

- **Vau N'Akat**: two or three syllables with apostrophes or doubled vowels, often ending in -a or -an. Ilthuran, Asencia, Gwyndala.
- **Xindi-Primate**: given + surname, short and hard: Degra, Guralo, Kessick, Raan Tobek. **Xindi-Reptilian**: two hard syllables: Dolim, Sarvek, Kroth. **Xindi-Arboreal**: soft, double names: Jannar, Gralik Durr, Tannor Vey. **Xindi-Aquatic**: long names with dynasty: Kiaphet Amman'sor of the Ibix Dynasty.
- **Klingon (2260s)**: one or two hard syllables, often K-: Kor, Koloth, Kang, Kras, Korax, Kell.
- **Saurian**: soft, doubled vowels and a hard ending. Aennik Okeg, Ossik Tulen, Raelin Okar.
- **Iconian**: one or two syllables, an initial and apostrophe, women and men alike: M'Tara, L'Miren, T'Ket; invented: K'Seren, R'Mael.
- **Vaadwaur**: short, hard, single names: Gaul, Gedrin; invented: Varek, Daal.
- **Lukari**: double vowels, long soft names, given only. Kuumaarke, Tuulemaan, Aarniva, Kaalesse.
- **Tzenkethi**: caste title + clan + personal name joined by hyphen. Aarn Tzen-Tarrak, Neth Parr, Rihn Tal-Vessek.
## Ships
- **Starfleet**: USS + name, NCC + number (NX for prototypes), higher = newer; full lines in `systems/starship-classes.md`. Ranges: Excelsior and Miranda 2000–43000; Ambassador 10000s; Akira, Saber, Steamrunner, Norway 50000–64000; Nebula, New Orleans 60000s–72000s; Galaxy 70600–71900; runabouts 72000s; Sovereign, Intrepid, Defiant 73000–75000; post-war and Lower Decks-era builds (California, Luna) 75000–82000.
- **Starfleet name sources**: cities, rivers (runabouts always rivers), scientists, explorers, past ships, member worlds.
- Originals: *USS Arkhangelsk* (NCC-71912), Nebula; *USS Lise Meitner* (NCC-73927), Nova; *USS Irrawaddy* (NCC-72960), Danube runabout; *USS Cuauhtémoc* (NCC-62208), Akira.
- **Klingon**: IKS + Klingon word for a virtue, weapon, beast or a dead hero (*IKS Ch'Gharq*, Bird-of-Prey; *IKS Qul'Vor*, Vor'cha). No registry spoken; ships belong to a house.
- **Romulan**: IRW + Latinate or Romulan name (*IRW Velkara*, D'deridex warbird).
- **Cardassian**: Galors and Keldons named for fallen heroes, battles or old Cardassian words, two hard syllables (*Kerrak*, *Toral*). Ships are "the gul's".
- **Ferengi**: Marauders and freighters named for boasts or the owner (*Profitable Tide*, *Vrek's Fortune*).
- **Bajoran**: militia ships named for saints, provinces and Prophets' virtues (*Kendra Dawn*, *Hope of Rakantha*).

- Romulan Mining Guild ships by plain working names (*Narada*); Starfleet California-class ships after California cities (*Cerritos*, *Merced*, *Solvang*).
- *USS Leondegrance* (NCC-2176), Lancelot-class cruiser and Academy training ship, 2288–2336
- *IRW Tomed*, Ivarix-class Romulan flagship, lost 2311
- *USS Rutledge*, New Orleans class, O'Brien's ship in the Cardassian wars
- *Q'Maire*, Talarian militia warship of Endar
- **Earth 2150s**: NX-numbers for warp-five ships named for old Earth ships and shuttles (*Columbia*, *Challenger*, *Atlantis*); older ships named for virtues and cities (*Intrepid*, *Yorktown*); freighters ECS + a hopeful word (*ECS Horizon*, *ECS Fortunate*).
- **ECS freighters** (2110–2161): *ECS* + a hopeful or family name (*Horizon*, *Fortunate*, *Northern Star*, *Second Chance*), J and Y classes, warp 1.8.
- **Vulcan, 21st–22nd century**: name only, often T'- or Ti'- (*T'Plana-Hath*, *Ti'Mur*, *Seleya*); survey ships and cruisers.
- **Starfleet 2260s**: USS + name, NCC-1017 to NCC-1800 for Constitutions and their contemporaries (*Constellation* NCC-1017, *Defiant* NCC-1764, *Exeter* NCC-1706).
- Earth Starfleet of the 2150s: Daedalus class named for battles, explorers and American and world places (*Archon*, *Essex*, *Lovell*, *Carolina*, *Kearsarge*); NX names for ideas and great ships (*Endeavour*, *Atlantis*, *Pioneer*)
- *USS Belfast* (NCC-75633-C), Akira refit, Shon's ship 2404–2408; *USS Montgomery Scott*, Sovereign, damaged at Korvat 2405-05-23; *USS Lindberg*, frigate, the 2405 mutiny; *IKS Kang*, Vor'cha, Ja'rod; *IKS Vo'quv*, J'mpok's flagship carrier; *IRW Khnial*, D'deridex, Hakeev
- **Romulan Republic**: *RRW* + name, Rihannsu words and places of the lost homeworld (*Lleiset*); invented: *RRW Ael'hlai*, *RRW Dewa's Hope*.
- **Herald**: unnamed in Allied reports; logged by class and number (Vonph battleship 12).
- **Lukari**: LSS + concept word (*LSS Concordium*, *LSS Reskava*).
- *USS Pacifica*, Miranda; *USS Gagarin*, Oberth; *USS Asimov*, science cruiser; *IKS Ghargh*, K't'inga; *IKS Vo'taq*, K't'inga
- Klingon Chancellor's flagship: a K't'inga named for the homeworld (*Kronos One*)
## Prices
Units, rates and the DS9 list (drink, meal, holosuite, dabo, room, passage, freighter charter, bribe, used shuttle and freighter): `systems/money-and-latinum.md`. Prices double around Bajor in 2374–75. Gaps it leaves:
- Passage on a freighter, per day of travel: 15 slips; berth plus meals: 25.
- New runabout-sized craft, civilian: 25 bars; warp core overhaul: 3 bars.
- Hand phaser or Cardassian disruptor, black market: 2–3 strips; Klingon disruptor: 1 strip; a good *bat'leth*: 1 strip; phaser rifle: 8 strips.
- Forged travel papers: 5 strips.
- A pilot who asks no questions: 1 strip a day.

- **Earth, 2064–2150**: relief scrip to 2113 (meal 1, tug seat 500); from 2113 credits for colonies and aliens (Earth–Centauri passage 40, boomer berth to Draylax 300, used freighter 400,000).
- **Frontier credits, 2260s**: meal 1 credit, room 2–3, passage 10 a day, mining licence 2,000, used J-class freighter 50,000.
## Places
- **Federation colony** (core): 5,000–500,000 people; white-and-glass towns, farmland, a replicator centre, an elected council and administrator; Starfleet visits, never governs.
- **Frontier colony**: 200–5,000; prefab domes and sheds, a comm tower, an old Oberth calling twice a year, a doctor who is also the vet; a dispute over water, a border, or a Cardassian claim.
- **Starbase/Spacedock**: a dock miles across, thousands aboard under an admiral; dry-docks, yards, hospital, shops.
- **Small starbase/outpost**: 30–300 crew under a commander, one or two docking ports, a relay and sensor array, a lonely bar; on borders, watching.
- **Cardassian settlement**: grey stone, plazas with viewscreens for state broadcasts and trials, a Gul as governor, an Obsidian Order (until 2371) or Central Command informer on every street.
- **Klingon settlement**: a hall with a fire pit, a house's banner, a targ pen, warriors home from the fleet.
- **Ferengi settlement**: wet, crowded markets, every door with a fee, rain.
- **Bajoran settlement**: villages and farms recovering from occupation, a shrine with an Orb's alcove or a prylar, labour-camp ruins kept as memorials.
- **Rolling a world**: class letter (M habitable, L marginal, H desert, K needs domes, J/T gas giants, D/Y bare or demon); population (outpost, colony, world); government (Federation member, colony council, protectorate, Klingon or Cardassian holding, independent, theocracy); one hook (a plague, a relic, a smuggler's cache, a first-contact slip).

- Hromi Cluster — dozens of Class M worlds near Acamar, Federation-settled for decades, claimed by J'mpok 2405; Korvat — Federation colony in the Hromi sector, site of the 2289 talks, where the war began 2405-05-23; Ter'jas Mor — Klingon world given to the Orions, Melani D'ian's estate; Crateris — Reman colony in the Free State
- **Refugee camp**: tents and old prefabs on a cold world, a muddy square, too few blankets; an elected or self-made leader; resistance fighters come and go.
- **Abandoned colony world**: prefab ruins, a dead spaceport, survivors gone feral or gone
## Stock people
- **Starfleet ensign**: crisp uniform, over-rehearsed reports, nervous at being noticed, "Sir? I think I found something."
- **Chief petty officer**: sleeves pushed up, coffee mug, knows every relay by its sound, calls the captain "sir" and the ensign "kid".
- **Starfleet admiral**: grey at the temples, patient until not, speaks of "the big picture" and "the Council".
- **Freighter captain**: patched jacket, tired eyes, cargo-first; trusts Starfleet half-way.
- **Ferengi trader**: bowing, smiling, quoting Rules by number.
- **Klingon warrior**: braided hair, sash, a laugh that fills the room; drinks blood wine standing.
- **Cardassian gul**: immaculate armour, soft voice, a lecture on order and family; every courtesy a probe.
- **Vorta**: gracious, delighted, pale eyes that do not blink enough; "The Founders are most pleased."
- **Jem'Hadar First**: grey, still, white tube at the neck; speaks in vows, "We are Jem'Hadar."
- **Bajoran vedek**: robes and earring, gentle voice, politics under the serenity; "Walk with the Prophets."
- **Maquis cell member**: civilian clothes and a rifle, colonist's hands, bitter at the Federation that traded their homes away.
- **Orion smuggler**: green skin, jewellery, charming; always an exit plan.
- **Romulan sub-commander**: grey uniform with shoulder pads, polite as a knife, notes every word.
- **Federation colonist**: practical clothes, strong opinions about Starfleet.

- **Romulan refugee, 2385–87** (worn coat, a child by the hand, asks which world will still take them).
- **Neutral Zone monitor (2311–2364)**: alone at a listening post, logs nothing for years, still flinches at sensor ghosts.
- **Cardassian-front veteran**: field rations and lost friends; hates Cardassians and knows it.
- **MACO trooper**: camouflage, pulse rifle, calls officers sir, thinks Starfleet soft.
- **Boomer**: born on a warp-1.8 freighter, patched coveralls, lane slang, outruns trouble, toasts First Contact Day with a handshake.
- **Starbase commodore (2260s)**: green wrap tunic, desk-bound, proud of the regulations.
- **Earth Starfleet convoy captain (2150s)**: weathered, patient, protective of freighters, calls the Romulans "the unseen"
- **Federation News Service analyst** (smooth voice, always one source short of the truth)
- **Republic officer** (grey-and-green uniform, direct, quick to say the Republic is not the Empire).
- **Temporal agent**: an officer from another century who knows how this one ends and must not say.
- **Bajoran refugee camp leader**: patched coat, lined face, bargains hard for blankets and medicine, asks what the Federation ever gave Bajor.
- **Klingon consul** (fat, drunk, disgraced, still a general underneath)
- **Klingon consul on Nimbus III** (fat, drunk, once a great general; wakes up in a crisis)
## Inventing that fits
- **New species**: one visible mark (forehead or nose ridges, spots, colouring, ears) plus one cultural trait carried to an extreme (honour, ritual, trade, telepathic etiquette).
- **New tech**: treknobabble is a real particle or field + a verb + a ship system (an inverse tachyon pulse through the main deflector). Every gadget has a cost (power, a tired crew, a damaged system), a limit (range, minutes, one use) and is never repeatable at scale, or it would already be in the fleet.
- **Anomaly of the week**: spatial phenomenon + what it does to people or the ship + a deadline (a nebula feeding on warp fields; six hours).
- **Mission seeds**: escort a convoy; evacuate a colony before a storm; a distress call that is a trap; a defector asks for asylum; a first contact goes wrong; a treaty signing threatened.

## Era files
Each era section (uniforms, ships, stock people, places and prices, what the powers are doing, mission seeds) is in its file:
- universe_generator_2064-2161.md — 2064–2161: Earth rebuilt, the Xindi, the coalition, the Romulan War, the founding
- universe_generator_2259-2293.md — 2259–2293: Pike, Kirk's five-year mission, the films
- universe_generator_2295-2387.md — 2295–2387: the long peace, the Cardassian wars, the Borg and the Klingon civil war, Lower Decks, Mars and the supernova
- universe_generator_2399-2414.md — 2399–2414: Picard's last years, after Frontier Day, the Klingon war, the Iconian War and after


===== FILE: universe_generator_2064-2161.md =====
# Generator — Star Trek: the road to the Federation, 2064–2161
type: dossier | src: canon | last: s0000 | tags: generator, uniforms, ships, npcs, prices, mission-seeds
one-line: era sections for 2064–2161: Earth rebuilt, the Xindi, the coalition, the Romulan War, the founding

## 2064–2150 (Earth rebuilds under Vulcan watch)
- **Uniforms**: 2064–2090s: salvage clothes, parkas, utility vests, Council relief armbands; Vulcans in hooded robes of brown and grey. UESPA crews in white coveralls with the globe-and-orbit patch. Boomers in patched coveralls with the ship's patch. Starfleet from 2135: navy jumpsuits, coloured shoulder piping coming in by the 2140s; NX test pilots in orange flight suits. Officials in plain dark suits.
- **Ships**: the *Phoenix* (to 2129, then the Smithsonian); UESPA warp tugs and ore carriers at warp 1–1.4 (2067–2090s); the *Valiant* (2065), *Friendship 1* (2067), the *Conestoga* (2069), the *Mariposa* (2123); Cochrane Company liners (Earth–Centauri in five days by 2106); ECS J- and Y-class freighters at warp 1.8 from 2110, *ECS* + a name (*Horizon*, *Fortunate*, *Northern Star*, *Lucky Penny*); UESPA, then Starfleet patrol ships at warp 1.8 (2130–); Daedalus-class spheres at warp two (2138–); NX-Alpha, -Beta, -Delta test vehicles (2143); *Enterprise* NX-01 building (2148–). Vulcan survey ships and cruisers with ring nacelles at warp 6–7; Andorian cruisers; Nausicaan raiders; an occasional Klingon ship far out.
- **Stock people**: **Reconstruction delegate** (patched suit, a town's credentials in a satchel, talks ration figures and ceasefires); **Vulcan observer** (robe, folded hands, answers exactly what was asked and offers medicine, never engines); **Cochrane Company engineer** (grease to the elbow, Bozeman accent, curses the Vulcans fondly); **UESPA mission controller** (headset, countdown voice, coffee gone cold); **boomer captain** (family at the mess table, bargains in six ports, outruns what she can't outfight); **boomer kid** (born between stars, has walked more worlds than any admiral, flies the ship at eleven); **Nausicaan raider** (tusked, armoured, takes cargo and laughs); **Starfleet test pilot** (flight jacket, 602 Club tab, believes warp three is next week); **Warp Five Complex engineer** (Henry Archer's drawings pinned up, swears the engine stays Earth's own); **Augment child** (Trialas IV, too strong, too quick, polite as a blade).
- **Places and prices**: Bozeman (silo museum, statue from 2129, the Warp Five Complex), Geneva (the Council hall), San Francisco (the Vulcan consulate, embassy, Sausalito compound; Starfleet Headquarters from 2135; the 602 Club), Luna (Tranquility, New Berlin from 2100), Mars (self-sustaining 2103), Alpha Centauri (Cochrane's home), Terra Nova (silent from 2083), Draylax, Vega colony, Rigel X, the Tenebian moons. To about 2113 Earth trades in relief scrip and barter: a meal 1 scrip, a week's work on the convoys 20, a seat on an orbital tug 500. From 2113 Earth citizens need no money at home; the credit is for colonies and aliens: passage Earth–Centauri 40 credits, a boomer berth Earth–Draylax 300, a cargo pod's hire for a run 2,000, a used warp-1.8 freighter 400,000, a black-market phase pistol at Rigel X 150.
- **Mission seeds and what the powers are doing**: Earth rebuilds through the Council, unifies slowly (trade compact 2092, end of want 2113, European Hegemony 2120s, United Earth 2150) and pushes outward faster than the Vulcans advise; the Vulcan High Command feeds, heals and watches, refusing warp data, and fights a cold war with Andoria over Weytahn (annexed 2097) with a listening post at P'Jem; boomers carry Earth's trade and arm against Nausicaans; Soong hides Augment children on Trialas IV (2134–44). Seeds: run a relief convoy through warlord country (2064–77); guard a Cochrane engine test from saboteurs; find out what the Vulcan observer is really reporting; a freighter boarded by Klingons who take nothing; a boomer child sick between ports; trace the stolen embryos; break the warp barrier in a test vehicle against orders.

## 2153–2154 (The Xindi crisis)
- **Uniforms**: Starfleet navy-blue jumpsuits with coloured shoulder piping (gold command, red operations, blue sciences), mission patch left, United Earth flag right; padded jackets for away teams; MACOs in grey-and-blue digital camouflage and black armour. Vulcans in High Command robes and quilted grey; Andorian Imperial Guard in dark leather and fur; Xindi by species: Primates in long high-collared coats, Reptilians in segmented armour, Arboreals in layered robes.
- **Ships**: *Enterprise* (NX-01), refitted with photonic torpedoes and extra plating, the only Earth ship in the Expanse; *Columbia* (NX-02) building; Earth's home pickets of warp-three Intrepid- and Daedalus-type ships (*Intrepid*, Captain Ramirez); Vulcan Suurok and D'Kyr cruisers; Andorian Kumari-class cruisers; Klingon birds-of-prey and Raptors (Duras); Xindi Reptilian warships, Insectoid ships and shuttles, Aquatic water-filled cruisers, Primate transports; Expanse traders and pirates (Osaarian), Triannon zealot ships.
- **Stock people**: **MACO trooper** (camouflage, pulse rifle, calls officers sir, thinks Starfleet soft); **Expanse trader** (patched hull, trades only for trellium-D or chips of plating, sells rumours of the Xindi); **Xindi-Primate engineer** (ridged temples, long coat, proud of the work, afraid of the Reptilians); **Xindi-Reptilian soldier** (hissing, heat-loving, blade and rifle, contempt for mammals); **Florida survivor** (lost a town in 2153, angry at aliens, a Terra Prime pamphlet in the pocket); **Vulcan High Command officer** (courteous refusal, a file on every human); **Andorian guardsman** (antennae up, calls humans pink-skins, owes or is owed); **Klingon bounty hunter** (wants Archer's price); **Syrrannite pilgrim** (hooded, IDIC pendant, quotes Surak, avoids patrols).
- **Places and prices**: inside the Expanse, trellium-D is currency, a few kilos buy a fuel load or a name; slave markets and trellium mines; Earth's coast camps in Florida and Venezuela; no money on Earth, credits for colonies and alien ports; ship's mess and no replicators.
- **Mission seeds**: find a Xindi who will talk; trade for trellium without being robbed; a derelict Vulcan ship in the Expanse; an anomaly turns the ship inside out for six hours; a sphere's wave changes physics on a world; a Reptilian agent aboard; a home-front rally turns ugly at an alien consulate; Duras's men in a Klingon port.
- **What the powers are doing**: Earth grieves, builds *Columbia* and waits for word; Vulcan's High Command under V'Las refuses help and readies against Andoria; Andoria sends Shran after the weapon; the Klingons hunt Archer's bounty; the Romulans watch and plan their drones; the Xindi Council builds the weapon and splits over it.

## 2154–2155 (The coalition years)
- **Uniforms**: as above; T'Pol in Starfleet blue as commander from 2154-03; reformed Vulcan in civilian robes; ridgeless Klingons hide under hoods; Terra Prime members in work overalls with a stylised Earth badge; Coalition delegates in their own dress.
- **Ships**: *Enterprise* and *Columbia* (from 2154-11) the NX line, *Challenger* building from 2155-04; Vulcan cruisers loaned to Coalition pickets; Andorian and Tellarite fleets; Romulan birds-of-prey unseen, holographically masked drones and telecaptured freighters; Klingon birds-of-prey on the Borderland; Orion interceptors; Earth freighters (ECS) on the Coalition lanes.
- **Stock people**: **Coalition liaison officer** (an alien aboard an Earth ship, translator in ear, learning manners); **Tellarite trade delegate** (argues as courtesy, counts every loss); **Aenar** (white, blind, telepathic, gentle, from Andoria's north); **QuchHa' Klingon** (smooth brow, hood up, bitter); **Section 31 handler** (civilian jacket, no ident, calls in old debts); **Terra Prime recruiter** (a polite miner with a cause); **Orion slaver** (green-skinned women and pheromones, Harrad-Sar's courtesy); **freighter captain on the Romulan border** (afraid his own ship will turn on him).
- **Places and prices**: San Francisco's coalition halls; Babel, the neutral planetoid for talks; Coridan's dilithium mines under raid; Verex III slave market (a captive Vulcan sells for millions); Mars and its verteron array; Cold Station 12 sealed.
- **Mission seeds**: escort a freighter on a lane where ships vanish; find the ship that turned on its own crew; mediate Andorians and Tellarites before they shoot; hunt Augment survivors on the Borderland; smuggle a QuchHa' family out; a Terra Prime cell inside a starbase; a Romulan drone hiding behind a friendly hologram.
- **What the powers are doing**: Earth hosts the Coalition and builds ships; Vulcan, reformed under T'Pau, opens to Earth; Andoria and Tellar join, quarrel and hold; the Klingons hide the QuchHa' and keep apart; the Romulans raid by telecapture and mass on the border for the war of 2156.

## 2156–2160 (The Earth–Romulan War)
- **Uniforms**: Earth Starfleet's navy-blue jumpsuits with coloured shoulder piping (gold command, red operations, blue sciences), mission patch left, United Earth flag right; utility jackets and armour vests in combat; MACOs in grey digital camouflage with pulse rifles. Admirals in dress grey. Civilians in plain practical clothes; refugees in issued coats.
- **Ships**: NX class (warp 5, the flagship *Enterprise*, *Columbia* to 2157, new-builds from 2158); Daedalus class (spherical hull, warp 3–4, the war's workhorse); Intrepid type; armed Earth Cargo Service freighters. No *USS* prefix. Romulan birds-of-prey with painted wings, unseen; telecapture motherships (2156); Vulcan, Andorian and Tellarite cruisers only in 2156 and again from 2160-04. Full lines: `systems/starship-classes/earth-starfleet-2150s.md`.
- **Stock people**: **Daedalus-class captain** (tired, loyal to his convoy, knows every freighter master by name); **MACO sergeant** (shaved head, pulse rifle, hates boarding actions, swears she'll see a Romulan face one day); **boomer turned gunner** (born on a freighter, crews a bolt-on phase cannon, calls the ship "she" and Starfleet "the blues"); **colonial refugee** (from Deneva or Calder II, a bag and a grievance, wants to go home); **war-cabinet aide** (San Francisco, sleepless, carries casualty figures on a padd); **Vulcan observer** (says Vulcan is not at war, helps anyway, off the record); **Andorian Guard veteran** (bitter about 2156, itching to come back); **Terra Prime agitator** (blames the aliens for the war); **Romulan centurion** (heard over comms only, a voice and a code).
- **Places and prices**: Earth has no money at home; credits for colonies and alien ports. Refugee camps in Australia and Patagonia (2157 on). Starbase 1 in Earth orbit (2158 on); Jupiter Station and the Mars yards; forward base on Calder II (2158 on); front colonies Deneva, Altair VI, Alpha Omega B; neutral ports at Rigel and Denobula; a convoy berth on an armed freighter is free to anyone with orders.
- **What the powers are doing**: Earth fights alone from 2156-06 behind a line from Deneva to Alpha Centauri, convoys, raids, builds ships; Vulcan stays out but sells; Andoria and Tellar sit out until 2160-04; Haakona fights in 2156 and is felled by plague in 2157; the Vissians share sensor data; the Romulans raid, probe Sol (2158), strike Earth (2160-02-10), and lose at Cheron.
- **Mission seeds**: run a dilithium convoy from burned Coridan; find the minefield closing Berengaria; recover a Romulan wreck before it self-destructs; evacuate an outpost before the raiders come back; hunt a hidden ship in the Kuiper Belt ice; carry a Vulcan "trade attaché" who is not one.

## 2161 (The Federation founded)
- **Uniforms**: the same blue jumpsuits through the year; dress greys at the founding. From 2161-10-19 the Federation Starfleet's patch replaces United Earth's flag on the right shoulder; Vulcan, Andorian and Tellarite officers in Starfleet blue from 2161-11. Delegates in formal robes (Vulcan), padded leathers and furs (Andoria), layered heavy robes (Tellar), dark suits (Earth).
- **Ships**: NX and Daedalus classes; *Enterprise* to 2161-11-20; from 2161-10-19 every ship is *USS* with an NCC registry. Vulcan cruisers in Earth orbit for the signing; Andorian ships at home under the Imperial Guard. Neutral Zone outposts in asteroids from 2161-02.
- **Stock people**: **charter-talk delegate** (tired, sure the next clause will break everything); **Vulcan aide** (precise, translating Andorian insults into Vulcan courtesy); **Tellarite clerk** (argues the coffee, the chairs and Article 9 with equal heat); **Andorian demobbed guardsman** (antennae flat, no war left, looking for work); **Neutral Zone outpost tech** (six-month tour in an asteroid, talks to the sensor screen); **Starfleet officer under the new flag** (proud and unsure what "Federation" means for her career); **reporter in the Charter Hall gallery**; **war widow** (lost someone at Cheron or Madrid; wary of the new allies).
- **Places and prices**: Charter Hall and Starfleet Command in San Francisco; Starbase 1; the Neutral Zone outposts; Vulcan's ShiKahr, Andoria, Tellar Prime as delegation capitals; Madrid and Tunis rebuilding; credits still the unit off Earth.
- **What the powers are doing**: Earth, Vulcan, Andoria and Tellar negotiate (04–07), ratify (08–09) and sign (10-11) the Charter; Starfleet becomes the Federation's (10-19), Archer its Chief of Staff; the Romulans confirm the treaty and fall silent behind the Zone; the Klingons send an envoy in June, no greeting in December, and shadow freighters on their flank; Coridan, Denobula and Rigel V watch and ask about membership; Draylax keeps away.
- **Mission seeds**: guard a delegation from Terra Prime; carry ratification documents to Andoria before a deadline; find who is leaking the draft charter; check a silent Neutral Zone outpost; escort a Klingon envoy who wants to see the Federation's ships; mediate a dispute between Andorian and Tellarite crews on the first mixed ship.


===== FILE: universe_generator_2259-2293.md =====
# Generator — Star Trek: the original crew, 2259–2293
type: dossier | src: canon | last: s0000 | tags: generator, uniforms, ships, npcs, prices, mission-seeds
one-line: era sections for 2259–2293: Pike, Kirk's five-year mission, the films

## 2259–2264 (Pike's Enterprise)
- **Uniforms**: Starfleet tunics in command gold, sciences blue and operations red, with a metallic delta on the left breast, a dark ringed collar and black trousers or skirts; dark grey-blue jumpsuits for field and engineering crews; cadets in pale grey. Captains may wear a wrap tunic; admirals a grey jacket with braid. Civilians on frontier worlds in practical canvas, quilted jackets and boots.
- **Ships**: Constitution class (*Enterprise* NCC-1701, *Farragut* NCC-1647, *Cayuga* NCC-1557), Crossfield class retired from the front, Hiawatha hospital ships, Walker and Shepard classes on patrol, Oberth-type science scouts, J-class freighters and ore haulers; Klingon D7s from 2262 and older Bird-of-Prey types; Gorn warships, sleek and hunting, seen only when they strike; Orion corsairs.
- **Stock people**:
  **Frontier colonist** (prefab dome, rifle by the door, distrusts Starfleet until the Gorn come);
  **Klingon war veteran** (Federation or Klingon, scarred from J'Gal or the Binary Stars, unable to stop fighting);
  **Starfleet cadet on rotation** (eager, everywhere, wrong department every week);
  **Orion corsair** (green, charming, a disruptor under the jewellery, cargo of someone else's);
  **Illyrian exile** (modified, hiding it, works where no one tests blood);
  **Gorn survivor** (colonist who saw the hunters and will not talk about it);
  **Starbase One dockhand** (worn coveralls, knows which captain owes which favour);
  **Vulcan science liaison** (correct, curious, quietly appalled by human shore leave).
- **Places and prices**: Starbase One, the fleet's great dock; frontier colonies on the Gorn border, Puget Sound, Parnassus Beta, armed after 2261; Kiley 279, Majalis, Illyria. Inside the Federation no money; on the frontier credits: a meal 1 credit, a bunk 3 a night, passage on a freighter 10 a day, a used shuttle 3,000.
- **Seeds and the powers**: the Gorn strike colonies and vanish (2259–2262), then a wary quiet behind warning buoys; L'Rell holds the Klingon border cold while D7s leave the yards and Kor occupies Mat'aar (2263); the Romulans unseen; Orion raids on the Rigel lanes; first contacts with pre-warp worlds; a godlike child at a party; a derelict starship lost for years; a temporal storm.

## 2265–2270 (Kirk's five-year mission)
- **Uniforms**: 2265: tunics in gold, blue and red with black ringed collars and the delta, black trousers. 2266–70: velour pullover tunics, command gold (shading olive), sciences blue, operations and engineering red, black collars, rank braid on the cuffs; women in matching minidresses and boots; commodores in green wrap tunics; dress uniforms with gold braid. Klingons in gold quilted sashes and dark tunics, smooth-browed; Romulans in grey quilted uniforms and helmets. Civilians in tunics and wraps, bright synthetics.
- **Ships**: Constitution class (*Enterprise*, *Constellation*, *Excalibur*, *Exeter*, *Intrepid*, *Defiant*, *Lexington*, *Potemkin*, *Hood*, *Farragut*), Class F shuttlecraft (*Galileo*, *Columbus*), J-class training ships, scout ships and freighters; Klingon D7 battlecruisers; Romulan Birds-of-Prey (2266) and D7-type warships under Romulan flags (from 2268); Tholian web ships; Gorn cruisers.
- **Stock people**:
  **Klingon officer** (smooth-browed, goatee, sash, smiles while threatening, cites the Organian treaty when caught);
  **Romulan centurion** (grey helmet, old soldier's courtesy, hates the Praetor's political officers);
  **Starfleet yeoman** (beehive hair, data slate, coffee and a hidden tool kit);
  **Frontier miner** (rough, lonely, lithium or dilithium under his nails, wants a wife or a drink);
  **Interstellar trader** (vest of pockets, tribbles or flame gems, a price for everyone);
  **Starbase commodore** (green tunic, desk and charts, has not commanded in years);
  **Federation colonist** (idealist settler, plans for a utopia, no weapons);
  **Federation envoy** (sash, document case, impatient with captains);
  **Orion slave trader** (green dancers on the deck, gold in the hold, a Syndicate name);
  **Vulcan ambassador** (robes, calm, ancient clan, will not lie).
- **Places and prices**: Starbase 11 and Starbase 10; Deep Station K-7 near Sherman's Planet; Memory Alpha; the Neutral Zone outposts; frontier mining worlds (Rigel XII, Janus VI, Motherlode); Argelius II for shore leave. Credits on the frontier: a tribble 10 credits from a trader; a drink at K-7 half a credit; a room at a starbase 2 credits; a mining licence 2,000; a used J-class freighter 50,000.
- **Seeds and the powers**: the Klingons push at border worlds and, after 2267, race the Federation for planets under the Organian treaty, arming proxies (Neural, Capella IV) and poisoning grain (K-7); the Romulans, first seen in 2266, raid and probe the Zone, buy Klingon ships and lose a cloak (2268); the Tholians claim space without warning and spin webs (2269); the Federation admits Coridan (2267), argues over Gideon, and runs its far frontier with one starship a sector. Seeds: a godlike being on an unmapped world; a distress call from a lost colony; a disputed planet to develop; a smuggler with dangerous cargo; a Klingon ship in the same orbit; a time portal.

## 2271–2284 (V'Ger and the quiet years)
- **Uniforms**: 2271–2278, pale one-piece jumpsuits in grey, beige and white with a coloured disc behind the delta (white command, orange sciences, green medical, red engineering, gold security and operations), flag officers in white; from May 2278 the maroon double-breasted jacket over a white turtleneck, division colour on the collar and shoulder strap, cadets in red. Klingons ridged again as the augment cure spreads from 2271: dark quilted armour, sashes, house emblems.
- **Ships**: refit Constitutions (*Enterprise*, *Intrepid*, *Excalibur*, *Constellation*) back in service 2272–74; Miranda-class cruisers from 2274 on the borders (*Reliant*, *Pacifica*-type names); Soyuz-class border cutters (*Bozeman*); Oberth science ships from 2279 (*Gagarin*, *Grissom*); the Constellation class from 2284; the *Excelsior* laid down 2283. Klingon K't'inga battle cruisers from 2271 (*Amar*, *Ghargh*, *Vo'taq*), B'rel Birds-of-Prey from 2280. Romulans in old Birds-of-Prey and Klingon-built D7s.
- **Stock people**: **Refit yard engineer** (hard hat, scorched gloves, swears at the intermix ratio, has not seen sunlight in a month); **Klingon K't'inga captain** (ridged, scarred, contemptuous of the Organian treaty, wants a pretext); **Starfleet Intelligence analyst** (civilian clothes, counts Klingon cruisers for Operation Dixie, believes war is coming); **frontier colonist** (Klingon raids last spring, a phaser rifle by the door, no faith in the Council); **Academy cadet** (red jacket, sweating the Kobayashi Maru, quotes Captain Spock); **Deltan officer** (bald, serene, under the celibacy oath, unsettling to humans without trying); **Nimbus III settler** (ragged, desert-dried, owes three consuls and fears all of them); **independent freighter master** (runs dilithium near the Neutral Zone, pays Klingon tolls nobody admits exist); **Vulcan scholar** (stiff with humans after Spock's World, curious about Gol).
- **Places**: Earth's orbital drydocks and, from 2279, Spacedock One; Epsilon IX and its 2275 successor on the Klingon border; Starbase 11 and Starbase 12 at the Typhon Expanse; Nimbus III's Paradise City; Regula I (secret); Ceti Alpha V (forgotten). Credits still change hands on the frontier: passage on a freighter 20 credits a day, a hand phaser on the black market 200, a Klingon disruptor 120.
- **What the powers are doing**: the Federation refits its fleet, expands rimward, elects Oromon (2273), Salamorn (2277), Ixan (2281) and Roth (2285); the Klingons rebuild after the *Amar*, ration food, cure their augment virus, raid convoys and test the treaty without breaking it; the Romulans stay behind their Zone, kidnap Warrantors, harvest Vulcan minds at Levaeri V and fray in civil strife from 2276; the Breen first met 2275; the Tholians open relations 2271.
- **Mission seeds**: escort a colony convoy past K't'inga patrols; recover an amnesiac scientist the Klingons want for their famine; mediate dilithium claims on a volcanic world; investigate a madness outbreak on an ice world; find a Klingon cruiser lost in a dimensional storm; carry a Klingon defector home quietly; test a new drive that tears space; survey dead worlds for a secret science project.

## 2285–2287 (Khan, Genesis and the probe)
- **Uniforms**: the maroon Starfleet jacket, double-breasted with a flap closing across the chest, rank on the shoulder strap and the left sleeve cuff, worn over a white turtleneck; division colour on the shoulder strap and quilted turtleneck collar trim (white command, gold operations, grey sciences, red engineering and security, green medical); cadets in red; a grey field jacket off the ship; admirals in white dress whites with gold. Klingons: ridged brows, long hair, plate-and-leather armour and baldrics. Romulans in grey padded tunics.
- **Ships**: Starfleet — the Constitution-class refit (*Enterprise*, scuttled 2285; *Enterprise-A* from 2286), Miranda-class cruisers (*Reliant*, *Saratoga*), Oberth-class science ships (*Grissom*), the transwarp prototype *Excelsior* (commissioned 2286); Spacedock One over Earth. Klingon — K't'inga battle cruisers, B'rel and K'vort Birds-of-Prey with cloaks. Romulan — Birds-of-Prey and new warbirds. Civilian — Federation freighters, Orion raiders, hired merchantmen.
- **Stock people**: **Genesis scientist** (lab coat, sleepless, furious at Starfleet's interest); **Starfleet cadet** (red jacket, nervous at the Kobayashi Maru, proud of the training ship); **Augment exile** (sun-scarred, ragged salvage cloth, speaks of Khan as a god); **Klingon Bird-of-Prey captain** (hair loose, armour, wants Kirk's head for Kruge's house); **Klingon agent** (cloaked, buys secrets in Federation ports through hired ships); **Spacedock dockmaster** (tired, polite, a hundred ships in the queue); **Nimbus III drifter** (dust-caked, armed, nowhere else to go, Sybok's follower by 2287); **Federation councillor** (robes, speeches, a vote on Kirk's fate); **bounty hunter** (after the Klingon price on Kirk, 2287).
- **Places and prices**: the Federation uses no money; Spacedock's officers' lounge, the Academy at San Francisco, Mount Seleya on Vulcan; Paradise City on Nimbus III, a cantina of drifters from three empires where a drink is a credit chit or a favour; the Klingon border colonies.
- **What the powers are doing**: Starfleet under Morrow, then Cartwright (from 2286-03), keeps Genesis secret, then bans it; the Klingon High Council under Kesh, then Lorak (from 2287-12), calls Genesis a weapon and Kirk a criminal, puts a bounty on him (2287); the Romulans watch and send a consul to Nimbus III. Earth rebuilds after the probe.
- **Mission seeds**: survey a dead world for a secret project; a cadet cruise that becomes a real fight; Klingon agents after a sealed science file; a fugitive admiral's crew on Vulcan needs parts for a stolen ship; the probe's dead ships drift powerless at the border; a bounty hunter has the captain in a cage; the Planet of Galactic Peace is in arms.

## 2288–2293 (The road to peace with the Klingons)
- **Uniforms**: as 2285–87; by 2293 the jacket shows wear and the *Enterprise-A* has bare metal corridors; Klingon officers in dark armour and high-collared tunics; the Federation President and councillors in long robes.
- **Ships**: the *Enterprise-A* (Constitution refit, flagship to 2293), the *Excelsior* and a few new Excelsior-class sisters, Miranda and Oberth ships everywhere, the *Pacific* and other test ships; Klingon K't'inga cruisers (*Kronos One*, the Chancellor's), Birds-of-Prey, the prototype Bird-of-Prey that fires while cloaked (2293); Romulan warbirds behind their zone; Tholian ships at the interphase rift.
- **Stock people**: **cold-war admiral** (big, decorated, sure the Klingons respect only strength); **Klingon diplomat** (booming, hyperbolic, pounds tables, killed his predecessor for the post); **Klingon Academy officer** (Chang's student, trained for a lightning war across the zone); **House of G'Iogh partisan** (2290–92, Emperor Melkor's man, takes Romulan money); **Excelsior survey officer** (sample-mad, three years from home); **young Vulcan officer** (top of her class, cool, privately certain the Klingons cannot change); **Rura Penthe convict** (furs, ice, every species, trusts no one); **Federation peace delegate** (hopeful, under-protected, a target).
- **Places and prices**: Starbase 49 and Korvat, sites of failed peace talks; Spacedock and the Academy; Rura Penthe's ice mines; Nimbus III wound down from 2290; Praxis and its mines until 2293; Khitomer, a Klingon colony near the Romulan border chosen for the conference. Klingon border trade runs on dilithium; black-market dilithium and a pilot who asks no questions are worth more than any credit.
- **What the powers are doing**: the Federation under Hiram Roth, then Ra-ghoratreii (from 2289), tries talks at Starbase 49 (2287), Korvat (bombed 2289-12) and in secret through Spock (2291); Starfleet under Cartwright arms and patrols. The Klingon Empire: Lorak ails, Chang crushes Kalnor (2290), Melkor's war splits the Empire (2291-12 to 2292-05), Tal'Ihnor is lost and Praxis overmined; Gorkon Chancellor 2292-05; Praxis explodes 2293-01-15; Gorkon offers peace and is murdered; Azetbur signs at Khitomer 2293-02-24.
- **Mission seeds**: escort a delegation to talks someone wants bombed; a Klingon renegade faction wants to start the war the Council will not; rescue prisoners of war the Empire denies holding; a protomatter weapon test going wrong; a stolen Klingon relic must go home before it brings down the government; a young captain hunts the *Enterprise-A* for glory; a Vulcan helmsman's quiet logic hides a conspiracy.


===== FILE: universe_generator_2295-2387.md =====
# Generator — Star Trek: the long peace to the supernova, 2295–2387
type: dossier | src: canon | last: s0000 | tags: generator, uniforms, ships, npcs, prices, mission-seeds
one-line: era sections for 2295–2387: the long peace, the Cardassian wars, the Borg and the Klingon civil war, Lower Decks, Mars and the supernova

## 2295–2343 (The long peace)
- **Uniforms**: the maroon jacket with white turtleneck, division colour on collar and shoulder strap, rank on the shoulder bar, the delta on the breast, through the 2330s; from the 2340s the *Enterprise-C* pattern (maroon-shouldered tunic, coloured undershirt, collar pips, the first combadge). Cadets in grey. Klingons in the old studded armour and baldrics; Romulans unseen after 2311; Cardassians in grey-black ridged armour. Civilians: high collars, layered tunics, long coats on the frontier.
- **Ships**: Excelsior class (the backbone: *Excelsior* to 2308, *Enterprise-B* 2293–2331, *Hood*), Miranda frigates, Oberth science ships, Constellation class (*Stargazer*), Lancelot-class training cruiser *Leondegrance*; Ambassador class from 2332 (*Enterprise-C*). Klingon K't'inga cruisers and Birds-of-Prey, new cruisers from 2332, K'Vort in the 2340s. Romulan Ivarix-class singularity warbirds (2306–2311), then nothing seen. Cardassian survey ships and early warships; Galors from 2340. Tzenkethi pickets that will not answer hails. Freighters in the old blocky style; Bajoran sublight ships and smuggler raiders.
- **Stardates**: four-digit to 2322; from 2323-01-01 the 1,000-a-year rule.
- **Money and prices**: Federation credits still used between citizens to the 2320s, fading by the 2330s as replicators spread; at the frontier, credits, latinum and barter. Passage on a freighter 10 credits a day; a meal in a starbase bar 2 credits; a dom-jot game 1 credit a round, rigged tables free; a forged Bajoran travel pass 50 credits, or a strip of latinum.
- **Places**: Federation core worlds at peace; Klingon border colonies of Praxis refugees with Federation terraformers; the Romulan Neutral Zone's listening posts after 2311; the Foxtrot sector war grave; Bajor under occupation (camps, curfews, refugee worlds like Valo II); Raknal V split between Klingon and Cardassian settlers from 2328; the Academy in San Francisco with Boothby in the gardens; Starbase Earhart's Bonestell bar.
- **Stock people**:
  - **Excelsior-class officer**: maroon jacket, careful formality, fought nobody yet; "Mister" to every subordinate.
  - **Klingon Praxis refugee**: proud, poor, resents the Federation food he eats.
  - **Klingon trade envoy**: haggles like a duel, drinks like a feast, quotes the Accords by article.
  - **Romulan diplomat (to 2311)**: grey robes, perfect courtesy, reports every word home.
  - **Neutral Zone monitor (after 2311)**: bored, lonely, logs empty space for years and still flinches at a ghost on sensors.
  - **Cardassian adviser**: soft-spoken, generous, there to help Bajor; then the garrison lands.
  - **Bajoran resistance fighter**: farmer's clothes, an old phaser rifle, a d'jarra earring kept in a pocket.
  - **Bajoran refugee**: on Valo II or a freighter deck, a family photograph and a list of the dead.
  - **Academy cadet**: grey uniform, ambition, a game of parrises squares and a gardener's advice.
  - **Frontier colonist**: prefab dome, Starfleet frigate twice a year, a Cardassian or Tzenkethi ship on the horizon.
- **What the powers are doing**: Federation: peace, exploration, aid to the Klingons, the Romulan Zone watched after Tomed, Bajor ignored under the Prime Directive. Klingons: Praxis recovery under Azetbur (to 2311), stagnation under Kaarg (2311–23), Ditagh (2323–34), Kravokh's prosperity and the Betreka cold war with Cardassia (2328–46); the alliance grows from joint patrols to a treaty in 2344. Romulans: expansion to 2311, Tomed, then silence and secret sabotage under Praetor Dralath. Cardassia: famine, then Bajor (annexed 2319, province 2328), then Raknal V. Tzenkethi: closed and hostile on the frontier. Tholians: border talks 2297–98, an incursion 2309.
- **Mission seeds**: escort a relief convoy to Qo'noS through jeering Klingon pickets; hunt the Albino's raiders; a Romulan sleeper agent aboard; first contact in the Lesser Magellanic Cloud; inspect a dismantled Klingon outpost that is not dismantled; a Foxtrot sector outpost reports a ship that cannot be there; carry Bajoran refugees past a Cardassian blockade; a Raknal V settlers' feud about to become a war; an android found in a dead colony.

## 2344–2363 (The Cardassian Wars, the Enterprise-C)
- **Uniforms**: to the mid-2350s the *Enterprise-C* pattern: a maroon-shouldered tunic over a jumpsuit, division colour on the undershirt (red command, gold operations and security, blue sciences and medical), rank pips on the collar, the delta badge on the left breast doubling as a communicator. From the mid-2350s the transition to the one-piece jumpsuit in division colour with a black yoke, worn fleet-wide from 2364. Cardassians in ridged grey-black armour; Klingons in old-pattern baldric and armour; Bajoran resistance in patched civilian browns.
- **Ships**: Excelsior class the backbone; Ambassador class the explorers (*Enterprise-C* to 2344); Constellation class (*Stargazer* to 2355); Miranda and Oberth frigates and science ships; New Orleans frigates from 2355 (*Rutledge* O'Brien's ship); Nebula class from the early 2360s (*Phoenix* 2363); the Galaxy prototype 2357, *Yamato* 2361, *Enterprise-D* 2363. Klingons: K't'inga, Birds-of-Prey, K'Vort, early Vor'cha. Romulans: the old warbirds of the 2340s, then silence. Cardassians: Galor-class warships. Talarians: blocky militia warships. Tzenkethi: fast raiders and heavy marauders.
- **Stock people**: **border colonist** (shelter dug under the fields, an old phaser rifle by the door, distrusts Cardassian treaties); **Cardassian-front veteran** (field rations and lost friends, hates Cardassians and knows it); **Rutledge crewman** (sings old songs with his captain, proud of Setlik III); **Bajoran resistance fighter** (twelve years old and already a killer, a stolen rifle, a cell for a family); **comfort woman on Terok Nor** (silk and shame, her family fed below); **Cardassian camp overseer** (polished armour, quotas and numbers, contempt); **Klingon of the alliance years** (toasts the *Enterprise-C*, hates Romulans, wary of the House of Duras); **Talarian militiaman** (gloved hands, shouts his greetings, fights to the death); **Starfleet Tactical analyst** (reads the Cardassian front like a chessboard, never sleeps); **Academy cadet of the 2350s** (Riker's and La Forge's year: San Francisco, the Academy marathon, Boothby's gardens).
- **Places and prices**: Federation citizens use no money; latinum rules the frontier and Bajor. On Terok Nor a drink at the Promenade bar costs Cardassians 2 slips and Bajorans more, a ration chit on the black market 1 slip, papers to leave Bajor 10 strips; on the Cardassian front a freighter berth in convoy 20 slips a day; a Talarian border pilot 1 strip a day. Bajoran camps: Gallitep, Singha refugee camp, Kendra Valley. Front worlds: Setlik III, Dorvan V, Volan II, Minos Korva, Camor V. Klingon: Narendra III, Khitomer, Qo'noS. Starbases 24 and 32. Utopia Planitia's yards from 2357 building the Galaxy class.
- **Mission seeds**: escort a convoy through the Beloti minefields; answer a colony's distress call days late and find what the Cardassians left; carry a truce offer to a Galor-class gul who may fire; smuggle food to the Singha camp under Dukat's patrols; a Klingon outpost under cloaked Romulan attack asks for help, and the Klingon alliance depends on the answer; find who in the House of Duras talks to Romulans; recover Federation prisoners the Talarians or Tzenkethi list as dead; survey an unclaimed mineral system and meet a ship that will not answer hails.
- **What the powers are doing**: Federation: alliance with the Klingons (2344), war with Cardassia (2347–66), the Talarian (2356–58) and Tzenkethi (2360–62) wars, exploration slowed, the Galaxy class built for peace. Klingons: K'mpec's long reign, the alliance, Khitomer avenged on no one; the House of Duras rising. Romulans: behind the Neutral Zone, working in secret to break the Klingon alliance (from 2348). Cardassia: the Betreka war ended (2346-12), all its fleets turned on the Federation; Bajor at its most brutal under Dukat. Bajor: the Shakaar and other cells, Gallitep liberated (2357), Kendra Valley (2362). Ferengi: unknown to the Federation, prospecting the frontier in secret (Maxia 2355).

## 2367 (The Borg and Wolf 359)
- **Uniforms**: ships wear the two-piece tunic with black yoke (red command, gold operations, blue sciences), rank pips on the collar; admirals' maroon-trimmed jackets; Academy cadets in grey and red. Klingons in house armour and sashes; Romulans in quilted grey with shoulder pads; Cardassians in grey ridged armour.
- **Ships**: Galaxy (*Enterprise-D*), Nebula (*Phoenix*, *Sutherland*), Ambassador (*Excalibur*), Excelsior, Miranda, Constellation, Oberth, New Orleans, Cheyenne, Springfield; the fleet a third short after Wolf 359, every yard working three shifts; the Saber prototype flying. Klingon Birds-of-Prey, K't'inga cruisers, the first Vor'cha (*Bortas*); Romulan D'deridex warbirds and scouts; Cardassian Galor cruisers; Talarian warships; Ferengi Marauders.
- **Stock people**: **Wolf 359 survivor** (escape-pod scar or burn, flinches at a hail with no reply, will not talk about the *Saratoga*); **task-force engineer** (rushing a new hull, sleeping in the yard, quotes Shelby's deadline); **Starfleet Intelligence debriefer** (soft voice, endless questions about the Borg); **Klingon house retainer** (choosing between Gowron and Duras, counting debts); **Duras agent** (Romulan latinum in his purse, smiles too much in the First City); **Tal Shiar handler** (posing as a Vulcan, cool and patient); **Cardassian border gul** (correct and courteous, his outpost quietly rearmed); **Bajoran resistance fighter** (Dahkur hills, a rifle, no pity); **Terok Nor ore labourer** (thin, quiet, counting the days); **Talarian captain** (patriarchal, proud, wants his son back).
- **Places and prices**: Earth Station McKinley and Utopia Planitia crowded with hulls; Starbase 324 and the Wolf 359 graveyard under guard; Qo'noS's First City tense with duels; the frozen Cardassian border's colonies asking for garrisons. Repair crews and ship parts short: a phaser coil or a shuttle refit costs twice the usual and a month's wait.
- **Mission seeds and the powers**: the Federation rebuilds and fears the Borg's return; survivors and families need finding; the Klingons pick a chancellor (K'mpec's murder, Duras, Gowron) and Romulan agents work both sides; the Romulans test the alliance (Selok, Krios, the Satie hunt); the Cardassians rearm under the truce and Maxwell breaks it; Bajor's resistance grinds on, refugees reach the Valo camps.

## 2368–2369 (The Klingon civil war, the Cardassian border)
- **Uniforms**: as 2367 on ships; from spring 2369 the station jumpsuit (black body, grey shoulders, coloured turtleneck) appears at new postings. Bajoran resistance in quilted jackets and earrings, the Militia in rust uniforms from April 2369.
- **Ships**: the fleet back to strength: Galaxy, Nebula, Ambassador, Excelsior, Miranda, Oberth, Akira and Saber prototypes, Steamrunner prototype (2368), the first Danube-class runabouts (2368). Klingon Vor'cha, K't'inga and Birds-of-Prey, a fleet rebuilt after the civil war; Duras ships gone renegade; Romulan warbirds and a science ship with an interphase cloak; Cardassian Galor cruisers and Hideki patrol ships; old Bajoran raiders; Ferengi Marauders and freighters.
- **Stock people**: **Gowron loyalist captain** (Bird-of-Prey, a new seat or new lands, boastful); **Duras renegade** (exile with a ship for hire, hates Worf's house); **Romulan unificationist** (whispers Vulcan philosophy in a cellar; Tal Shiar on her trail); **Tal Shiar officer** (Sela's people, sure of victory, never in the open); **Bajoran refugee** (Valo camp coat, a blanket of Federation make, anger at all outsiders); **Cardassian liaison** (pleasant, working Starfleet admirals against Bajoran rebels); **Starfleet cadet** (Academy grey and red, eager, the Nova Squadron scandal on every tongue); **Ferengi arms dealer** (sells old Vulcan or Klingon hulls, holds court in a piano bar).
- **Places and prices**: Starbase 234 (Shanthi's command); Qo'noS after the war, Duras lands handed out; Romulus's underground; the Valo system's camps; Galorndon Core, smugglers' meeting ground; Terok Nor until April 2369, then a gutted station. In the camps a blanket costs a day's work and a ration card is worth a rifle; on Romulus Vulcan texts are treason.
- **Mission seeds and the powers**: the Klingon civil war and the blockade (Jan 2368); hunting Duras loyalists and the sisters; the reunification underground and Spock on Romulus; Sela's next plot; the Cardassian border talks, the Solarion IV raid and Orta; Bajoran raids and the Cardassian withdrawal (Feb–Apr 2369); the Federation's offer to Bajor; Lemec's fleet on the border (May 2369).

## 2380–2384 (The Lower Decks years)
- **Uniforms**: from 2380 the black jacket with the department colour across the whole upper jacket (red command, gold operations, engineering and security, blue sciences and medical), black shoulders trimmed white, grey undershirt; flag officers in grey. Civilians in plain Federation tunics; Orions in jewellery and leathers.
- **Ships**: California-class support ships (*Cerritos*, *Merced*, *Rubidoux*, *Solvang*, *Carlsbad*, *Quito*) do second contact; Sovereign *Enterprise-E* under Worf from 2381, Luna-class *Titan* under Riker, Intrepid, Nova, Akira, Steamrunner, Galaxy and Excelsior on the lines; Odyssey-class *Verity* leads the Romulan relocation from 2381; Wallenberg transports pile up at Utopia Planitia from 2382; the Protostar prototype (2382) and the automated Texas class (2381, scrapped). Pakled clumpships, Klingon Birds-of-Prey and Vor'chas, D'deridex and Valdore warbirds, Orion corsairs.
- **Stock people**: **Lower-decks ensign** (bunk in a corridor, double shift, knows more than the bridge thinks); **California-class captain** (proud, overworked, wants her ship taken seriously); **Pakled raider** (slow speech, stolen guns, wants to be strong); **Romulan relocation official** (Senate seal, elites first, hides the real projections); **Relocation specialist** (Starfleet, tired, keeps lists of names and treats every refugee the same); **Orion pirate** (green, jewelled, charming, an exit plan); **Daystrom engineer** (proud of the A500s, uneasy about them); **Tal Shiar liaison** (polite, notes everything, open secret); **Border-world councillor** (angry that Romulans get the ships and her colony does not).
- **Places and prices**: Douglas Station and Starbase 25 for the fleet; Starbase 80 for the disgraced; Deep Space 9 under Colonel Kira; Vashti and Torrassa for Romulan refugees; Utopia Planitia, three shifts, synths on every gantry; Orion space and the Neutral Zone for smugglers. Prices as the general table; passage on a relocation transport is free, a forged Romulan exit permit 10 strips.
- **What the powers are doing**: the Federation spends its yards on the Romulan rescue while member worlds grumble; Starfleet chases Pakleds and Nova One and does second contact; the Romulans split between Tal'Aura's empire and Donatra's Imperial Romulan State, then join the Typhon Pact (2382) and hide the true size of the coming supernova; the Klingons rebuild under Martok; Cardassia governs itself and rebuilds; Ferenginar applies to join the Federation (2381); the quantum fissures open (2382).
- **Mission seeds**: second contact with a world whose first contact went oddly; a Pakled ship with a stolen Starfleet weapon; a relocation convoy whose Romulan escort has orders of its own; a refugee who knows the real projections; a synth that does not do as programmed; a fissure leaking another universe's ship; an Orion family wedding.

## 2385–2387 (The Mars attack and the Romulan supernova)
- **Uniforms**: from 2385 the charcoal jacket with a coloured shoulder band and grey undershirt; flag officers in charcoal with gold; Starfleet cadets in red-and-grey. Romulan refugees in worn robes and borrowed coats; Fenris Rangers in long coats.
- **Ships**: the rescue armada is gone; Starfleet flies what survived Mars, Sovereign, Luna, Intrepid, Nova, Akira and the old Excelsiors and Mirandas; Odyssey cruisers; the Protostar-class *Prodigy* (2385) and *Voyager-A*. Romulan warbirds and Tal Shiar intel ships, the Mining Guild's huge *Narada*, refugee freighters of every make; Klingon fleets back at full strength.
- **Stock people**: **Romulan refugee** (one bag, quiet fury, remembers the promise); **Zhat Vash agent** (any face, Romulan beneath, sworn to kill every synthetic); **Mars survivor** (burn scars, lost a family in the yards, hates synths); **Fenris Ranger** (long coat, old pistol, works alone); **Starfleet officer, 2385** (grounded, defensive, ordered to protect citizens and nothing more); **Daystrom researcher** (theory only, nervous about what they used to build); **Klingon raider captain** (taking abandoned Romulan systems); **Qowat Milat sister** (absolute candour, a sword, takes up lost causes).
- **Places and prices**: Mars, burning and evacuated; Earth crowded with Martian refugees; Vashti and the Romulan resettlement worlds abandoned to gangs; Freecloud selling anything; Château Picard at La Barre; Rator III, where the Romulan government regroups after 2387. Latinum rules on the frontier: passage off a Romulan world before the supernova costs 5 bars and rising; a Borg cortical node 5 bars; a pilot who flies refugees without papers 2 strips a day.
- **What the powers are doing**: the Federation turns inward after Mars, bans synthetics, cancels the rescue and suspends exploration; Starfleet guards its own; the Romulan Senate saves its elites while the Tal Shiar and the Zhat Vash keep their own counsel; the Klingons, restored, press into the Neutral Zone; the Fenris Rangers police what nobody else will; in 2387 Hobus destroys Romulus and Remus and the Romulans scatter.
- **Mission seeds**: a synth hidden from the ban; a Romulan ship begging for evacuation after the Federation said no; a Mars survivor hunting a Daystrom engineer; a Zhat Vash agent inside a Starfleet office; a refugee convoy chased by Klingon raiders; the last weeks before the supernova, with the Senate lying; a Romulan miner who swears revenge.


===== FILE: universe_generator_2399-2414.md =====
# Generator — Star Trek: Picard's last years and the Online era, 2399–2414
type: dossier | src: canon | last: s0000 | tags: generator, uniforms, ships, npcs, prices, mission-seeds
one-line: era sections for 2399–2414: Picard's last years, after Frontier Day, the Klingon war, the Iconian War and after

## 2399–2401 (Picard's last years)
- **Uniforms**: from 2399 a black jacket with coloured shoulder yoke (red command, gold operations, blue sciences) and grey undershirt; admirals in grey. Civilians in long coats, knitwear and frontier leather.
- **Ships**: Odyssey, Inquiry and Ross classes in the fleet; the Neo-Constitution *Titan-A*; Frontier Day's armada of every class, all linked by Fleet Formation. Freighters and Romulan refugee ships everywhere on the frontier; names as above.
- **Stock people**: **Fenris Ranger** (long coat, old pistol, works alone, distrusts Starfleet); **Romulan refugee** (worn clothes, quiet anger at the Federation's broken promise); **ex-B** (Borg scars where implants were cut out, flinches at green light); **synth** (looks human, a hint of gold in the eyes, too curious); **Zhat Vash agent** (Romulan, any disguise, sworn to kill all synthetic life); **Changeling infiltrator** (any face; slips once at a blood test or a memory).
- **Places**: Freecloud-style independent worlds sell anything; prices there run in latinum, 1 strip for a ride, 5 bars for a Borg cortical node.

## 2402–2404 (After Frontier Day)
- **Uniforms**: Starfleet keeps the 2401 pattern: black jacket with coloured shoulder yoke (red command, gold operations, blue sciences), grey undershirt; admirals in grey. KDF in black leather and metal plate with house sashes; Romulans in grey and green with padded shoulders.
- **Ships**: the rebuilt fleet: Odyssey, Sovereign, Inquiry, Ross and Vesta classes in the line; the *Enterprise-G* (Neo-Constitution) the flagship; modular refits from 2402. KDF: new Negh'Var battleships, Vor'cha and K't'inga cruisers, B'rel and K'Vort birds-of-prey. Romulans: D'deridex and Valdore-type warbirds. Gorn: heavy, slow cruisers; Nausicaan raiders in Gorn pay.
- **Stock people**: **Fleet refit engineer** (sleeves rolled, coffee, cursing the Fleet Formation code she is tearing out); **Frontier Day survivor** (a young officer who lost hours of memory and will not talk about it); **Martok loyalist** (scarred veteran, drinks to the old general, distrusts the Council's hawks); **J'mpok's man** (young, ambitious, contemptuous of the Federation, eager for the Gorn war); **Romulan colonist** (worn coat, proud, unsure which praetor to fear); **Taris loyalist officer** (stiff, watching the door); **Sela's exile** (pale from years beyond the frontier, utterly loyal to her); **Nausicaan hireling** (masked, tusked, paid by the Gorn per kill).
- **Places and prices**: Deep Space K-7 for talks and shore leave on the Klingon border; Nova Roma for Romulan envoys; Ogat and the Gorn border for war. Prices as 2399–2401; Romulan border worlds pay in latinum, a strip for a berth, a bar for passage to a Free State colony.
- **Mission seeds**: escort a relief convoy into the Free State; guard the K-7 talks; recover a freighter caught between Klingon and Gorn ships; find out which Romulan captain answers to Taris and which to Velal; carry Worf's message to Martok; a Klingon officer who swears an ally is not who he seems.
- **The powers**: Federation rebuilding and cautious (Chekov, then Okeg); Klingons at war with the Gorn, Martok holding back and J'mpok pushing; Romulans in civil war (2402-12 to 2403-11), then calm under Sela; the Gorn bleeding, their court quietly replaced; the Orions courting the hawks.

## 2405–2406 (The Accords Broken)
- **Uniforms**: Starfleet as above, with personal shield generators on the belt of ground teams from 2406-03; field armour and helmets on the fronts. KDF war armour and house banners on every ship.
- **Ships**: Starfleet launches Odyssey-class cruisers and Vesta-class explorers for the front; the *Enterprise-G* flagship of the Beta Quadrant fleets; the *Belfast* on convoy duty. KDF fleets numbered (Fifth under Klag, Seventh under D'ald); Orion corsairs; Nausicaan raiders sworn to the Empire; Gorn ships under Klingon banners from 2406-11.
- **Stock people**: **Starfleet convoy captain** (tired, polite, counting torpedoes); **Hromi colonist** (refuses to leave the farm his grandmother built); **Klingon boarding party leader** (offers surrender once, then fights); **Orion corsair** (green, bejewelled, plundering in J'mpok's name); **sworn Nausicaan** (newly made a KDF warrior and touchy about it); **Gorn militia fighter** (huge, slow to speak, defending his hatchery); **Starfleet Intelligence screener** (blood kits and suspicion, hunting Undine); **Federation councillor** (sure the Undine are a Klingon excuse).
- **Places and prices**: Earth Spacedock for briefings; Deep Space K-7 for the Klingon front; Korvat and the Hromi colonies under raid; Gornar under blockade. Wartime prices on the border double; a seat on a refugee freighter out of Hromi: 2 strips; Klingon war-trophy disruptor: 2 strips.
- **Mission seeds**: hold Korvat while the colonists dig in; break a Klingon raid on a Hromi relay; get an envoy through to Qo'noS; smuggle Gorn refugees out of the blockade; find the Undine in a starship's crew before the next battle; recover the *Lindberg*'s fugitive captain.
- **The powers**: the Klingons fight the Gorn to the fall of Gornar (2406-08) and the Federation on every border; the Federation holds and wins early; Sela keeps the Romulans neutral and watchful; the Undine slip among all three.

## 2407–2409 (The Long War)
- **Uniforms**: as 2405–2406; fast-promoted young captains from 2408-12; the war's ribbons on dress uniforms.
- **Ships**: the *Enterprise-G* under Seven, then Shon (2408-12); Odyssey, Sovereign, Vesta and Inquiry in the line; KDF battleships, raptors and carriers; Gorn fleets beside them; Romulan warbirds holding the Free State's Klingon border.
- **Stock people**: **fast-track captain** (twenty-eight, four pips, leads her own away teams); **Archanis veteran** (two years on the line, hates the word stalemate); **Cestus III colonist** (Pike City ball cap, will not evacuate); **House of Martok warrior** (fights the Gorn and the Undine, will not fire on Starfleet); **Duras retainer** (proud, old grudges, J'mpok's man); **Tal Shiar agent** (polite, everywhere since Sela's crowning); **Reman guard** (pale, fanged, loyal only to Obisek); **Starbase 236 investigator** (sworn to silence about what they found).
- **Places and prices**: Archanis IV under siege; Cestus III and Pike City; Nova Roma at Sela's crowning; Earth Spacedock. Black-market medical supplies on the front: 5 strips a crate.
- **Mission seeds**: relieve an Archanis outpost; evacuate Cestus III's young; carry a Federation envoy to Empress Sela's crowning; find why Starbase 236 went silent; screen a flagship's crew for Undine; escort Gorn defectors to the Federation.
- **The powers**: long fronts at Archanis, Hromi and Cestus III; J'mpok refuses all talks; Sela rules as Empress (2408-05-13); the Undine deep inside the Federation; the Borg stirring again (2408-09).

## 2409 (Vega and the Klingon war)
- **Uniforms**: Starfleet in the 2400s pattern: black jacket with department colour across the shoulders (red command, gold operations, blue sciences), grey undershirt, admirals in grey. KDF in plate armour with house baldrics. Republic Romulans in dark grey with green panels; Free State officers in grey with heavy shoulders; Tal Shiar in black and grey with high collars.
- **Ships**: Starfleet's line of Odyssey, Sovereign, Vesta and Inquiry classes, the *Enterprise-G* (Neo-Constitution) under Shon, old Mirandas and Centaurs on rear-echelon duty filled with new graduates; Klingon Negh'Var, Vor'cha, K't'inga and Bird-of-Prey, Gorn and Orion auxiliaries; Free State D'deridex and Valdore warbirds; the Republic's patched old warbirds and freighters; Borg cubes and spheres.
- **Stock people**: **Field-commissioned ensign** (took the bridge at Vega when the captain fell, still wears the stunned look, over-checks everything); **Vega evacuee** (lost the house and a cousin to the drones, lives in a Starfleet shelter, hates green light); **Republic refugee** (patched coat, an old disruptor, a farm or a mine lost to the Tal Shiar, fierce hope); **Reman militia fighter** (tall, grey, quiet, eyes hurt in daylight, loyal to Obisek); **Klingon border raider** (KDF warrior who thinks the war is the only honour left, says the Federation are cowards behind shields); **Orion privateer** (green-skinned, gold jewellery, sells to both sides); **Section 31 contact** (plain clothes, pleasant, knows your service record); **Tal Shiar interrogator** (black uniform, polite, takes notes as you scream).
- **Places and prices**: Drozana Station and Deep Space K-7 for neutral meetings: holodeck hour 2 strips, room 1 strip, freighter passage 3 bars; refugee camps on Dewa III where a tent and rations are free and a shuttle seat costs a favour.
- **Seeds and powers**: Starfleet clears Vega and patrols the Klingon fronts with half-trained crews; the Klingons raid from Archanis to K-7 and B'vat builds his doomsday device; the Tal Shiar and the Elachi burn outlying colonies; D'Tan gathers refugees and claims Dewa III; the Borg probe Sibiran; Undine agents hide in Starfleet. Seeds: a convoy stranded in Pi Canis; a defector with war plans on a trading station; a Tal Shiar listening post in the Bomari system; a Republic warbird asks for escort to Dewa.

## 2409–2410 (New Romulus)
- **Uniforms**: as above; Dyson Joint Command officers wear their own power's uniform with a grey DJC shoulder flash.
- **Ships**: as above, plus Republic Mogai and new-built warbirds and the *RRW Lleiset*; Breen Sarr Theln and Chel Grett ships under Thot Trel; Voth citadels, fighters and battle cruisers; Undine bioships; *USS Dyson* and *IKS Bortasqu'*.
- **Stock people**: **DJC scientist** (sunburned by a sun that never sets, talks too fast about Omega particles); **Voth enforcer** (tall reptilian in layered armour, calls you a mammal like an insult); **Breen dissident** (refrigeration suit, gestures more than speaks, hates Trel); **Deferi freed labourer** (gentle, grey-lipped, shaking, wants to go home); **True Way agent** (Cardassian, civilian clothes, a hidden Dominion disruptor, believes Cardassia was betrayed); **ex-Tal Shiar defector** (Romulan, fears both sides, offers names for safety); **New Romulus builder** (dust on everything, proud, Reman and Romulan in the same crew).
- **Places and prices**: New Romulus's markets (Romulan ale 3 slips a glass, a stall 1 strip a week); the Solanae sphere's Allied zone (no money; DJC rations); Starbase 39-Sierra's concourse.
- **Seeds and powers**: the Republic hunts the Tal Shiar and builds its capital; Starfleet and the KDF work side by side in cold war; Kurland's DS9 fights the True Way and Laas's Jem'Hadar; the Breen loot Defera; the gateways open to the Delta Quadrant; the Undine mass in the Jenolan sphere. Seeds: free a Deferi camp; escort envoys to Khitomer; find a Tal Shiar arena; map a corner of the Solanae sphere before the Voth do.

## 2410 (The Iconian War)
- **Uniforms**: as above; Alliance liaison officers wear a small Alliance badge (the three powers' emblems in a ring) on the breast.
- **Ships**: the Alliance's mixed fleets; Delta Alliance Talaxian, Kobali and Turei ships with Starfleet's *Voyager*, *Rhode Island* and Delta Recruitment ships; Delta Flight's fast escorts under Tom Paris's *USS Mercury*; Vaadwaur underspace raiders; Herald Mir fighters, Baltim raiders, Quas cruisers, Vonph battleships, Iaidon dreadnoughts and the Herald command ship; the Krenim timeship *KIS Annorax*.
- **Stock people**: **Talaxian quartermaster** (spotted, chatty, can find anything, cooks for the crew); **Kobali reborn** (pale ridged face that still looks a little like someone else); **Vaadwaur prisoner** (tall, cold, quotes the old empire, waits); **House Pegh agent** (Klingon spy in civilian leathers, laughs at honour in private); **Herald Thrall** (armoured, faceless, a gateway opening behind you); **Krenim technician** (pale and exact, speaks of timelines like weather); **war widow at Spacedock** (black armband, still on shift).
- **Places and prices**: Drozana Station's black market (Krenim relics 10 bars and up); Kyana research station (closed to all but the resistance); Earth Spacedock (half its docks burned from October).
- **Seeds and powers**: Tuvok's Delta Alliance breaks the Vaadwaur; Sela escapes and comes back with a bargain; Herald gateways open anywhere without warning; the Alliance's three powers share command under Kagran's resistance; the Krenim and Section 31 build a weapon of time. Seeds: hold a shipyard while a gateway opens; recover the Sword of Kahless; carry a message to the Iconian conclave's edge at Kyana; evacuate a colony before the Heralds come.

## 2411 (The Long Morning)
- **Uniforms**: Starfleet's black-jacket uniform with coloured yoke (red command, gold operations, blue sciences) as from 2399; temporal agents of the 2260s in their own gold, blue and red tunics; TDI agents in grey and white with a silver hourglass. Lukari in sand and teal.
- **Ships**: the post-Sol rebuild: Odyssey, Sovereign, Vesta, Inquiry, Ross classes; 23rd-century Constitution and Crossfield ships flown by the temporal agents; 29th-century Wells and Relativity timeships; the first Gorn-built Lukari explorers (*LSS Concordium*); Krenim timeships idled under the Accords.
- **Stock people**: **Temporal agent of the 2260s** (crisp old-style tunic, astonished at replicators, alive by a rescue from the moment of death); **TDI handler** (grey uniform, knows how you die, will not say); **Lukari engineer** (scaled brow band, three questions at a time, delighted by everything); **Na'kuhl refugee** (grey, ridged, cold-world coat, bitter at the Tholians); **Sol salvage chief** (scorched coveralls, counts wrecks from the Iconian War); **Terran raider** (black and gold, a knife in the boot, salute fist to chest); **Krenim envoy** (violet collar, measures every word for its consequences).
- **Places and prices**: DS9 again the Bajor-sector hub, every berth full; Earth Spacedock patched and busy; Lukari moon cities trade amber tea and cold-sea fish; Federation space moneyless, latinum on the frontier as before.
- **Mission seeds and the powers**: the Alliance rebuilds Sol and resettles the war's refugees; J'mpok's Empire squabbles over Iconian sites; Romulan Republic resettles on New Romulus; a timeship appears with a warning from three centuries ahead; a Tholian theft in the Lukari system; Terran raiders through the Badlands; a 2260s officer who should be dead asks to see his grandchildren's graves.

## 2411–2412 (The Protomatter Frontier)
- **Uniforms**: as 2411; Klingon armour of the KDF; Jem'Hadar grey armour, now beside Alliance troops; Tzenkethi plate harnesses with rank-bars on the face.
- **Ships**: Alliance battle squadrons on the Tzenkethi front; Tzenkethi Tzen-tar and Har-tal warships and protomatter battlestations; Jem'Hadar attack ships and battle cruisers flying with the Alliance from February 2412; Hur'q swarmers and hive-ships.
- **Stock people**: **Kentari militia officer** (survivor of the sterilised moon, quiet fury); **Tzenkethi defector** (colour-shifting skin gone dull with shame, perfect courtesy); **Jem'Hadar First** (still, grey, white tube at the neck, learning Odo's new rules); **protomatter specialist** (hollow-eyed, knows what one warhead does to a world); **Martok loyalist** (one-eyed tattoo of devotion, toasts the general's return); **Bajoran militia gunner** (on the platforms between Bajor and the wormhole); **Vorta liaison** (gracious, sincerely worried about the Hur'q).
- **Places and prices**: front-line starbases full of refugees from sterilised worlds; Dranuur's new colony on its beaches; the Briar Patch where nothing is what it seems; Dominion space open to Alliance captains under Odo's safe-conduct from December 2411.
- **Mission seeds and the powers**: the Tzenkethi strike worlds that hold protomatter science; the Lukari and Kentari ask protection; a secret prison in the Briar Patch; a Tzenkethi officer wants asylum; the Hur'q wake in the Gamma Quadrant and the Founders hide what they took; the Dominion asks the Alliance's help for the first time.

## 2412 (The House of Mo'Kai)
- **Uniforms**: KDF armour; Mo'Kai warriors in 2250s Klingon plate of black and bronze, shaved heads, many-ridged brows; Starfleet as above; monks of Boreth in robes.
- **Ships**: 2250s Klingon Sarcophagus ships, Bird-of-Prey and D7 kin from J'Ula's fleet; KDF Vor'cha, Negh'Var and Bortasqu' classes; Starfleet stays outside Klingon home space, supplying Martok.
- **Stock people**: **Mo'Kai zealot** (T'Kuvma's light in the eyes, archaic Klingon, hates the Federation); **J'mpok loyalist** (armour of a great house, bribes and threats); **Martok's warrior** (laughs at death, drinks to the general); **Boreth monk** (patient, knows more about time than he says); **Rura Penthe escapee** (frostbitten, freed by J'Ula, owes her a life); **Starfleet liaison on Qo'noS** (careful, in civilian dress); **Excalbian** (rock-skinned, curious, a judge).
- **Places and prices**: Qo'noS divided house by house; the First City under J'mpok's guard; Boreth's monastery; Rura Penthe broken open; Klingon prices in latinum and favours.
- **Mission seeds and the powers**: a lost ship of 2257 at Pahvo; a mycelial weapon aimed at Andoria; spore-life in a station's ducts; a house asks the Alliance to choose a side; J'mpok's Emperor-decree; a clone at Boreth.

## 2412–2414 (Mirrors and Vortices)
- **Uniforms**: Starfleet as above; Terran black and gold, leather and sashes; Marshal Janeway's Borg-armoured troops; Aetherians in shimmering, shell-like suits; Chimeran-corrupted crews with spreading growths.
- **Ships**: Terran warships of black and gold; the mirror Terok Nor; the Other (the mirror V'ger), merged with the Emperor; Borg Kingdom cubes and the fluidic-space unicomplex; Aetherian shell-ships; the *Enterprise-G* at Earth.
- **Stock people**: **Terran defector** (black and gold torn of its insignia, trusts no one); **Andorian rebel of the mirror universe** (blue, scarred, laughs at Terrans); **Borg Kingdom drone** (crowned command node, speaks for the King); **Aetherian envoy** (pale, iridescent, musical, never answers the question asked); **vortex surveyor** (sleepless, charts tears in reality); **Tholian negotiator** (crystalline, punctual, blames the Alliance for every vortex); **Chimeran-touched crewman** (fever, whispers, a growth at the neck); **TDI observer** (worried about everything).
- **Places and prices**: the Badlands crossing under guard; Jupiter Station cleared of drones; Earth after the Battle of Earth (orbital wreckage of the Other); the Na'kuhl system's dead sun; the MIDAS Array.
- **Mission seeds and the powers**: a Terran admiral asks asylum; a prisoner in the Bird Cage; drones in Jupiter Station; a reality vortex where a ship returns as a stranger; the Tholians demand all time travel cease; a parallel universe calls for help; an ally with hidden aims; a psionic beacon calling corrupted things.

