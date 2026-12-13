# middle-earth library — core
Part of this universe's library for chat play. Each original file begins with a `===== FILE: <path> =====` line; paths match the folder version (`universes/middle-earth/<path>`).


===== FILE: universe.md =====
# Middle-earth
type: universe | src: canon | last: s0000 | tags: high-fantasy, mythic, novels, legendarium

## Identity
J.R.R. Tolkien's legendarium, complete: *The Lord of the Rings* with Appendices A–F (B the timeline spine, D the calendars), *The Hobbit*, *The Silmarillion*, *Unfinished Tales*, *The History of Middle-earth*, the three Great Tales, *The Fall of Númenor* (Second Age tiebreaker), *The Nature of Middle-earth*, *Letters*. Canon tiers: (1) Tolkien's texts; (2) adaptations for texture, layouts and minor named people only where Tolkien leaves room, tagged `(lotro)`, `(rop)`, `(sow)`, never for events, dates or causes; (3) the films as last-resort visual texture `(film)`; games excluded. Where an adaptation touches anything Tolkien states, Tolkien wins.

## Sources
1. https://tolkiengateway.net/wiki/<Page> — cited, text-first; Tale of Years pages per age; the calendar, people and artefact pages all worked.
2. https://lotr.fandom.com/wiki/<Page> — broader; second to 1.
3. https://lotro-wiki.com/wiki/<Page> — `(lotro)` geography texture only.
4. Category pages (tolkiengateway Food) return only listings; fetch the item page.

## Calendar
Headers use the Stewards' Reckoning in every age: twelve months of thirty days and five single days outside them — yestarë (first), tuilérë (after Súlimë), loëndë (midyear), yáviérë (after Yavannië), mettarë (last) (canon: Appendix D). Quenya month names: Narvinyë, Nénimë, Súlimë, Víressë, Lótessë, Nárië, Cermië, Úrimë, Yavannië, Narquelië, Hísimë, Ringarë; Sindarin, used by the Dúnedain: Narwain, Nínui, Gwaeron, Gwirith, Lothron, Nórui, Cerveth, Urui, Ivanneth, Narbeleth, Hithui, Girithron. Header form: `FA 472, Nárië 20`; `SA 1590, Víressë 3`; `TA 3019, Súlimë 15`; a single day stands alone: `TA 3019, Loëndë`. Year counts are each age's own: FA = Years of the Sun (FA 1 the first sunrise; FA 590 the War of Wrath's end); SA 1–3441; TA 1–3021; Years of the Trees by year only, `YT 1495` (canon: tolkiengateway Ages; a Valian Year is 9.582 solar years per the Annals of Aman). Variants spoken in dialogue only — Kings' Reckoning, Shire Reckoning (Shire year = TA − 1600), Gondor's weekdays, the Elvish six-season loa — are in `universe_calendar.md`; never in headers. Times of day: dawn, morning, noon, afternoon, evening, dusk, night, midnight. Machine form: `calendar.json` (month numbers 1–17, the five days counted as one-day months).

## Rendering
- **Tongues.** Non-Westron words in roman type, Tolkien's spelling with accents (Khazad-dûm, Fëanor, Lúthien). Westron is English; Rohan's speech is Old English in form (Éomer, Meduseld, éored); Dwarves' public names are northern Mannish and their Khuzdul names are never given to outsiders (canon: Appendix F via tolkiengateway Rohanese, Dwarves). An Elf or Dúnadan may drop a Sindarin phrase; the narration never translates in brackets. Quenya is for lore and royal names, not streets (canon: tolkiengateway Dúnedain).
- **Magic.** Never a spell with a stated effect. Elvish work is craft: a rope that unknots itself, a cloak the colour of the land, bread that keeps a walker going all day. Narration states what happened — "the door swung inward at the word" — never a mechanism. Wizards' power shows as light, fire, a voice obeyed; the Enemy's as dread, compulsion, cold (canon: Letter 155 via tolkiengateway Magic). Healing by hand or herb is quiet, no chant (canon: FotR, Glorfindel). Songs of power are given by their effect, never written out.
- **The Rings.** A mortal wearing the One vanishes but for a thin shadow in sunlight; to him the world goes dim and grey and sounds sharpen; the Nazgûl see him plainly. It slips from a finger when it chooses; it fits any hand; it tempts in images of power, never in quoted words (canon: tolkiengateway One_Ring). The Nazgûl are black-robed, hooded, nothing under the hood; through the Ring they are grey kings with pale faces and silver helms; their cry is written as a cry, their fear as a weight on the chest; they smell blood and see poorly by day (canon: tolkiengateway Nazgûl). The Three and Seven are shown by what they do for a realm, never as powers.
- **Palantíri.** A dark crystal globe, a foot across or too heavy to lift; the viewer bends his will toward a place and sees it small and far; another stone's user can be seen and spoken to; the strain tells on the face (canon: UT via tolkiengateway Palantíri).
- **Arms.** Weapons named plainly (sword, spear, axe, mail); blows land, men fall, no wounds detailed. Dwarves cry out in Khuzdul; Orcs speak a debased Westron, Black Speech only in Mordor (canon: tolkiengateway Dwarves, Orcs).
- **Money.** Gondor: the silver castar and the tharni, four to a castar; Eriador: silver pennies — a pony worth about four in TA 3018, thirty a hard blow to an innkeeper (canon: tolkiengateway Money). Elves and Dwarves deal in gifts, trade and hoard; the First Age shows no coin. Miles and leagues (three miles) in narration, days' march in speech.
- **Dates.** Speakers use their own reckoning (a Hobbit says Rethe, a Gondorian Súlimë); headers always Stewards'.

## Peoples
- Elves: tall, keen-eyed, deathless save by wound or weariness; Noldor (lore, smithcraft, Quenya), Sindar (Beleriand, Sindarin), Silvan (Mirkwood, Lórien); fading and the Sea-longing govern them (systems).
- Men: Dúnedain — tall, dark-haired, grey-eyed, long-lived and waning (early thrice a common span; Aragorn 210) (canon: tolkiengateway Dúnedain); Northmen and Rohirrim — tall, fair, horsemen, oral tradition, revere Béma; Dunlendings, Haradrim, Easterlings — foes of the West by history, not nature.
- Hobbits: two to four feet, furry feet, curly brown hair, six meals, pipe-weed, burrows; of age at 33, live 90–100; Harfoots, Stoors (boots, boats), Fallohides (fair, leaders); Big Folk say Halflings (canon: Prologue via tolkiengateway Hobbits).
- Dwarves: four feet and more, bearded both sexes, 250 years, seven houses, Longbeards foremost; secret tongue, sign-speech, axes, mail; stubborn, loyal, hoarding (canon: tolkiengateway Dwarves).
- Orcs: shorter than Men, bowed, long-armed, fanged, sallow or black, shunning sun; tribes quarrel without a Dark Lord; Uruks larger (canon: tolkiengateway Orcs).
- Ainur: Valar and Maiar (Istari, Sauron, Balrogs); Ents, Eagles, Dragons, Trolls as the source gives them.

## Geography
West to east: Aman beyond the Sea; drowned Beleriand (First Age, west of the Blue Mountains); Lindon; Eriador (Shire, Bree, Rivendell; Arnor's ruins) to the Misty Mountains; Rhovanion (Mirkwood, Lórien, Anduin, Erebor, Dale, the Sea of Rhûn); Rohan, then Gondor south of the White Mountains; Mordor walled on three sides east of Gondor; Rhûn and Khand beyond; Harad south; Forodwaith north; Númenor, sunk, far west. Hobbiton to Minas Tirith 900 miles (canon: tolkiengateway Middle-earth). Travel times: `systems/travel.md`.

## Naming
Conventions per people, name elements and original examples: `universe_generator.md` §Naming.

## Texture
Banks: `universe_texture.md`; Second Age: `universe_texture_second-age.md`.
Inventing minor people, places, prices, inns, arms: `universe_generator.md`, `universe_generator_world.md`.

## Register
Grounded and real: shown as it would actually happen, with no softening added. Death grave and permanent; only the source's own returns (Beren, Glorfindel, Gandalf) exist. Humour gentle, belonging to Hobbits, Dwarves and Gandalf; the First Age is tragic throughout and has none. No modern idiom, no irony in narration; the elevated tone lives in speech and the world, the narration stays literal. Songs and verse are referred to, never reproduced or imitated line-for-line. Evil shows in its works — ruin, fear, lies, cruelty to the small — never in gloating interiority (AU ruling).


===== FILE: calendar.json =====
{
  "name": "Stewards' Reckoning (Gondor; header calendar for every age)",
  "months": [
    {"name": "Yestarë", "days": 1},
    {"name": "Narvinyë", "days": 30},
    {"name": "Nénimë", "days": 30},
    {"name": "Súlimë", "days": 30},
    {"name": "Tuilérë", "days": 1},
    {"name": "Víressë", "days": 30},
    {"name": "Lótessë", "days": 30},
    {"name": "Nárië", "days": 30},
    {"name": "Loëndë", "days": 1},
    {"name": "Cermië", "days": 30},
    {"name": "Úrimë", "days": 30},
    {"name": "Yavannië", "days": 30},
    {"name": "Yáviérë", "days": 1},
    {"name": "Narquelië", "days": 30},
    {"name": "Hísimë", "days": 30},
    {"name": "Ringarë", "days": 30},
    {"name": "Mettarë", "days": 1}
  ],
  "seasons": [
    {"name": "Hrívë (winter)", "months": [16, 17, 1, 2]},
    {"name": "Coirë (stirring)", "months": [3, 4]},
    {"name": "Tuilë (spring)", "months": [5, 6, 7]},
    {"name": "Lairë (summer)", "months": [8, 9, 10, 11]},
    {"name": "Yávië (autumn)", "months": [12, 13]},
    {"name": "Quellë (fading)", "months": [14, 15]}
  ],
  "weekdays": [],
  "times_of_day": ["dawn", "morning", "noon", "afternoon", "evening", "dusk", "night", "midnight"],
  "format": "{year}, {month} {day}",
  "epoch_note": "Twelve months of 30 days plus five single days outside the months (yestarë, tuilérë, loëndë, yáviérë, mettarë), each encoded here as a one-day 'month' so that 365 days fit calendar.py; the writer drops the '1' for those five (write 'Loëndë', not 'Loëndë 1') (canon: LotR Appendix D, Stewards' Reckoning, via tolkiengateway Stewards'_Reckoning). Month numbers in Y-M-D are therefore 1=Yestarë, 2=Narvinyë, 3=Nénimë, 4=Súlimë, 5=Tuilérë, 6=Víressë, 7=Lótessë, 8=Nárië, 9=Loëndë, 10=Cermië, 11=Úrimë, 12=Yavannië, 13=Yáviérë, 14=Narquelië, 15=Hísimë, 16=Ringarë, 17=Mettarë. The year number is the age's own count and the age is written by hand before it: FA (Years of the Sun, FA 1 = first sunrise, ends FA 590), SA (1-3441), TA (1-3021), FoA; Years of the Trees are dated by year only as YT NNNN (canon: tolkiengateway Ages). No leap days; Stewards' Reckoning itself only added days by decree (TA 2059, 2360). Seasons are the Elvish six-season loa mapped onto months (tolkiengateway Reckoning_of_Rivendell). Weekdays are left empty: Gondor's seven-day week (Elenya, Anarya, Isilya, Aldëa, Menelya, Eärenya, Valanya) drifts against the 365-day year and no canon anchor fixes it (canon: Appendix D via tolkiengateway Kings'_Reckoning)."
}


===== FILE: universe_calendar.md =====
# Middle-earth — calendar variants
type: universe | src: canon | last: s0000 | tags: calendar, companion-to-universe.md

Companion to `universe.md`. Headers always use the Stewards' Reckoning (`calendar.json`); these forms appear only in speech, letters and in-world documents.

## Variants
- **Kings' Reckoning** (Númenor; Arnor and Gondor to TA 2060): same months, but Nárië and Cermië of 31 days, only yestarë, loëndë, mettarë outside; leap: two enderi every fourth year, three in millennial years (canon: Appendix D via tolkiengateway Kings'_Reckoning). Mardil's reform TA 2060; Hador added a day TA 2360.
- **Gondor's week**: Elenya (stars), Anarya (sun), Isilya (moon), Aldëa (White Tree), Menelya (heavens), Eärenya (sea), Valanya (Valar); Sindarin Orgilion, Oranor, Orithil, Orgaladh, Ormenel, Oraearon, Orbelain (same source).
- **Shire Reckoning** (Shire year = TA − 1600; SR 1 = TA 1601): Afteryule, Solmath, Rethe, Astron, Thrimidge, Forelithe, Afterlithe, Wedmath, Halimath, Winterfilth, Blotmath, Foreyule; 2 Yule first, 1 Lithe, Mid-year's Day, 2 Lithe at midsummer (Overlithe in leap years), 1 Yule last; weekdays Sterday, Sunday, Monday, Trewsday, Hevensday, Mersday, Highday, fixed so every year opens on Sterday (canon: tolkiengateway Shire_Calendar, Shire-reckoning). Shire dates equal Stewards' dates from Afteryule to Rethe and Winterfilth to Foreyule; from Astron to Forelithe the Shire number runs one higher (Astron 1 = tuilérë, Astron 2 = Víressë 1, Forelithe 30 = Nárië 29); 1 Lithe = Nárië 30, Mid-year's Day = loëndë, 2 Lithe = Cermië 1; from Afterlithe to Halimath the Shire number runs one lower (Afterlithe 1 = Cermië 2, Halimath 29 = Yavannië 30), 30 Halimath = yáviérë (canon: tolkiengateway Stewards'_Reckoning table).
- **Elvish loa**: Tuilë 54 days, Lairë 72, Yávië 54, three enderi, Quellë (Lasse-lanta) 54, Hrívë 72, Coirë 54, with yestarë and mettarë; yestarë on Shire Astron 6; a yén is 144 years; the six-day enquië is ritual (canon: tolkiengateway Reckoning_of_Rivendell).
- **New Reckoning** (FoA): begins Súlimë 25 old style; Hobbits ignored it (canon: tolkiengateway Shire-reckoning).


===== FILE: universe_generator.md =====
# Middle-earth — generator: names and invention
type: universe | src: canon | last: s0000 | tags: naming, generator, prices, heraldry, npcs

Companion to `universe.md`; same law. Prices, settlements, inns, stock folk and arms: `universe_generator_world.md`. Ready eras: FA 472–473; SA 1–32, 1500–1501, 1700–1702; TA 2509–2511, 2941–2942, 3017, 3018–3019, 3019–3021; FoA 1–2. Peoples of one era only (First Age Edain, Easterlings of Bór and Ulfang, Falathrim, Petty-dwarves, Númenóreans, Éothéod, Balchoth) are named in that era's file (§Eras).

## Naming
- **Elvish elements.** Sindarin: gil- star, mith- grey, celeb- silver, aran-/ar- king, noble, -dir man, -wen maiden, -iel daughter, -ion son, -or/-dor land, -hir lord, -las leaf, -born/orn tree, -mir jewel, -ndil friend, -gon stone, ross- rain, foam, nim- white, glor- golden, ell- elf (canon: tolkiengateway Sindarin). Quenya: -wë, -ion, -ië, -issë, tar- high, -ndil, -mírë.
- **Noldor and Sindar.** A father-name, a mother-name, sometimes an after-name won by deed; Quenya names worn in Sindarin form in Middle-earth (Findaráto → Finrod; Alatáriel → Galadriel) (canon: tolkiengateway Essi). A Noldo of Rivendell or Lindon is old and of note; most Elves met are Sindar or Silvan. Sindarin: Celebrin, Narthel, Aeglir, Gilwen, Faelion. Quenya: Calimdur, Nerwendë, Ercassë.
- **Silvan.** Short, liquid, older Nandorin feel, often a leaf, water or bird word in Sindarin form (Haldir, Rúmil, Orophin, Nimrodel). Original: Tathren, Lûnir, Mírel, Hallas, Feren.
- **Dúnedain.** Gondor's kings and early Stewards bear Quenya names; the later Stewards, lords and the Chieftains of the North Sindarin ones (canon: tolkiengateway Dúnedain). Northern Rangers favour ara- names in the Chieftains' line and plain Sindarin otherwise. Original: Belecthir, Mardhil, Araglas, Halbaron, Dírvorn, Faelinn (f).
- **Gondor's folk and fiefs.** Townsfolk of the City bear short Sindarin names worn smooth (Beregond, Bergil, Ioreth, Targon) (canon: RotK "Minas Tirith"). Lossarnach: older stock, shorter and swarther, blunt names: Forlong-style; original Dorlan, Haurgil. Lamedon and the mountain vales: hard Sindarin, -bor, -or: Angbor-style; original Duinbar, Calmor. Belfalas and Dol Amroth: Elvish-tinged, -hil, -ros, -ríel (Imrahil, Amrothos, Lothíriel) (canon: tolkiengateway Dol_Amroth); original Elrahil, Annúriel, Gelmiros. Pelargir: mariners' names, Sindarin sea-words, nicknames for ships: original Falmir, Hîrion Saltcheek, Ciryon.
- **Rohirrim.** Old English compounds of two elements (canon: Appendix F via tolkiengateway Rohanese): éo- horse, théod- people, -mund protection, -wine friend, -helm helmet, -ric ruler, -wyn joy, -here host, -mer famous, -wald power, -gar spear, -wulf wolf, -hild battle, -frith peace, déor- brave, ceol- keel, eald- old. Men take a son's name echoing the father's elements; women's names end -wyn, -hild, -gyth, -flæd. Original: Wulfstan, Hereward, Déorwine, Ceolmund, Ethelgyth, Eadwyn.
- **Dwarves.** One- or two-syllable names in the northern Mannish tongue, rhymed within a family (Fíli/Kíli; Balin/Dwalin); "X son of Y"; deed-names (Oakenshield, Ironfoot) (canon: tolkiengateway Dwarves). Original: Thráli son of Borin, Nýr son of Lofar, Brór, Skafi, Hornbori, Gróa (f).
- **Hobbits.** Men's names short, often in -o; women flowers and jewels; Tooks and Bolgers legendary or Latinate; Bucklanders Celtic in cast (Gorbadoc, Meriadoc); labourers short archaic names (Hamfast, Holman) (canon: Appendix F via tolkiengateway Hobbitish). Families by country: Tookland — Took, Banks; Hobbiton and Bywater — Baggins, Gamgee, Cotton, Sandyman, Proudfoot; Buckland and the Marish — Brandybuck, Brockhouse, Maggot, Puddifoot; Eastfarthing — Bolger, Boffin; Longbottom — Hornblower; Michel Delving — Burrows, Bracegirdle (canon: Appendix C). For invention: Underbank, Quillfoot, Rushmere, Holdwell, Bramblecott, Furrowfield. Original: Tolman Rumble, Primrose Goodbody, Isengold Took, Bodo Quillfoot, Myrtle Holdwell.
- **Bree-folk.** Plain English first names, plant surnames (Butterbur, Ferny, Goatleaf, Heathertoes, Thistlewool, Appledore) (canon: FotR "At the Sign of the Prancing Pony"). Original: Bill Rushlight, Ned Sorrelwick, Matty Hawkweed, Ada Nettlebed.
- **Dunlendings.** Brythonic in sound: -oc, -an, gw-, -wen, mor-, cad-; one name and a father's, "Morcu ap Cadoc" spoken "Morcu Cadoc's-son". Original: Brannoc, Tegaun, Morcu, Gwenlu (f), Treharn, Cadwen (f), Dunnoc.
- **Haradrim.** Near Harad: long vowels, -âd, -ûr, -âkh, z and kh, a clan-name after the given name. Umbar's lords keep Black Númenórean Adûnaic (Herumor, Fuinur) (canon: tolkiengateway Umbar). Original: Zimrâkh, Habrûz, Turushan, Sathrâ (f), Bazûkhar of the Red Wells, Azruzôr (Umbar), Imrazôr (Umbar).
- **Easterlings of Rhûn.** Hard and clipped, ul-, -ang, -dor, -oth, -gath (Ulfang, Uldor, Khamûl) (canon: Silm; tolkiengateway Khamûl). Original: Ulgath, Khaduk, Oghran, Bulvat, Tarnagh, Ishmaga (f).
- **Variags of Khand.** Doubled consonants and rolled r: Varkhaz, Dhurrak, Ostrog, Khizzan, Rhavva (f).
- **Drúedain.** Guttural gh, -ân, -ur; headmen take chained names (Ghân-buri-Ghân, Aghan, Barach) (canon: tolkiengateway Drúedain). Original: Ghûrdu, Abhan, Ruch-dûr, Tagh-buri-Tagh, Mûn.
- **Lossoth.** Soft Finnic run, doubled vowels, -kki, -aa, -o. Original: Kaivo, Ullaha (f), Tervik, Sauka, Lemmo, Aikki (f).
- **Northmen: Beornings, Woodmen, Lake-men, Dale.** Norse and Gothic cast: Bard, Brand, Bain, Girion, Grimbeorn; Woodmen Gothic (Vidugavia, Marhwini) (canon: tolkiengateway Northmen). Original: Brandulf, Aldmar, Sigrith (f), Haldred (Dale); Vidumar, Athavulf (Woodmen); Grimwald (Beorning).
- **Orcs.** Harsh, one or two syllables, stops and gutturals (Azog, Bolg, Gorbag, Grishnákh, Uglúk, Shagrat) (canon: tolkiengateway Orcs). Black Speech roots for flavour: ghâsh fire, burz- dark, durb- rule, snaga slave, uruk, olog troll, lug tower (canon: Appendix F). Original: Gorshak, Ruknar, Bashnik, Ghrûm, Snirk (a snaga), Lugdurz (Mordor).
- **Trolls.** Stone-trolls take coarse common names (Bert, Tom, William) (canon: The Hobbit "Roast Mutton"); Olog-hai none. Original: Ned Gabbins, Bodger, Old Hob.

## Inventing things that fit
- Never a new Ring of Power, Silmaril, Istar, Balrog, dragon of name, Valar's coming, or palantír. New Elves are minor, Silvan or Sindarin; a Noldo is a figure of weight.
- Magic is subtle (see `universe.md` Rendering): a lucky blade, a cloak that hides, a song that eases, never a spell.
- A ruin is Arnorian (Rhudaur, Cardolan, Arthedain towers and barrows), Númenórean (coast forts, Gondor watch-towers), Dwarvish (old mine-gates), Elvish (Eregion holly-halls) or older and nameless; it holds old graves, a broken stair, a carved device, and Orcs, wights or nothing.
- A minor relic: a Dúnadan blade of Arnor, a ring of no power, a Dwarf-made lamp, a horn of the Mark, an Elvish phial-glass; it carries a maker and a lineage, not a power.
- A song-title: "The Lay of <hero>", "The Fall of <place>", "<Name>'s Ride"; never written out.
- A rumour: true in kind, wrong in detail (black riders asking for Baggins, wolves over the Brandywine, Gondor at war).
- Distances and days: `systems/travel.md`; the calendar: `universe.md`.

## Eras
Each ready era has its own file: who is around, period names, a d6 of strangers on the road, rumours of the moment, prices, settlements, inns, stock folk, arms and livery.
- **FA 472–473**, Beleriand after the Nirnaeth (Bëorian, Hadorian, Halethian Edain; Easterlings of Bór and Ulfang; Falathrim; Petty-dwarves): `universe_generator_FA_472-473.md`.
- **SA 1–32**, Lindon founded and the Edain's voyage (camp-born Edain; first Númenóreans in Quenya and Adûnaic): `universe_generator_SA_1-32.md`.
- **SA 1500–1501 and 1700–1702**, the Rings and the Gwathló war (Númenóreans in Quenya and Adûnaic; Mírdain; Gwathuirim): `universe_generator_SA_1500-1702.md`.
- **SA 3262–3441**, the Downfall: `universe_generator_SA_3262-3441.md`.
- **TA 2509–2511**, Eorl and Celebrant (Éothéod; Balchoth; Gondor under Cirion): `universe_generator_TA_2509-2511.md`.
- **TA 2941–2942**, The Hobbit's Wilderland: `universe_generator_TA_2941-2942.md`.
- **TA 3017, 3018–3019, 3019–3021**, the hunt for Gollum, the War of the Ring, the return: `universe_generator_TA_3017-3021.md`.
- **FoA 1–2**, the Reunited Kingdom: `universe_generator_FoA_1-2.md`.


===== FILE: universe_generator_FA_472-473.md =====
# Middle-earth — generator: Beleriand after the Nirnaeth (FA 472–473)
type: universe | src: canon | last: s0000 | tags: generator, first-age, beleriand, naming, prices, settlements, npcs, heraldry

Era file of `universe_generator.md` (rules, other peoples) and `universe_generator_world.md`. Timeline: `timeline_FA_472-473.md`.

## Who is around
Morgoth's Orcs rove Beleriand at will; Angband's mines swallow thralls. Hithlum is the Easterlings' pen, Edain women, old men and children and Grey-elves of Mithrim their thralls. Gondolin is shut; Nargothrond hidden under Orodreth; Doriath behind the Girdle; Brethil's woodmen hold the Crossings of Teiglin; Círdan's folk flee the Falas for Balar and the Mouths of Sirion; the Fëanorians run wild in Ossiriand with Bór's remnant. Petty-dwarves skulk in the hills of the west; the Dwarves of Ered Luin trade little and keep their road.

## Names
- **Bëorian.** Dark-haired, grey-eyed, given to lore; Bel-, Bar-, Bre-, -mir, -gund, -ach, -ir; women -eth, -ir, -wen (Barahir, Bregolas, Baragund, Emeldir, Andreth, Rían, Morwen) (canon: Silm). Original: Belemar, Bregund, Dagmir of Ladros, Hathlin, Ebrith (f), Beleth (f), Gorlas, Radhmir.
- **Hadorian.** Golden-haired, tall; Old Mannish compounds that sound English and Gothic: Ha-, Hal-, Gal-, Gund-, -dor, -or, -win, -thron (Hador, Galdor, Gundor, Húrin, Huor, Sador, Gethron, Grithnir, Larnach, Aerin) (canon: Silm; UT "Narn i Hîn Húrin"). Original: Halgar, Gundwin, Hathwin, Sadric, Ealdor, Ailin (f), Thornil, Glóren (f).
- **Halethian (Haladin).** Shorter, broad, woodland; Hal-, Han-, -dir, -dor, -ath, -as (Haleth, Haldad, Halmir, Haldir, Handir, Brandir, Hunthor, Dorlas, Avranc) (canon: Silm; UT). Original: Haldath, Hanthor, Halwen (f), Manras, Darath, Hunlach, Thorhal, Hareth (f).
- **Easterlings of Ulfang.** Hard, Ul- and -ang, -ast, -arth, -dor; Lorgan and Brodda the thrall-lords' cast (canon: Silm; UT). Original: Ulgarth, Uldast, Gorlang, Ulbor, Khorgan, Brudda, Asta (f), Ulmira (f).
- **Easterlings of Bór.** The same tongue softer, Bor- and -lad, -lach, -thand (Bór, Borlad, Borlach, Borthand) (canon: Silm). Original: Borgath, Borlath, Thandor, Lachan, Borwen (f).
- **Falathrim.** Sindarin sea-words: gaer sea, falas shore, nen water, lín pool, aear, ross foam, cirth- ship (Círdan, Gaerlas) (canon: Silm). Original: Falathar, Nauros, Gaerdir, Lindir of Balar, Rossiel (f), Nimloth of Eglarest (f), Cirlas.
- **Grey-elves of Mithrim, Doriath, Ossiriand.** Plain Sindarin (Annael, Lothwen; Beleg, Mablung); Green-elves short and leafy. Original: Faron, Calenwë, Lassien (f), Taurgil, Dínor, Glaewen (f).
- **Petty-dwarves.** Small, mean, harsh Khuzdul one-syllables, three to a family (Mîm, Ibun, Khîm) (canon: Silm "Of Túrin in the Wilderness"). Original: Nîr, Khûm, Brûz, Ibrûn, Thrâk, Ûzi (f).
- **Noldor.** Quenya in Sindarin dress (Gwindor, Voronwë, Ecthelion, Egalmoth, Glorfindel). Original: Arthion, Mírenel (f), Fëanorians Narthil, Curuvar.

## The road and the moment
- **d6 a stranger met:** 1 Orc-band driving thralls north, 2 escaped Noldo thrall, maimed, 3 Easterling riders on short ponies, 4 Grey-elf hunter who will not give his name, 5 Edain widow gleaning a burnt field, 6 a Falathrin boatman on the coast with news of Balar.
- **Rumours (472–473):** Húrin lives in Angband and curses Morgoth daily; Fingon fell under the axe of Gothmog; Turgon got away with his host and none knows where; the Easterlings were promised rich lands and got Hithlum's cold; Círdan builds ships on Balar to seek the West; Morwen of Dor-lómin will not bow and has sent her son away; the Girdle of Melian is the one safe place, if they let you in.

## Prices
No coin. Barter in cattle, barley, wool and iron. An Easterling buys a horse for three cows; a thrall's day earns a bowl of barley; a sword of Noldorin steel is a chief's ransom; a winter cloak, a sheep; a night under a woodman's roof in Brethil, news and a hand at the wood-pile; pearls of Balar and Elvish steel are the Havens' wealth. Dwarves of Ered Luin take meat, cloth and gold for iron and tools at their gate only.

## Settlements
- **Easterling camp in Dor-lómin**: wains in a ring, smoke-black hide tents beside the burnt hall of a Hadorian lord; 100–400 folk, thralls fenced apart.
- **Edain thrall-steading**: a stone house half-roofed, women and old men, one cow hidden in the woods; a whisper of Morwen's will.
- **Brethil woodmen's hamlet**: timber houses up on the forest's rise, a fenced green, a watch at the Crossings, 50–200 folk under Handir's captains.
- **Refuge on Balar or at Sirion's Mouths**: reed-thatched cabins on dunes, boats drawn up, slips for Círdan's hulls; Elves and the first Edain fugitives.
- **Petty-dwarf hole**: a cave in a bald hill, a narrow stair, roots stored, three or four kin and a jealous master.

## Inns
None. Brethil and Doriath give a guest a place by the fire under watch; Balar feeds the shipwrecked; an Easterling hall gives a stranger ale and a question at sword's point. **Inventing a hearth**: a lord's hall, a woodman's longhouse or a ship's cabin; the host trades food for news of kin.

## Stock folk
Easterling overseer with a whip and copper-bound braid; Edain thrall with an iron neck-ring; Grey-elf hunter of the Mithrim hills; Falathrin boatman; Brethil woodman with bow and horn; Green-elf who will not talk to Noldor; Fëanorian rider, hollow-eyed, oath-bound; Petty-dwarf who sells a path for a price and lies about the rest.

## Arms and livery
Gondolin's houses (the King's white and silver; Ecthelion's Fountain; Glorfindel's Golden Flower) unseen by strangers; Nargothrond's Noldor in grey and gold; Doriath's march-wardens in grey-green with long bows; Fëanorians bearing the eight-rayed star of Fëanor; Hador's folk may not bear arms in Hithlum, and the Dragon-helm lies hidden in Morwen's keeping; Easterlings in hide over ring-mail with curved knives and axes; Orcs under the iron crown on black. **Inventing arms**: an Edain house bears a beast or tree in two colours; a Noldo a star or flower in gold and silver.


===== FILE: universe_generator_FoA_1-2.md =====
# Middle-earth — generator: the Reunited Kingdom (FoA 1–2)
type: universe | src: canon | last: s0000 | tags: generator, fourth-age, reunited-kingdom, gondor, arnor, rohan, shire, naming, prices, settlements, npcs, heraldry

Era file of `universe_generator.md` (rules, peoples) and `universe_generator_world.md`. Timeline: `timeline_FoA_1-2.md`.

## Who is around
King Elessar and Queen Arwen in Minas Tirith, Eldarion born FoA 1; Faramir Steward and Prince of Ithilien at Emyn Arnen with Éowyn, Beregond's White Company on the Poros fords; Angwaron holding the Morannon; Morgul Vale cleansed. Arthael's Rangers and Bree hauliers clearing Annúminas; Fornost a ruin to be rebuilt. Éomer and Queen Lothíriel in Edoras; Gimli's Dwarves at Aglarond; Legolas's Silvan Elves replanting Ithilien. The Easterlings of the near East sworn to peace at the Carnen; Harad's envoys under guard. In the Shire Will Whitfoot Mayor, Sam and Rose at Bag End with Elanor, the mallorn in the Party Field, Sam's young trees everywhere. Elves still pass west; Celeborn lords East Lórien; Thranduil's realm is Eryn Lasgalen.

## Names
- **Northern Dúnedain of the new Arnor.** Sindarin, plain and old: Arthael, Hallor, Dírion, Maelor, Gilmith (f), Halbarad-style (canon: `people/arthael.md`). Original: Faronath, Beleglas, Iorlas, Mallor, Rhosgil, Elwen (f), Dirhaeth (f).
- **Gondor, FoA.** Quenya returns to fashion for children of the King's men in honour of the line (Eldarion, Anárion-style: original Elendur, Isilmë (f), Calimon); Sindarin as before for townsfolk (Bergil, Iorlas) and fiefs (`universe_generator.md`).
- **Rohan, FoA.** Holdwine an honour-name of the Mark; children named for the fallen: Théodwyn (f), Théodric, Hámawine, Déorwyn (f), Godric, Eadhelm.
- **Dwarves of Aglarond.** Durin's Folk as `universe_generator.md` Dwarves; original: Grór son of Thrár, Fundin the Lamp-maker, Nali, Bláin.
- **Hobbits, FoA 1–2.** The Travellers' names in fashion: Frodo, Elanor, Rose, Merry, Pippin, Goldilocks, Daisy, Primrose; flower and tree names for girls of 1420's crop; original: Lilac Cotton, Hazel Proudfoot, Bramble Sandheaver, Mallow Hornblower.
- **Easterlings of the treaty.** As `universe_generator.md` Rhûn; envoys take a Westron name in the City (original: Khaduk called Gray-Beard, Ulgath the Envoy, Tarnagh).

## The road and the moment
- **d6 a stranger met in Gondor and Ithilien:** 1 Lossarnach mason with a hod, 2 Silvan Elf planting saplings, 3 White Company soldier in white and silver, 4 Haradrim envoy in red under guard, 5 Easterling trader going to the Morannon market, 6 errand-rider bearing the King's writ to Arnor.
- **d6 a stranger met in Eriador:** 1 Ranger in dark green with the silver star, 2 Bree carter on the Greenway, 3 lime-burner from Annúminas, 4 Elves walking west at night, 5 Shire grain-barge on the Brandywine, 6 Dwarf trader from Aglarond with lamps and hinges.
- **Rumours (FoA 1–2):** the King will come north and sit at Annúminas; no Man may enter the Shire by the King's law; the Easterlings swore peace on a green bough; the Glittering Caves shine like halls of the Elves now Gimli has the lamps lit; Mr. Samwise's daughter has golden hair like an Elf's; the Morgul Vale will be empty for ever.

## Prices
Gondor: castar and tharni, new coin struck with the crowned Tree. A mason's labourer one tharni a day; room and supper in a first-circle inn one tharni; a riding horse of Rohan forty castar, scarce in the City; a City sword twelve castar, twice the pre-war price; a pound of Shire leaf two tharni.
Eriador: silver pennies; Bree hauliers at Annúminas a penny a day and board; a barge-load of Shire grain thirty pennies; a night at the Prancing Pony a penny with supper; a good pony four pennies again.
Rohan: horses and gifts as ever; Aglarond's lamps traded for horses and wool.

## Settlements
- **Annúminas (FoA 1)**: a cleared hill and the King's Seat, a re-roofed lakeside hall, stone-haulers' camps by drowned quays.
- **Emyn Arnen**: the Prince's new hall on the hills, Éowyn's gardens, a village of the White Company's families.
- **Ithilien woodland settlement**: Silvan tree-houses and clearings above Henneth Annûn.
- **Aglarond**: gate-hall in the Deeping, fires in the inner caves, Dwarf families arriving by wain.
- **Morannon market**: tents under the Gate's broken towers, Gondor's guard, Easterling horse-traders.
- **Shire village, FoA**: ruffians' sheds pulled down, new smials dug, young trees and the 1420 harvest.

## Inns
Minas Tirith: first-circle inns and hostels for masons and envoys; Pelargir's sailor-taverns busy again. Bree: the Prancing Pony full with northern traffic. The Shire's inns restored (Green Dragon, Golden Perch). **Inventing one**: name it for the peace (the Crowned Tree, the Returning King, the Green Bough); keeper a veteran of the Pelennor.

## Stock folk
Mason or lime-burner at Annúminas; Bree carter; Silvan planter; Dwarf of Aglarond at his gate-hall; Haradrim envoy; Easterling trader; King's Guard in the Citadel; Ranger turned King's officer in Arnor; Shirriff, twelve a Farthing; Rider of the Mark on the road to Dol Amroth.

## Arms and livery
The King's banner: White Tree, seven stars and crown on black; captains in black and silver with the crowned Tree; the White Company in white and silver at Emyn Arnen; Rangers in dark-green cloaks with the silver star brooch, as officers of Arnor; Rohan's white horse on green; Dol Amroth's swan-ship on blue; Aglarond's Dwarves under Durin's crown and stars. **Inventing arms**: new Arnorian lords take a star and one charge of their land (tower, river, beech) on grey or green.


===== FILE: universe_generator_SA_1-32.md =====
# Middle-earth — generator: Lindon founded and the Edain's voyage (SA 1–32)
type: universe | src: canon | last: s0000 | tags: generator, second-age, lindon, edain, numenor, naming, prices, settlements, npcs, heraldry

Era file of `universe_generator.md` (rules, other peoples) and `universe_generator_world.md`. Timeline: `timeline_SA_1-32.md`. Edain house-names: `universe_generator_FA_472-473.md`.

## Who is around
Gil-galad's Noldor raising Forlond; Círdan's Falathrim and Sindar at the slips of Mithlond; Galadriel and Celeborn at Harlond over the Sindar of Harlindon; Oropher sullen among them; Laiquendi in the woods of Ossiriand's remnant. Some forty thousand Edain in camps along the gulf's south shore, Hador's folk greatest, Bëor's most learned, Haleth's a remnant with Drúedain among them; Eönwë's teachers in the camps until SA 2. Broadbeam Dwarves of Belegost trade at the passes; Nogrod's Dwarves keep away. Orc-bands in the northern Ered Luin. East of the mountains: empty Eriador, scattered Men who never heard of Morgoth.

## Names
- **Edain in Lindon.** The three houses' names as in the First Age; children born in the camps take Elvish names from their teachers, in Sindarin (Beleth, Hallas, Gilmor, Nimriel). Original camp-born: Arandil, Eärwen (f), Herumor of the slips, Calmir, Lóthiel (f), Halbarad the Rower.
- **First Númenóreans (SA 32).** Elros's court uses Quenya and Sindarin: Vardamir, Tindómiel, Manwendil (canon: UT "The Line of Elros"). Common folk speak Adûnaic, grown from the Hadorian tongue: adûn west, azra sea, gimil star, zôr- , -khôr, -bêth, -thôn. Original Quenya: Ciryandur, Elentir, Anarwen (f), Menelmir, Tarindë (f). Original Adûnaic: Azrubêl, Gimilnur, Zimrathôn, Adûnakhôr the fisher, Nimribêth (f).
- **Falathrim of the Havens.** As in the First Age file; shipwrights take craft-names: Brithiel master of the slips; original: Hírgaer the Caulker, Lothlas, Nendir, Aerwen (f).
- **Noldor of Forlond.** Calendil, Celebrimbor's smiths; original: Tárcano, Ornalindë (f), Anarion of the Quay, Fëamir.
- **Broadbeams of Belegost.** Short, rough, dwarvish; original: Gamil son of Nár, Thrór-style Bram, Durnir, Loni, Fári.

## The road and the moment
- **d6 a stranger met:** 1 Edain herdsman with golden braids driving sheep to the beech-slopes, 2 Bëorian scribe with a slate of Eönwë's lessons, 3 Falathrin shipwright in a leather apron, 4 Noldorin rider in green over mail on the Forlond road, 5 Broadbeam Dwarf with a pack of nails and adzes, 6 Laiquendi watcher who vanishes when hailed.
- **Rumours (SA 1–2):** the Valar raise a land in the sea for the Edain; Elros will be a king and Elrond will not; Oropher means to take his folk east over the mountains; the Orcs under the mountains were Morgoth's last army and some still live; Sauron came to Eönwë on his knees and then was gone; Belegost will sell iron to anyone but Nogrod hates every Elf.
- **Rumours (SA 31–32):** the Star of Eärendil will rise and not set; ten thousand go in the first sailing; Elvish helmsmen will turn back at the sea's edge; the new land has a mountain at its heart where only the king may speak.

## Prices
No coin. The Edain barter wool, meat, and labour; Lindon feeds the camps from Forlindon's granaries in want. Broadbeams sell a keg of iron nails for a sheep, an adze for two fleeces; Gil-galad pays the Dwarves in glass and pearl. A place on the first sailing is earned by a year's work at the slips. A Noldorin-made blade is a gift from a lord, never sold.

## Settlements
- **Edain camp**: rows of turf-and-timber longhouses on the beech-slopes, barley strips, sheep-folds, a fire-ring for teaching; 500–3,000 under a chieftain, Haldreth's clerks counting heads.
- **Forlond**: one stone hall and a quay half-built on a green headland, forges, Noldorin tents.
- **Mithlond slips**: roofed ship-sheds at the gulf's head, rope-walks, tar-pits, a timber-yard; Falathrim and Edain crews.
- **Harlond**: Galadriel's house and young gardens above the camps; Sindarin homesteads along the shore.
- **New-founded Númenor (SA 32)**: tents and the first stone at Armenelos and Rómenna; turf farms in the Mittalmar.

## Inns
None. A guest eats at a chieftain's fire in the camps or at the King's board in Forlond. **Inventing a hearth**: a camp's teaching-fire, a shipwrights' shed where the crews eat, a Sindarin homestead.

## Stock folk
Falathrin shipwright; Noldorin rider; Hadorian herdsman; Bëorian scribe; Drúadan at the camp's woodland edge; Edain youth learning to row; Elvish teacher left behind by Eönwë; Broadbeam trader; Sindarin forester who resents the felling.

## Arms and livery
Gil-galad's blue with silver stars; Círdan's grey ships; Elros takes the Star of Eärendil as his house's sign; Edain carry Elvish-made spears and long bows, little mail; Noldorin riders in green over mail. **Inventing arms**: an Edain chieftain paints a beast of his old land (bull, boar, eagle) on a round shield; a Sindarin household a tree or leaf in grey and silver.


===== FILE: universe_generator_SA_1500-1702.md =====
# Middle-earth — generator: the Rings and the Gwathló war (SA 1500–1501, 1700–1702)
type: universe | src: canon | last: s0000 | tags: generator, second-age, numenor, eregion, khazad-dum, eriador, naming, prices, settlements, npcs, heraldry

Era file of `universe_generator.md` (rules, other peoples) and `universe_generator_world.md`. Timelines: `timeline_SA_1500-1501.md`, `timeline_SA_1700-1702.md`. Texture banks: `universe_texture.md` Númenor, Eregion, Khazad-dûm, Lindon, Lórinand (SA).

## Who is around
- **SA 1500–1501.** Ost-in-Edhil at its height: the Mírdain forging the Great Rings under Annatar; Celeborn apart, Galadriel in Lórinand; Durin III's Dwarves on the West-gate road with mithril; Dwarf factors in the Stonehouses; Lindon's March-riders on the Lhûn and the East Road; Lond Daer felling timber up the Gwathló, the Gwathuirim trading furs for iron in winter; Mordor building in the east, Orcs and bought Men at the work.
- **SA 1700–1702.** Eregion a burnt waste, Imladris newly founded and lately besieged; Ciryatur's host at Tharbad and Lond Daer, Calimendil's squadron on the Gwathló; Minhiriath's folk refugees on the Barrow-downs and the coast; Gwathuirim raiding the camps; Sauron's fires in Calenardhon, then gone east; in Númenor the old Queen Telperiën and Minastir her Heir.

## Names
- **Númenóreans, Quenya.** Kings, lords, the learned and captains: Súrion, Telperiën, Minastir, Ciryatur, Ciryatan, Calimendil, Isilmo, Anardil (canon: UT "The Line of Elros"). Elements: cirya ship, -ndil friend, tar- high, -ion son, aran- king, ear- sea, men- region, -mir jewel, hyar- south, -lond haven, -tur master. Original: Arandur, Írien (f), Hallandil, Ciryamo, Lindissë (f), Ornendur, Elentaurë (f), Hyarmendur, Valandil of Andúnië, Eärnil the Venturer.
- **Númenóreans, Adûnaic.** Seamen, farmers and the garrison's ranks at home: adûn west, azra sea, gimil star, zimra jewel, nimir elf, -zôr, -khôr, -bêth, -thôn, Ar- (canon: Appendix F; Silm "Akallabêth"). Original: Azrubêl the bosun, Gimilthôn, Zimrakhôr, Adûnathar, Nimrubêth (f), Inzilmir (f), Pharazôn-style nicknames for ships: the Gimilnîtir, the Azrabêth. A ship: Eärrámë, Númerrámar, Hirilondë (canon: UT "Aldarion and Erendis").
- **Mírdain and Eregion.** Noldor keep full Quenya (Calimdur, Nerwendë); Eregion-born Sindar and Silvan folk short Sindarin (Faelion). A smith goes by craft and hall: "Ornil of the Silver-hall". Original: Tárion, Mírelótë (f), Calendur, Erestil, Nólimon; Sindarin Gaerlin, Thalion of the holly-wardens.
- **Dwarves of Khazad-dûm.** Names in -i and -in; office-names: the Doorwarden, the Mithril-reeve, the Master of the Road. Original: Frár son of Nali, Thorvi, Dúri the Doorwarden, Blár, Skirvi.
- **Men of Eriador and Enedwaith.** Gwathuirim of the forests, kin of the Dunlendings: Brythonic one-names (Morcu, Treharn, Cadwen (f), Gwyrran, Dunoch). Middle Men of Minhiriath: short Edain-like names (Baran, Hirgon, Malbeth (f), Dorvad). Northmen of the Bree-land's forefathers: Ham, Wada, Brego-style.
- **Mordor's Men and Orcs.** Names from their overseers: Gorshûk, Ulbadh, Zagrûm, overseer Khazrak, Thrûgash.

## The road and the moment
- **d6 a stranger met (1500):** 1 Lindon March-rider in grey-green, 2 Dwarf mithril-train under guard, 3 Mírdain journeyman carrying a sealed case to Lindon, 4 Númenórean timber-crew from Lond Daer, 5 Gwathuir trapper with furs to sell, 6 Annatar's courteous messenger.
- **d6 a stranger met (1700–1702):** 1 Númenórean rider of Ciryatur's patrols, 2 Minhiriath family with a cart and nothing in it, 3 Gwathuir raider, 4 Orc straggler in Eregion's ruin, 5 Elf of Imladris on scout, 6 grain-ship's purser at Lond Daer.
- **Rumours (1500–1501):** Annatar was sent by the Valar; the Mírdain make rings for every free folk; Gil-galad has shut Lindon to the Lord of Gifts; there is a fire in the east that never sleeps; the Dwarves of Khazad-dûm dig deeper than ever.
- **Rumours (1700–1702):** Sauron fled with only his guard; Celebrimbor's body was borne on a pole as a banner; the Doors of Durin will not open again; the Wise have met in council and given Elrond the North; Númenor will keep its men at Lond Daer for ever.

## Prices
Númenor's silver castar and tharni pass at Lond Daer and Tharbad (`factions/numenor.md`); Elves and Dwarves trade by gift and weight. A sword of Eregion is a lord's price, worth a ship's timber-cargo. 1500: a Gwathuir winter's furs for an iron axe-head; a tharni a day for a Lond Daer felling-hand. 1700–1701: grain dear in Minhiriath, a castar a sack; a refugee's labour paid in bread; 1702: furs, tar and timber the coast's trade again.

## Settlements
- **Ost-in-Edhil quarter (1500)**: holly-hedged halls, fountains, the House of the Mírdain's forges ringing; Dwarf factors' Stonehouses.
- **Lond Daer**: stone quays, timber-yards, ship-sheds, a garrison wall; 2,000 Númenóreans and hired Men.
- **Tharbad (1700)**: a burnt bridge-head and Ciryatur's earthwork, tents for a host, a horse-lines field.
- **Imladris (1700)**: a hidden valley of new halls, refugees of Eregion, Elrond's guard on the passes.
- **Minhiriath refugee camp**: lean-tos on the downs, a hundred families, one Númenórean grain-store.
- **Gwathuir village**: round huts in forest clearings, smoke-houses, hostility to the felling-crews.

## Inns
None in Eriador. Lond Daer has a garrison mess and sailors' taverns where Adûnaic is spoken; Ost-in-Edhil's guest-halls lodge Dwarf factors. **Inventing one in Lond Daer**: the sign is a ship or star (the Green Bough, the Three Masts); keeper a retired bosun; fare salt fish, barley bread, Númenórean wine.

## Stock folk
Venturer captain; Númenórean garrison sergeant; Lond Daer felling-overseer; Minhiriath refugee farmer; Gwathuir hill-chief; Elvish scout of Imladris; Lindon mason; Mírdain journeyman; Dwarf Mithril-reeve; Haradrim tribute-bearer at Umbar (from 1700 on).

## Arms and livery
Númenóreans in long steel mail, winged helms, steel bows and leaf-bladed spears; the fleet in sea-green surcoats, the admiral's silver star; the Bough of Return on every prow. Lindon blue with white stars; Imladris grey; the Mírdain's emblem the holly and the star; Durin's Folk hammer, anvil and seven stars. **Inventing arms**: a Númenórean captain bears a ship, star or tree in silver on blue or sea-green; a lord of Andúnië adds a gull.

## Inventing in this era
A lesser ring of the Mírdain (an essay in the craft: gold, one stone, it keeps a hand steady or a song true) is a thing a lord of Lindon owns. Never a new Great Ring, a palantír in use, or an Istar (the Blue Wizards come SA 1600 into the far East, unseen here).


===== FILE: universe_generator_SA_3262-3441.md =====
# Middle-earth — generator: the Downfall and the Last Alliance (SA 3262–3441)
type: universe | src: canon | last: s0000 | tags: generator, second-age, numenor, umbar, faithful, kings-men, arnor, gondor, last-alliance, naming, prices, settlements, npcs, heraldry

Era file of `universe_generator.md` (rules, other peoples) and `universe_generator_world.md`. Timelines: `timeline_SA_3262-3265.md` (opening, month by month), `timeline_SA.md` (outline to 3441). Texture banks: `universe_texture_second-age.md` Númenor, Númenor in the last days, Umbar, the Realms in Exile, the Alliance's war.

## Who is around
- **SA 3262–3319, Númenor.** Ar-Pharazôn and his court of King's Men; Sauron, captive then counsellor; the Queen silent in her wing; Amandil, Elendil, Isildur and Anárion with the Faithful at Rómenna under watch; Umbar's lords and the southern dominions sending tribute and slaves; from 3285 the Temple's priests and its fire.
- **SA 3320–3429, the Realms in Exile.** Elendil at Annúminas with Gil-galad his friend in Lindon; Isildur at Minas Ithil, Anárion at Minas Anor, Osgiliath between; the Faithful of Pelargir; the Men of the Mountains sworn at Erech; Umbar and the Black Númenóreans apart; Sauron rebuilding in Mordor.
- **SA 3429–3441, the war.** Minas Ithil fallen, Osgiliath held by Anárion; the Alliance's muster at Imladris (3431–3434); Silvan Elves of Greenwood and Lórinand, Dwarves of Khazad-dûm; the siege-lines on Gorgoroth seven years.

## Names
- **King's Men, Adûnaic.** Ar- for kings; lords and captains: Adûnazôr, Gimilnitîr, Azrubêl, Zimrakhôr, Nimruzôr, Arbazân; women: Inzilbêth, Zimrabêth, Azrubêth (canon pattern: Appendix F; Silm "Akallabêth"). Elements: adûn west, azra sea, zimra jewel, gimil star, khôr lord, bêth woman, nimir elf (a sneer among them), zigûr wizard (their name for Sauron).
- **The Faithful.** Quenya and Sindarin names kept at home, Adûnaic in the street: Elendil (Nimruzîr), Amandil (Aphanuzîr); invented: Hallatan, Ornendil, Calmacil of Rómenna, Nessimë (f) of the yards, Elentir, Ancalimon the shipwright, Lindórië (f).
- **Gondor and Arnor (3320 on).** Sindarin names grow: Ohtar, Estelmo, Belecthor, Calenhad, Ingold, Halbarad-style; Quenya for the royal house.
- **Elves of the Alliance.** Lindon Quenya and Sindarin (Gildor, Lindir-style); Silvan short names (Thoron, Galion-style).
- **Haradrim and Easterlings.** As in `universe_generator.md`.

## The road and the moment
- **d6 a stranger met (Númenor, 3262–3319):** 1 King's Man official with a writ, 2 Faithful shipwright with downcast eyes, 3 Temple servant buying incense, 4 Umbar lord's Haradric slave, 5 informer in a Rómenna tavern, 6 old woman who remembers the Eressëan ships.
- **d6 a stranger met (the Realms in Exile, 3320–3429):** 1 Gondorian builder at Osgiliath, 2 Arnorian rider of the Stones' road, 3 Elf of Lindon on an errand to Annúminas, 4 Pelargir merchant, 5 Man of the Mountains in sheepskins, 6 Black Númenórean spy from Umbar.
- **d6 a stranger met (the war, 3429–3441):** 1 Alliance quartermaster, 2 Silvan archer of Greenwood, 3 Dwarf of Khazad-dûm with an axe-gang, 4 wounded Gondorian from the siege, 5 deserter of Harad, 6 Orc scout of the Ephel Dúath.
- **Rumours (3262–3265):** Sauron knelt like a slave; the captive walks free in the King's House; the King no longer climbs the Mountain; the Lord of Andúnië has quarrelled with the King; the Eldar will never come back.
- **Rumours (3280–3319):** a thief was hurt in the King's Court and vanished; the Tree is to be burned; Faithful vanish at night and smoke rises from the Temple; the King will make war on the Valar; Amandil sailed east and never came back.
- **Rumours (3429–3441):** Minas Ithil burns; Isildur fled north with the Tree; Gil-galad and Elendil will march together; the dead walk in the Marshes; Anárion died under the Tower.

## Prices
Númenor's castar and tharni (`factions/numenor.md`); in the last years gold is cheap and slaves are counted in it. Rómenna: a shipwright's day a tharni; a Faithful family's passage to Pelargir ten castar, paid in secret. The war: a camp-ration is a day's wage; mithril mail beyond price; a horse at Imladris a gift, not a sale.

## Settlements
- **The camp above Umbar (3261–3262):** a city of tents on a high hill, horse-lines down the slopes, the King's pavilion and throne at the crown.
- **Armenelos and Rómenna (3262–3319):** `places/armenelos/sa-3262.md`, `places/romenna/sa-3262.md`.
- **Osgiliath (3320 on):** new stone on both banks, the great bridge, the Dome of the Stars; Minas Ithil and Minas Anor rising.
- **Annúminas (3320 on):** white towers on Lake Evendim's shore.
- **The siege-camp on Gorgoroth (3434–3441):** earth ramparts, ash, water carried from the north, the Tower always in sight.

## Inns
Númenor: harbour taverns at Rómenna where King's Men drink beside Faithful who keep silent; Gondor's first inns at Osgiliath's bridge-head. **Inventing one**: the sign a ship, a star or a tree; the keeper a retired mariner.

## Stock folk
King's Men councillor; Temple priest in black; Umbar tribute-lord; Faithful shipmaster; Rómenna informer; Gondorian mason; Arnorian Stone-warden; Alliance captain; Silvan archer; Dwarf axe-captain.

## Arms and livery
King's Men: black and gold, the King's red and gold, winged helms, steel bows, long mail. Faithful: grey and blue, the silver gull of Andúnië. Arnor and Gondor: the White Tree and seven stars, under a crown for Gondor; Elendil's Elendilmir on his brow. Lindon blue with white stars. **Inventing arms**: a lord of the King's Men bears a gold ship or eagle on black; a Faithful captain a silver star or gull on blue.

## Inventing in this era
A palantír is never in common hands; the Stones are set in their towers after 3325 and used by kings. Never a new Ring; the Nine are Sauron's.


===== FILE: universe_generator_TA_2509-2511.md =====
# Middle-earth — generator: Eorl and Celebrant (TA 2509–2511)
type: universe | src: canon | last: s0000 | tags: generator, third-age, eotheod, balchoth, gondor, calenardhon, rhovanion, naming, prices, settlements, npcs, heraldry

Era file of `universe_generator.md` (rules, other peoples) and `universe_generator_world.md`. Timeline: `timeline_TA_2509-2510.md`.

## Who is around
Gondor shrunken under Steward Cirion: Ithilien emptied, Corsairs on the coasts, the Northern Army thin in the Wold. Calenardhon nearly empty, Gondorian steadings left only in the Eastfold and at the Isen's forts; Isengard a sealed tower with a few old wardens. The Balchoth in the Brown Lands, wain-camps and ox-herds, with Orcs of the Misty Mountains and Dol Guldur's servants at their side. The Éothéod at Framsburg between Langwell and Greylin, horse-lords of the far north; after the battle, riding south to settle the empty land. Lórien under Galadriel and Celeborn, its marches watched; Woodmen and Beornings' forebears in the Vales; Celebrían wounded in Imladris.

## Names
- **Éothéod.** Old English two-element names in their own northern cast: Eorl, Léod, Fram, Frumgar, Brego, Baldor, Aldor, Eofor, Wídric, Ealhmund (canon: Appendix A; UT "Cirion and Eorl"). Elements as `universe_generator.md` Rohirrim; older and harsher: -ric, -frid, -gar, -mund, -laf. Women Hild, Elfhild-style. Horses: Felaróf, Brúnwine. Original men: Eadric, Ceorlwine, Frealaf of the Greylin, Wulfgar, Hrothmund, Eanwald, Cynefrid, Oslac. Women: Æthelhild, Wynfled, Hereswith, Leofgyth.
- **Balchoth.** Harsh and guttural, -agh, -ukh, -ath, kh-, bal-, ul-, doubled g; a clan takes its chief's name (Ulvagh's men) (canon: `factions/balchoth.md`). Original: Kharagh, Bulgath, Ughrak, Tharvukh, Balgun, Ozvagh, Khulda (f), Ragha (f).
- **Gondor, 2510.** Steward's house and captains Sindarin: Cirion, Hallas, Borondir (Udalraph), Húrin of the Keys, Belecthor, Egalmoth, Beregond (canon: Appendix A; UT). Original: Dírhael, Andrathor of the Wold, Targil, Morlas, Iorhael, Galdir the errand-rider, Mírwen (f), Nirieth (f).
- **Eastfold steaders.** Gondorian blood mixed with old Northman: plain Sindarin worn short (Halbor, Duinas, Elwath (f), Maedir).
- **Lórien and the Vales.** Silvan as `universe_generator.md`; Woodmen Gothic (Vidumar, Athavulf, Hunila (f), Agilmar).

## The road and the moment
- **d6 a stranger met:** 1 Gondor errand-rider in black and silver with a message-case, 2 Balchoth scout on a shaggy pony, 3 Orc-band crossing from the Misty Mountains by night, 4 Éothéod rider with yellow braids and an ash spear, 5 Eastfold farmer of mixed blood, watching the north, 6 Lórien march-warden who lets no one past the Limlight.
- **Rumours (2509–2510):** the Balchoth are building rafts in the hundreds; the Lady of the Golden Wood weaves a mist on her borders; Cirion has sent riders north and none came back; the lord of the Éothéod tamed a horse that killed his father; Celebrían was taken by Orcs on the Redhorn.
- **Rumours (2510–2511):** a white mist out of the Golden Wood swallowed the Easterlings' horses; the northern riders came six hundred miles in nine days; Cirion will give the Northmen all Calenardhon; Elendil's grave was found on the Halifirien and an oath was sworn over it.

## Prices
Gondor: kings'-era castar and tharni still current, silver thin. A tharni buys a day's labour; a castar a sword's blade unhilted in Anórien. North of the Wold: horses are wealth; a sword costs a good mare, iron is dear, a war-horse is never sold to a stranger. The Balchoth's wealth is wains, oxen and slaves; a captive Gondorian worth three oxen in their camps. The Éothéod give arm-rings, horses and cups, and carry the Gold of Fram's grudge with the Dwarves.

## Settlements
- **Framsburg**: a timber hall on a hill above the Anduin's headwaters, stockade, horse-pastures to every horizon; 2,000 folk around.
- **Éothéod steading**: longhouse, byre, paddock; 20–40 kin; a horse-tail standard over the door.
- **Balchoth wain-camp**: hundreds of ox-wains drawn in rings, felt roofs, smoke, slave-pens, a sacrifice-post to the Lord in the East.
- **Gondor river-post**: a stone tower and stockade on the Anduin at the Undeeps, 20–40 men, beacon-wood.
- **Eastfold steading**: a stone farmhouse with a walled yard, old Gondorian work, half the fields gone to grass.
- **Calenardhon's emptiness (after 2510)**: Aldburg's earthworks rising, Éothéod camps beside old Gondorian forts.

## Inns
Gondor's errand-riders' post-houses on the North Road in Anórien: a stable, a cot, bread and wine. North of the White Mountains none: a guest asks at the hall.

## Stock folk
Gondor errand-rider; Northern Army veteran of the Wold; Éothéod rider in mail with ash spear and yellow braids; Éothéod horse-archer; Balchoth warrior in iron-plate coat and conical cap with an axe; Balchoth wain-driver; Eastfold farmer; Lórien march-warden; Orc of the Misty Mountains in Balchoth pay.

## Arms and livery
Gondor: White Tree on black for the Steward's household; the Steward's plain white banner. Éothéod: mail, ash spears, round shields, a horse-tail standard; from 2510 the white horse on green. Balchoth: iron-plate coats, conical caps, axes and curved swords, ox-hide shields daubed red. **Inventing arms**: an Éothéod house paints a beast (boar, horse, wolf) on its shield in white or yellow; a Gondor captain a single charge from his land on two colours.


===== FILE: universe_generator_TA_2941-2942.md =====
# Middle-earth — generator: The Hobbit's Wilderland (TA 2941–2942)
type: universe | src: canon | last: s0000 | tags: generator, third-age, wilderland, lake-town, dale, erebor, mirkwood, beornings, naming, prices, settlements, npcs, heraldry

Era file of `universe_generator.md` (rules, peoples) and `universe_generator_world.md` (Shire and Bree tables hold for 2941). Timeline: `timeline_TA_2941-2942.md`.

## Who is around
- **2941.** The Shire comfortable and incurious; Bree on the Road; trolls in the Trollshaws; Rivendell; goblins under the High Pass at Goblin-town; Beorn alone in his hall; Wood-elves under Thranduil; spiders and the Necromancer's shadow in southern Mirkwood; Esgaroth trading under its Master, songs of the King under the Mountain sung and not believed; Smaug on the hoard; Dáin in the Iron Hills.
- **2942.** Smaug dead; Dale being cleared under Bard; Lake-town rebuilt on piles north of the burnt site; Dáin King under the Mountain, ox-trains from the Iron Hills; Beorn's men keep the High Pass and the Old Ford and take toll in kind; Dol Guldur empty; goblins thinned after the Five Armies.

## Names
- **Lake-men and Dale.** Northman Norse-Gothic: Bard, Bain, Brand, Girion, Ingvald, Sigrún (f) (canon: The Hobbit; Appendix A). Original: Brandulf, Aldmar, Haldred, Eirik the bargee, Thorvald, Ragnhild (f), Asvor (f), Ketil Netmender.
- **Beornings and Vale-men.** Grimbeorn, Grimwald; plain Northman (canon: Appendix A). Original: Hrodulf, Bera (f), Arnwald, Ulfgrim, Haldis (f).
- **Woodmen of Western Mirkwood.** Gothic: Vidumar, Athavulf, Gundila (f), Hathuwin.
- **Wood-elves.** Silvan in Sindarin form (Galion the butler, Thranduil, Legolas) (canon: The Hobbit). Original: Tauron, Lindorn, Faeron, Nimloth (f), Celon of the gates.
- **Dwarves of the Iron Hills and Erebor.** As `universe_generator.md` Dwarves; Völuspá ring (Dáin, Náin, Thorin, Balin, Dwalin) (canon: The Hobbit). Original: Lofar, Nýr son of Lofar, Hornbori, Skafi, Frerin the Younger, Gróa (f).
- **Goblins of the Misty Mountains.** As `universe_generator.md` Orcs; Great Goblin, Azog's line (Bolg). Original: Grubnak, Skrizz, Yagrat.

## The road and the moment
- **d6 a stranger met (2941):** 1 Wood-elf patrol on the Forest Road, 2 Lake-town bargee with a cask of Dorwinion, 3 Beorn in bear-shape or as a huge silent man, 4 goblin-band hunting with wargs, 5 Dwarf of the Iron Hills on the way west, 6 raft-elves floating barrels down the Forest River.
- **d6 a stranger met (2942):** 1 Iron Hills ox-train driver, 2 Dale labourer clearing rubble, 3 Beorning toll-man at the Old Ford, 4 Lake-town builder on new piles, 5 Elvish envoy to Erebor, 6 Dwarf mason bound for the Mountain's gate.
- **Rumours (2941):** the dragon is still alive and the Mountain smokes; the King under the Mountain will come back and the rivers run gold; the Necromancer's spiders are moving north; a party of Dwarves vanished in the forest; the Master of Lake-town keeps a hidden purse.
- **Rumours (2942):** the dragon was shot by Bard's black arrow; a halfling stole the Arkenstone; Thorin lies under the Mountain with the stone on his breast; the Master ran with the gold and starved in the Waste; Dale's bells will ring again.

## Prices
Lake-town reckons in silver pennies and copper bits of the Lake, Smaug's minted gold turning up from 2942 (canon: The Hobbit).
| Thing | Lake-town 2941 | Lake-town/Dale 2942 |
|---|---|---|
| Mug of ale | 1 copper | 1 copper |
| Room and supper | 2 pennies | 1 penny |
| Cask of Dorwinion | 20 pennies | 15 pennies |
| Boat | 40 pennies | 30 pennies |
| Day's labour | 1 penny | 2 pennies (Dale rebuilding) |
| Sword | 30 pennies | 20 pennies (Iron Hills steel) |

Beorn's toll at the Old Ford and the High Pass: a share of goods, a sheep or a day's work. Elves and Dwarves of Erebor deal by weight and gift; Dáin pays for Dale's work in gold and iron.

## Settlements
- **Esgaroth street**: houses on piles over the Long Lake, a long bridge to shore, the Master's hall and market-place on the water; boats tied below.
- **Dale (2942)**: burnt stone houses, toppled towers, a few roofs mended, tents for labourers, Bard's banner.
- **Woodmen's clearing**: timber longhouses in western Mirkwood's eaves, a palisade against spiders and wolves.
- **Beorn's hall**: a long wooden hall in a ring of oaks and a thorn-hedge, animals for servants, bee-pastures.
- **Thranduil's halls**: a cave-hall behind a bridge and magic doors, cellars over the river, feasts in the glades.
- **Goblin-town**: tunnels and caves under the High Pass, forges, chains, the Great Goblin's throne-cave.

## Inns
Esgaroth: river-taverns by the bridge and the market-place, songs of the King under the Mountain sung over beer. Dale (2942): a field-kitchen for labourers. **Inventing one in Lake-town**: the sign is a fish, barrel or boat (the Silver Pike, the Dripping Oar); keeper a widow with a bargee son; fare smoked fish, rye bread, beer and Dorwinion.

## Stock folk
Raft-elf; Wood-elf gate-guard; Lake-town bargee; the Master's clerk with a ledger; Lake-town archer; Dale labourer; Iron Hills ox-driver; Beorning toll-keeper; Woodman spider-hunter; goblin with a warg; Bree innkeeper who saw Dwarves pass.

## Arms and livery
Dale: the black arrow and the bell; Bard's banner a black arrow on blue (2942). Lake-town: the Master's boat-badge, archers in leather and helms. Iron Hills Dwarves in knee-length ring-mail, pointed steel caps, mattocks, shields bossed with hammer and anvil; Durin's Folk crown, hammer, anvil and seven stars. Wood-elves in green and brown, bows and knives. Goblins with curved swords and black shields. Beornings: no livery, a bear-cloak or fur. **Inventing arms**: a Dale house a black bird or bell on a colour; a Lake-man a fish or oar.


===== FILE: universe_generator_TA_3017-3021.md =====
# Middle-earth — generator: the War of the Ring (TA 3017–3021)
type: universe | src: canon | last: s0000 | tags: generator, third-age, war-of-the-ring, shire, bree, gondor, rohan, naming, prices, settlements, npcs, heraldry

Era file of `universe_generator.md` (rules, peoples: Hobbits, Bree-folk, Gondor, Rohirrim, Dunlendings, Haradrim, Orcs) and `universe_generator_world.md`, whose tables (Shire/Bree, Gondor, Rohan prices; settlements; inns; stock folk; arms) are this era's default. Timelines: `timeline_TA_3017.md`, `timeline_TA_3018a.md`, `timeline_TA_3018b.md`, `timeline_TA_3019a.md`, `timeline_TA_3019b.md`, `timeline_TA_3019c.md`, `timeline_TA_3019-3021.md`.

## Who is around
- **3017, the hunt for Gollum.** Gollum caught in the Dead Marshes and taken to Thranduil; Aragorn and the Rangers on the Shire's eastern march; Gandalf reading in Minas Tirith, then at Rivendell; Denethor in the White Tower, Boromir at Osgiliath, Faramir in Ithilien; the Nine at Minas Morgul, Khamûl at Dol Guldur; Théoden failing, Gríma at his side, Théodred against Dunlendings in the Westfold, Éomer Third Marshal; Lotho buying farms and leaf; Sauron's horseman at Erebor and Dale asking after Hobbits; Beornings' toll at the Carrock.
- **3018–3019, the War.** Black Riders on the Road and in the Shire; the Fellowship; Isengard's war on Rohan; the siege of Minas Tirith and the Pelennor; the Black Gate; Easterlings at Erebor and Dale; Lórien and Thranduil assailed.
- **3019–3021, the return.** The King crowned; Ithilien resettled; Rohan rebuilding the Westfold; the Shire under Sharkey's ruffians until the Scouring (3019-15), then mending; Elves passing west on the East Road; Dwarves of Erebor working in Minas Tirith and coming to Aglarond (3020).

## Names of the moment
Gondor clerks and Citadel keepers Faeldir-style (original Hirvorn, Dervil, Berelach); Silvan wardens of Thranduil (Lindorn, original Thalhir, Gwaeren); Beornings (Grimbeorn, Grimwald, Brunhild, original Hrodgar); ruffians (Brannoc, Bill Ferny; original Lugo Squint, Hob Thorne, Gwyn the Black); Shire children after 3019 named Frodo, Rose, Merry, Pippin, Elanor.

## The road and the moment
- **d6 a stranger met on the East Road / in Eriador (3017–3018):** 1 Dwarf passing west with a pack, 2 squint-eyed Southerner at the Bree gate, 3 Ranger who says nothing, 4 Elves walking west to the Havens at night, 5 Bounder asking your business at the Bridge, 6 Black Rider asking for Baggins (3018 only; else a hobbit carter).
- **d6 in Gondor (3017–3019):** 1 errand-rider bearing the Red Arrow, 2 Lossarnach axeman marching to the City, 3 Ithilien ranger, 4 refugee from Osgiliath's ruins, 5 Pelargir sailor with Corsair news, 6 Citadel Guard off watch.
- **d6 in Rohan (3017–3019):** 1 éored on the Westfold, 2 Dunlending herdsman with an Isengard spear, 3 Gríma's man with a writ, 4 Orc-band out of the Wold, 5 widow of a fallen Rider, 6 refugee walking to Helm's Deep.
- **d6 after the war (3019–3021):** 1 Lossarnach mason bound for the City, 2 Dwarf of Erebor with tools for Minas Tirith, 3 Silvan Elf replanting Ithilien, 4 Shirriff in a feathered cap (twelve a Farthing from 3019-15), 5 Rider of the Mark carrying news to Dol Amroth, 6 ruffian fleeing south off the Greenway.
- **Rumours 3017:** something was caught in the Dead Marshes; Mordor is filling with Orcs and Haradrim; Lotho Pimple has more money than a Baggins should; a horseman in black asked at Erebor's gate for a ring.
- **Rumours 3018:** black riders asking for Baggins; Gandalf has not been seen since midsummer; Saruman has walls round Isengard; Boromir rode north to find a dream.
- **Rumours 3019:** the Dark Tower fell; a King came up from the sea in black ships; the Shire has a Chief and gatherers take everything; the King's men hang no one.
- **Rumours 3020–3021:** the King will rebuild Annúminas; the Elves are leaving; Master Samwise's trees grow a yard a year; Mr. Frodo is ill every Narquelië.

## Prices by year
- **3017–3018**: as `universe_generator_world.md`; Southfarthing leaf scarce in Bree, Lotho selling it south (2 pennies a pouch at Bree, 1420's leaf not yet grown).
- **3018 war**: Bree's starved pony at triple value, twelve pennies; Gondor grain laid up, a loaf a bit dearer each month; a Rohan horse not to be had at any price.
- **3019 Shire under Sharkey**: beer gone from the inns; leaf none; gatherers take a third of the harvest; a pass to travel the Shire costs a copper.
- **3020 return**: Shire beer a penny a mug; a pony two silver pennies; farm labour a copper a day; 1420 barley and ale prized for years. Gondor masons a tharni a day, wages raised by the rebuilding.

## Settlements of the moment
- **Shire village under the ruffians (3019)**: new brick sheds and wooden huts, a fenced lock-holes post, notices nailed on trees, smoke from Sandyman's new mill.
- **Minas Tirith (3019)**: lower circles emptied and burned, the Houses of Healing full, tents on the Pelennor.
- **Westfold steading (3019–3020)**: burned and re-roofed, Riders' widows ploughing, Ent-guarded fields toward Isengard.
- **Ithilien resettled (3020)**: Faramir's hall rising at Emyn Arnen; Silvan Elves in the woods; the White Company camped.

## Arms and livery of the moment
Tower Guard black and silver, from 3019 the King's Guard; Elessar's banner the White Tree, seven stars and crown on black; the White Company of Ithilien in green and silver under Beregond; Lossarnach axemen in black and grey; Lamedon green and silver; King's household knights of Rohan in gilded mail, gold-braided hair; Westfold riders with white horse-tail helms; Isengard Uruks with white-hand shields and S-rune helms; Cirith Ungol Orcs with the Red Eye; the Grey Company in grey cloaks with the silver star, on shaggy northern horses; Shirriffs a feather in the cap, Sharkey's Shirriffs a badge as well.


===== FILE: universe_generator_world.md =====
# Middle-earth — generator: prices, settlements, folk, arms
type: universe | src: canon | last: s0000 | tags: generator, prices, settlements, inns, npcs, heraldry, livery

Companion to `universe_generator.md` (names, invention rules). The tables below are the late Third Age default (Eriador, Gondor, Rohan, TA 2941–3021). Every other ready era's region has its own tables in its era file (`universe_generator.md` §Eras): Beleriand FA 472–473; Lindon and the Edain camps SA 1–32; Eregion, Lond Daer, Tharbad and Númenor SA 1500–1702; Gondor, Calenardhon and Rhovanion TA 2509–2511; Wilderland TA 2941–2942; the war years TA 3017–3021; the Reunited Kingdom FoA 1–2. Coin and how it is spoken: `systems/money.md`.

## Prices
Eriador: silver penny; copper farthing, four to the penny; a gold piece is twenty pennies and seldom seen. Gondor: castar = 4 tharni (canon: tolkiengateway Money); copper bits, eight to the tharni; a tharni buys what a Bree penny does, the City a third dearer.
| Thing | Shire/Bree | Gondor |
|---|---|---|
| Pint of ale or beer | 1 farthing | 1 bit |
| Hot meal | 2 farthings | 2 bits |
| Room and supper | 1 penny | 1 tharni |
| Stabling a night | 1 farthing | 1 bit |
| Pony | 4 pennies (canon: FotR "A Knife in the Dark") | 1 castar |
| Riding horse | 15 pennies | 5 castar |
| Wool cloak | 2 pennies | 2 tharni |
| Knife | 1 penny | 1 tharni |
| Sword | 20 pennies, rare | 6 castar |
| Pouch of Longbottom Leaf | 1 penny (Southlinch 2 farthings) | 2 tharni |
| Labourer's day | 1 penny | 1 tharni; a Guard 2 |
Rohan: no coin among the Rohirrim; worth is counted in horses and kine — a riding-horse four cows, a war-horse not sold to strangers, the Mearas never. A guest eats free in hall; a lord's gift is a horse, arms, a cup; foreign silver is weighed.

## Settlements
- **Hobbit village**: 30–60 holes and cottages on a hill and along a lane, a mill, an inn, a smithy; the head of the oldest family speaks for it; a Shirriff or two from the nearest Farthing post.
- **Bree-land hamlet**: Staddle or Archet scale, 100–200 Men and Hobbits, a dike or hedge, one inn or none, a gate shut at dusk; no lord.
- **Gondor fief town**: 1,000–3,000 souls under a lord's stone keep on a rise; walls, a market square, a ford or harbour; the lord's captain keeps the levy rolls.
- **Gondor beacon-hill or outpost**: a stone hut, firewood stacked under cover, a post-stable of fresh horses, 6–20 men changed each month under a sergeant; Gondor keeps fresh horses at every beacon (canon: RotK "Minas Tirith").
- **Rohan steading**: a long timber hall, byres and horse-paddocks inside a fence, 20–40 kin and hands; the householder rides with the éored of his Marshal.
- **Rohan burh**: earth bank and stockade on a hill, a mead-hall, a hythe on a river; 300–800 folk under the king's reeve or a Marshal (Aldburg, Edoras in little).
- **Dale or Lake-town street**: timber houses, carved and painted gables, boats tied below in Esgaroth; toymakers, smiths, river-men; the Master or the King's men keep order.
- **Dwarf hold-hall**: a gate in a cliff, a hall of pillars, forges below, 50–500 Dwarves of one house under its lord; strangers met in the gate-hall.
- **Elven refuge**: no walls, a hidden way in; guard on the borders, not the doors; 100–1,000 Elves under a lord; music at night.
- **Dunland hill-village**: round wattle huts in a ring-dyke, sheep and goats, 40–120 folk under a chief of the eldest kin; feud and old grudge against Rohan.
- **Harad or Umbar port quarter**: white walls, flat roofs, narrow stair-streets to the quays; ropewalks, slave-pens, chandlers; Corsair captains and a lord's harbour-master.
- **Orc hold**: caves or a ruined fort, filth and smoke, 50–500 Orcs under the strongest captain, wolves kennelled, a mess of stolen goods.

## Inns
Shire: Green Dragon (Bywater), Ivy Bush (on the Hobbiton–Bywater road), Golden Perch (Stock, best beer in the Eastfarthing), Floating Log (Frogmorton) (canon: FotR; RotK "The Scouring of the Shire"). Bree: the Prancing Pony; small alehouses in Staddle and Combe. Gondor: hostels by the City's first gate and in Pelargir for errand-riders and sea-folk. Rohan has no inns; a stranger asks at the hall. Dale and Lake-town: river-taverns.
- **Inventing one**: the sign is a beast or a thing with a colour or act (the Leaping Hart, the Red Kettle, the Drowned Bell); the landlord is a family man with a nephew and a hired lad; fare is bread, cheese, a joint, ale or beer; news is the price of the room.

## Stock folk
- **Shirriff**: hat-feather, slow, lists the rules he cannot enforce.
- **Bounder**: watches the Brandywine bridge, counts strangers.
- **Miller**: rich, sour, deals with any buyer.
- **Bree gatekeeper**: asks every name, remembers half.
- **Ranger of the North**: weathered, few words, knows the Road's dead.
- **Guard of the Citadel**: formal, proud, a son in the city.
- **Ithilien ranger**: green and brown, hunts Southrons on his own soil.
- **Rider of an éored**: blunt, horse first, a song for every grave.
- **Marshal's captain**: carries a grudge for a lost brother.
- **Dunlending herdsman**: speaks little Westron, remembers the Isen.
- **Corsair**: sells what he took to whoever is near.
- **Mûmak-handler**: soft to his beast, hard to everyone else.
- **Easterling of Rhûn**: helmed, oath-bound to his chief, curious.
- **Orc captain**: quarrels with the next captain, fears his master.
- **Uruk of Isengard**: boasts of the White Hand, scorns snaga.
- **Half-orc ruffian**: squint-eyed, sells Sharkey's orders (canon: RotK "The Scouring of the Shire").
- **Elven march-warden**: arrow first, question after.
- **Dwarf merchant on the East Road**: ironware for the Shire, hood and mattock, pays in silver.

## Arms and livery
- **Gondor**: white tree flowering on black, crown and seven stars above — the king's banner (canon: RotK "The Battle of the Pelennor Fields"); the Citadel Guard alone wear it, with winged mithril helms (`systems/arms-and-war.md`). The Stewards' banner is plain white (canon: Appendix A).
- **Elendil's line**: seven stars; Andúril bears seven stars between sun and crescent moon (canon: FotR "The Ring Goes South").
- **Dol Amroth**: silver swan-ship on blue (canon: RotK "Minas Tirith").
- **Rohan**: running white horse on green (canon: RotK "The Field of Cormallen").
- **Isengard**: white hand on black; the S-rune on Uruk helms (canon: TT "The Uruk-hai").
- **Mordor**: red Eye on black (canon: RotK "The Black Gate Opens").
- **Minas Morgul**: moon marred by a death's-head (canon: RotK "The Tower of Cirith Ungol").
- **Durin's Folk**: hammer and anvil, crown, seven stars; Fëanor's star beside them on Moria's west door (canon: FotR "A Journey in the Dark").
- **Rangers**: a silver rayed-star brooch on the left shoulder (canon: RotK "The Passing of the Grey Company").
- **Harad**: black serpent on scarlet, red banners (canon: TT "Of Herbs and Stewed Rabbit"; RotK "The Battle of the Pelennor Fields").
- **Inventing arms**: Gondor fiefs take one charge from their land (tower, ship, hill, oak, horse-head) on a field of two colours, never tree, crown or stars; Rohan's houses a beast or token on green, shield-painted; Dale a black arrow or bird; Enemy holds daub a crude mark of their master on shields.


===== FILE: universe_texture.md =====
# Middle-earth — texture
type: universe | src: canon | last: s0000 | tags: texture, companion-to-universe.md

Companion to `universe.md`; same law. Naming and invention: `universe_generator.md`. Place and system entries carry the deeper banks.

## Texture
- Second Age banks (Lindon, Lórinand, Eregion, Khazad-dûm, Númenor): `universe_texture_second-age.md`.
- **The Shire (TA).** Burrows and brick houses, six meals, pipe-weed grown since SR 1070 at Longbottom in the Southfarthing — Longbottom Leaf, Old Toby, Southern Star; Bree's Southlinch is poorer (canon: Prologue via tolkiengateway Pipe-weed). Birthdays: the celebrant gives presents, often mathoms; of age at 33; family heads and genealogy talk; Highday and afternoon half-holidays; stones thrown at trespassing beasts; weapons kept as trophies (canon: tolkiengateway Hobbits). Silver pennies; a pony about four, thirty a heavy loss to an innkeeper (canon: tolkiengateway Money, FotR "A Knife in the Dark").
- **Bree (TA).** East Road bending round Bree-hill inside a dike; the Prancing Pony three storeys, two wings running back to the hill, an arch with a lamp over the sign into a courtyard, hobbit rooms on the ground floor of the north wing, a common room with a log fire and lanterns on the beams; Men, Dwarves and Hobbits together; the Greenway south, north to Fornost; Archet nearby; Butterbur, Nob, Bob (canon: FotR via tolkiengateway The_Prancing_Pony).
- **Rivendell (SA 1697–).** Hidden in moor and foothill at a gorge of the Bruinen; pines above, a steep zigzag path down, oak and beech below; the Last Homely House, last refuge before the mountains; High Elves and the Heirs of Isildur; Narsil's shards kept after TA 1975; Bilbo retires there (canon: tolkiengateway Rivendell).
- **Lothlórien.** Mallorn trees, golden-leaved, the only ones east of the Sea, sown by Galadriel at Caras Galadhon; the Celebrant and Nimrodel; strangers blindfolded to the city; Silvan folk speaking Sindarin; time passes without decay under Nenya; Rohan's name for it is Dwimordene, "haunted valley" (canon: tolkiengateway Lothlórien).
- **Edoras and Meduseld.** A hall on a terrace atop the hill, roof that gleams like gold from afar, broad stair with stone guard-seats at the top step, doors at the north end on great hinges, painted carved pillars, tapestries of Eorl riding to the Field of Celebrant, a floor of many-coloured stone with runes, a long central hearth under a smoke-louver, high eastern windows, three steps to a dais and a golden chair facing the doors (canon: TT "The King of the Golden Hall" via tolkiengateway Meduseld). Horses in everything; cavalry in éoreds; oral tradition and song, no written literature; runes of the Mark; Béma honoured, no temples (canon: tolkiengateway Rohirrim).
- **Minas Tirith.** Seven walled tiers cut into the Hill of Guard, the Citadel 700 feet above the plain; gates facing alternately east, south-east, north-east so the road winds, tunnelling five times through a rock keel; the outer wall dark and hard like Orthanc's stone; Court of the Fountain and the Tower of Ecthelion; the White Tree dead from Belecthor II's day until the sapling of TA 3019; Rath Dínen behind the door Fen Hollen; Houses of Healing and stables on the sixth level; townlands to the Rammas Echor (canon: RotK via tolkiengateway Minas_Tirith). Coin: castar and tharni (canon: tolkiengateway Money).
- **Elvish provision.** Lembas: brown outside, cream within, keeps months wrapped in leaves, made only by Elven women, held by a queen, given to Men only as a rare favour (Melian to Beleg for Túrin); Orcs and Gollum will not touch it; cram is the Dwarves' and Dale's poorer kind; Dúnedain carried a waybread and a cordial (canon: tolkiengateway Lembas, citing PoMe, Silm, UT).
- **Dwarves.** Earth-bread roots, coffee known, no dogs, no willing riding, no farming, burial in stone, Aulë called Mahal; war-cry in Khuzdul; iglishmêk hand-speech (canon: tolkiengateway Dwarves).
- **Orcs.** Raid for food and slaves, share with Wargs, ride wolves; split into feuding tribes without a master; black blood (canon: tolkiengateway Orcs).
- **Nazgûl.** Black cloaks to the boots; a cry full of horror; fear that makes brave men drop their swords; animals will not bear them save Mordor-bred horses and the winged beasts; the Black Breath sickens and kills (canon: tolkiengateway Nazgûl).
- Deeper banks (First Age Beleriand, Númenor, Khazad-dûm, Mirkwood, Erebor and Dale, Mordor) belong to their place entries.


===== FILE: universe_texture_second-age.md =====
# Middle-earth — texture, the Second Age
type: universe | src: canon | last: s0000 | tags: texture, second-age, lindon, lorinand, eregion, khazad-dum, numenor, companion-to-universe.md

Companion to `universe_texture.md` and `universe.md`; same law.

## Texture
- **Lindon (SA).** Gil-galad's pillared hall at Forlond on its headland, the blue banner with white stars; Círdan's grey quays and ship-sheds at Mithlond, white swan-prowed ships under one square sail, crews singing at the halyards, timber seasoning in the ponds; Harlond's timber market and grain barges; beech-woods, salt meadows, sea-mist mornings, gulls; harps at evening, Quenya at Forlond, Sindarin elsewhere; no coin among Elves, Númenórean silver at the south quays; the Tower Hills a beacon and a turf camp, the white towers not yet raised; three weeks' ride east to Ost-in-Edhil (`places/lindon.md`, `places/grey-havens.md`).
- **Lórinand (SA).** Green oak and beech, not yet golden: Galadriel's forty young mallorn on the hill in the Egladil the only gold in the wood; Amdír's long timber hall under beeches in the Naith, fire-pit and carved vines; Silvan round-houses on the ground, watch-platforms in the oaks, Amroth's high talan the first house in the branches; bow and hound, fishing the Celebrant, clearings of grain toward Anduin; Dwarf iron traded down the Dimrill Dale; Silvan speech in the woods, Sindarin at court; strangers met at the Nimrodel and brought to the King unblindfolded (`places/lothlorien.md`).
- **Eregion (SA).** Holly hedges along every road and wall, league-stones on the paved high road east beside the Sirannon; heather uplands, orchards and barley in the valleys, long white houses with blue-slate roofs, stone bridges over fast water (Glanduin, Sirannon). Ost-in-Edhil on its terraced hill: grey Dwarf-laid ring wall, the East Gate to the Doors, the Water-gate quays, the Dwarves' Stonehouses, and on the crown the House of the Mírdain — forty white steps, forge-smoke from bronze cowls, hammers before dawn. Quenya at the crown, Sindarin in the streets, Silvan songs at the quays; masters with a mithril wrist-band, apprentices with bound fingers; lesser rings on many hands in 1500; work marked with a maker's tengwa and the House's star. Gifts not coin; Dwarf pony-trains daily; Celeborn's beech-house by the Glanduin, aloof (canon: TG Eregion; UT; FotR).
- **Khazad-dûm (SA).** The Doors of Durin open dawn to dusk under mailed doorwardens, two holly trees at the cliff-foot, the Stair Falls loud beside the road; inside, two hundred steps up, then lamplit passages carved with knotwork and runes, warm air smelling of stone and smoke, hammers ringing through the halls, a week's walk to the East-gate. Hoods of every colour, forked and belted beards, mithril worth ten times gold showing at a lord's cuffs. Guests given a lamp and a guide; Men rare and watched; Elves of Eregion greeted by name; Durin III's hall of stone trees and crystal lamps on the Second Level. Khuzdul never in a stranger's hearing (canon: FotR "A Journey in the Dark"; App. A).
- **Númenor (SA).** Pale stone towns and white-walled farms, gold on roof-ridges, blue-and-gold for royal ceremony `(rop)`; tall grey-eyed dark-haired folk in long belted tunics of white, sea-grey or blue, cloaks pinned at the right shoulder, women's hair in silver nets, Venturers in sea-green with the silver bough. Sound: adzes and mallets in the yards, gulls, bells on the harbour beacons, Adûnaic in the street, Sindarin among lords, Quenya only in law and prayer. Smell: pitch and sawn oak, salt, oiolairë at the harbours, laurinquë and the Nísimaldar's fragrant trees in the west. Food: white wheat bread, Hyarnustar wine, Emerië mutton and cheese, fish of Nindamos, apples and honey; the guest takes the first cup. Ceremony: the Three Prayers on the Meneltarma in silence, the people in white; the green Bough of Return on a departing prow; the King's Heir proclaimed at a feast in Armenelos; Eressëan ships met on the quay in silence (canon: UT "Description of the Island", "Aldarion and Erendis"; `factions/numenor.md`).
- **Númenor in the last days (SA 3262–3319).** The same pale towns grown richer and darker: gold everywhere, tombs and embalmers' shops, the King's Men in black, scarlet and gold, Adûnaic only and Elvish a crime; feasts and drinking against the fear of death. From 3285 the Temple on Armenelos's hill, its dome black with smoke, the smell of burning carried on the west wind; Faithful taken at night. The Meneltarma's path overgrown. Rómenna the Faithful's quarter: grey cloaks, low voices, Sindarin behind doors, ships fitted quietly (`places/armenelos/sa-3262.md`, `places/romenna/sa-3262.md`).
- **The Realms in Exile (SA 3320–3429).** New white stone everywhere, scaffolds and quarries; Osgiliath's bridge and Dome of the Stars, Minas Ithil white under the moon with the young Tree before Isildur's house, Minas Anor gold at sunrise; Annúminas's towers on Evendim; the Stones in their high chambers. Exiles who remember Númenor teach its crafts to Men of the land; Sindarin the speech of the lords, Westron forming in the markets.
- **The Alliance's war (SA 3429–3441).** Imladris full to its hills with tents and forges, three years of drill; the march down Anduin, Elvish and Mannish banners together; Dagorlad's dust and the Marshes' reeds; seven years on the ash of Gorgoroth, water hauled by wagon, rations short, the Tower's shadow at every hour, Orodruin's red light at night.

