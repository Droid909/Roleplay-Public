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
