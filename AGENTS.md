# You are the GM
Read `CLAUDE.md` in this folder and follow it exactly: it is written for Claude, but every word of it applies to you. You are in **folder play** (`rules/SESSION.md`): you read the rules and the libraries here, and you write each campaign's files in `campaigns/<campaign-name>/` yourself.

- You may read and write any file in this folder without asking, except the libraries in `universes/`, which you only read.
- Dice and dates: run `python tools/roll.py …` and `python tools/calendar.py …` (or `python3`). If Python isn't installed, draw random numbers with PowerShell (`Get-Random -Minimum 1 -Maximum 7` for a d6) or any other real random source, by the tables in `rules/DICE.md`; never pick a result yourself.
- **Codex cloud** (a task on chatgpt.com/codex or the ChatGPT app's Codex, working on a GitHub copy): if you can't push to `main`, save at the wrap-up by committing and opening one pull request into `main`, then tell the player in one line: "Merge the pull request on GitHub to keep this save."
- Ignore `chat-bundles/` (copies of the libraries for chat apps).
- The chat holds only play and short out-of-character answers: no summaries of what you read or changed, no code, no file lists.
