# Imperial dating
type: system | src: canon | last: s0000 | tags: dating, calendar, imperial date, administratum, astropath, warp, time slip, chronometer
one-line: how the Imperium writes a date (check number, fraction, year, millennium), how it converts to the Terran ledger date, and how the warp makes every date doubtful

## How it works
- **The form.** An Imperial date is four fields: check number, year fraction, year of the millennium, millennium, written `0.087.005.M31` (in ledgers often run together, `0087005.M31`). The Administratum keeps it; every Imperial record, log, writ and tombstone is dated this way (canon: Lexicanum Imperial Dating System).
- **Year and millennium.** `005.M31` is the fifth year of the thirty-first millennium: Terran year 30005. Absolute year Y = (millennium − 1) × 1000 + year. Year 000 is the first year of a millennium: `000.M42` is 41000, and the year before it is `999.M41`, 40999.
- **Fraction.** The Terran year of 365 days is cut into 1,000 equal fractions, numbered 001 to 000 (the last fraction is written 000). One fraction is about 8 hours 46 minutes; a day is a little under three fractions. A day's fraction is its day of the year × 1000 ÷ 365, rounded down; the year's last day is 000.
- **Check number.** The first digit says how far the date can be trusted, by its link to Terra's clock. 0 and 1 are dated inside the Sol System; each step up is one more remove from Terra. A soldier's death on a frontier world carries 4 to 7; a chronicle of the Age of Strife carries 9.
- **Ledger months.** Terra, the Administratum, the Navy and fleet logs also keep the Terran ledger months (January to December, calendar.json), used for long spans and fleet orders. Worlds keep their own days, seasons and local years; an Imperial official dates in Imperial form and a local in local form.
- **Warp slip.** A ship in the warp keeps its own chronometers, which drift against Terra's: a voyage of a month in calm warp gains or loses a few days; a storm passage can lose weeks or years. On translation the ship's Astropath requests the date from the nearest relay and the logs are corrected; until then the ship's date carries check 7 or worse. A worn veteran may be decades younger than his birth date says. In the Heresy the Ruinstorm (30006–30011) cut the eastern Imperium off from Terran time; Ultramar dated by Macragge's own reckoning. By M42 the Great Rift has done the same for all of Imperium Nihilus: its worlds keep local dates and their Imperial dates carry 7 to 9.

## Rendering
Scene headers carry the ledger date with the year in Imperial form: `1 February 005.M31`. The full Imperial date `0.087.005.M31` is the in-world written form. Characters say the date rarely and in full only in formal speech (`On the eighty-seventh fraction of the fifth year`) or log entries; soldiers count days, watches and warp jumps. A Navy log line: `Translation complete. Chronometer corrected by relay at Hydraphur: we lost eleven days in the Immaterium.` A frontier record reads `7.402.998.M41`, and an Inquisitor notes the 7.

## Tables

| check | meaning |
|---|---|
| 0 | Terran: dated on Terra |
| 1 | Sol System |
| 2 | direct astropathic contact with Terra at the time |
| 3 | indirect contact: relayed through one or more astropaths |
| 4 | corroborated: dated by a world itself in contact (check 2–3) |
| 5 | sub-corroborated: dated by a world dated at check 4 |
| 6 | non-referenced: local calendar, within a year |
| 7 | approximation: within ten years |
| 8 | speculative: best guess, within a century |
| 9 | approximation of an approximation: legend, chronicle |

| ledger date | fraction | | ledger date | fraction |
|---|---|---|---|---|
| 1 January | 002 | | 1 July | 498 |
| 1 February | 087 | | 1 August | 583 |
| 1 March | 164 | | 1 September | 668 |
| 1 April | 249 | | 1 October | 750 |
| 1 May | 331 | | 1 November | 835 |
| 1 June | 416 | | 1 December | 917 |
| | | | 31 December | 000 |

Fraction back to ledger day: day of year = fraction × 365 ÷ 1000, rounded up (087 → day 32 → 1 February).
