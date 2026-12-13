# Refreshing this public copy
For the maintainer only; players can ignore this folder. This repository is a snapshot. It changes only when the maintainer asks for a refresh, and nothing updates it automatically.

**The one ask:** give Claude a session with both this repository and the source hub checked out, and say "refresh the public hub". Claude then follows the steps below.

## Steps
1. **Get both copies up to date.** This repository on `main`, and the source hub on its `main`.
2. **Run the refresh** from this repository's folder:
   ```
   python3 maintainer/refresh.py <path-to-source-hub>
   ```
   It brings the libraries in `universes/` up to date (files unchanged since the last refresh are left alone, so hand edits here survive), rebuilds `chat-bundles/`, and prints an audit. To add a universe, append `--add <slug>`; to remove one, `--drop <slug>`. `--audit-all` audits every library file instead of only the changed ones.
3. **Work through the audit.** Every flagged line is fixed here or confirmed harmless. Nothing from the maintainer's own campaigns goes in: no player characters, campaign events, saves, logs, session notes or examples drawn from play; a canon namesake (Talia Kallinad, Star Trek's Traveler) is fine. No personal details or machine paths. No long passages copied from the books, serials, shows or games: summaries, timelines and short quotations only.
4. **Bring the hand-kept files up to date**, in plain words for a newcomer:
   - `rules/` (GM.md, SESSION.md, DICE.md, SAVE-TEMPLATE.md): carry over changes to the source hub's GM guide and session procedure since the last refresh, kept player-neutral (no campaign names, no examples from the maintainer's play) and written for both folder play and chat play.
   - `CATALOG.md`: from the source hub's catalog of universes. Each era says *Full detail*, *Ready*, *Outline* or *Not covered* in words, no symbols, and nothing from the source catalog's list of campaigns being played.
   - `README.md` and `SETUP-CHATGPT.md`: the list of universes and anything that changed for the player. Keep the fan project notice.
5. **Run the refresh again** so `chat-bundles/00_RULES.md` picks up the new rules and catalog.
6. **Check once more** that no file outside `campaigns/README.md` sits in `campaigns/`, then commit as `Refresh <YYYY-MM-DD>` and push to `main`.
