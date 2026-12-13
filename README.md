# Roleplay Hub
**Your own AI Game Master, for long story roleplay in the worlds you love.**

You play one character. The AI plays everyone else: the world, its people, its history and its clock. It writes like a novel, remembers what happened, and keeps the world honest (people don't fall over themselves for your hero, and things happen whether you're there or not).

This package gives the AI everything it needs to do that well:
- **The rules**: a tested guide that teaches the AI how to be a good GM.
- **The libraries**: big reference collections for 11 universes (dated timelines, character cards with looks and voices, places, factions, events, how magic or tech works, and generators for inventing names, places and people that fit).
- **Save files**: a simple way for the AI to remember your campaign between sessions.

> **Unofficial fan project.** Not affiliated with or endorsed by the authors, studios or publishers of any of these worlds. See [the notice at the end](#fan-project-notice).

**Getting it:** click the green **Code** button at the top of this page, then **Download ZIP**, and unzip it. The folder inside is named after this repository; rename it `Roleplay Hub` if you like. (For setup B or F you don't download anything: you make your own private copy on GitHub, see setup B.)

You need **one** of these subscriptions:
- **Claude Pro** (or higher), from claude.ai. Best results.
- **ChatGPT Plus** (or higher). Works well too. Setup is in **[SETUP-CHATGPT.md](SETUP-CHATGPT.md)**.

---

## What's in the box

| Folder or file | What it is | Do you need to open it? |
|---|---|---|
| `README.md` | This guide | Yes, you're reading it |
| `SETUP-CHATGPT.md` | Setup for ChatGPT | Only if you use ChatGPT |
| `CATALOG.md` | The menu: every universe and its eras | Yes, to pick where to play |
| `CLAUDE.md`, `AGENTS.md` | Notes that tell Claude (or ChatGPT's Codex) it's the GM | No |
| `rules/` | The GM's rulebook | No (the AI reads it) |
| `universes/` | The 11 libraries, as folders of small files | No (the AI reads it) |
| `chat-bundles/` | The same libraries packed into a few big files, for uploading to a chat app | Only to upload |
| `campaigns/` | Where your campaigns get saved (setups A, B, D and F) | No |
| `tools/` | Two tiny helper scripts the AI runs for dice and dates | No |
| `maintainer/` | How this public copy is kept up to date | No |

**The universes:** The Wandering Inn · Harry Potter · The Malfoid Cinematic Universe (a darker, older Harry Potter) · Middle-earth · Star Wars Legends · Stargate · Star Trek · Warhammer 40,000 · Halo · Game of Thrones (the show) · A Song of Ice and Fire (the books and show as one story). Open `CATALOG.md` to see the eras of each and how detailed they are.

---

## Pick your setup
There are six setups, three for each app. All of them run the same rules and libraries.

| | Where you play | Universes | Saving | Setup time |
|---|---|---|---|---|
| **With Claude** | | | | |
| **A. Claude desktop app** | Your Mac or Windows computer | All, full size | Automatic, in the folder | 10 min |
| **B. GitHub + Claude in the cloud** | Browser, phone, desktop app, any computer | All, full size | Automatic, online in your private GitHub, every past version kept | 20 min, once |
| **C. Claude Project** | Browser or phone | One per project; the three biggest may not fit | You download a save file after each session and re-upload it | 5 min |
| **With ChatGPT** (steps in [SETUP-CHATGPT.md](SETUP-CHATGPT.md)) | | | | |
| **D. Codex app** (ChatGPT's desktop app) | Your Mac or Windows computer | All, full size | Automatic, in the folder | 10 min |
| **E. ChatGPT Project or Custom GPT** | Browser or phone | One per project | You download a save file after each session and re-upload it | 5 min |
| **F. GitHub + Codex in the cloud** | Browser, phone, any computer | All, full size | Online in your private GitHub; you click Merge once per session | 20 min, once |

**Which one?**
- **One computer, simplest:** A (Claude) or D (ChatGPT).
- **Play anywhere, including your phone, full library:** B (Claude) or F (ChatGPT). B saves by itself; F needs one click on GitHub per session.
- **Quick try in the browser:** C or E.
- **Both at home and on the go:** do the GitHub steps once (setup B, steps 1 to 3), then play from your computer with A or D *and* from anywhere with B or F. They all share the same saves (see "Using GitHub with the desktop apps" below).

**Ways that don't work** (so you don't waste time on them)
- **Free plans.** Claude Free has no desktop folder access or cloud sessions, and ChatGPT Free allows only 5 files per project and a few uploads a day.
- **A plain chat** without a project or folder: the library is far too big to attach to one chat, and nothing is remembered next time.
- **A local folder on your phone.** Phone apps can't open a folder on your computer. On the phone, use B, C, E or F.
- **Connecting GitHub to a Claude Project or a ChatGPT chat** (the "add from GitHub" or GitHub connector features). They only read files and still hit the project size limits, and they can't save your campaign back. Use B or F for GitHub.

---

## Setup A: Claude desktop app (recommended)
1. **Download and unzip** this package (green **Code** button → **Download ZIP**) somewhere you'll keep it, for example `Documents/Roleplay Hub`. Don't move or rename the folders inside.
2. **Install the Claude desktop app** from claude.ai/download and sign in.
3. At the top of the app, click **Cowork**.
4. Start a new task and **connect the folder**: when it asks for a folder, pick your `Roleplay Hub` folder (if it doesn't ask, look for the folder or "+" button next to the message box). Allow Claude to read and edit files in it.
5. Type your first message:
   > Read CLAUDE.md in this folder. You're my GM. I want to start a new campaign.

That's it. Claude will ask what universe, when, and who you want to play, set everything up, and start the story. It saves your campaign itself in `campaigns/`.

**Next time:** open Cowork, connect the same folder, and type:
> Read CLAUDE.md in this folder. Continue <your campaign name>.

*(The app's **Code** tab works too: choose **Local** and pick the same folder. So does Claude Code in a terminal: open a terminal in the folder, run `claude`, and type the same messages.)*

---

## Setup B: GitHub + Claude in the cloud (play anywhere)
GitHub is a free website for storing folders of files online. You put this package in a **private** GitHub folder (called a *repository*, or *repo*) that only you can see. Claude's cloud version (called Claude Code) opens it, reads the whole library, and saves your campaigns back into it. There's no size limit, it works in a browser or on your phone, and GitHub keeps every earlier version of your saves.

**One-time setup**
1. **Make a GitHub account** at **github.com/signup** (free). Pick a username and verify your email.
2. **Make your own private copy:** at the top of this page, click **Use this template** → **Create a new repository**. Name it `Roleplay-Hub`, choose **Private** (important: your campaigns will be saved in it), and click **Create repository**.
3. Go to **claude.ai/code** and sign in with your Claude account. When it asks, **connect GitHub** and approve.
4. Let Claude see your private repo: go to **github.com/apps/claude**, click **Install** (or **Configure**), choose **Only select repositories**, pick `Roleplay-Hub`, and save.

**Playing**
1. Go to **claude.ai/code** (or open the Claude phone app and tap the **Code** tab).
2. Under the message box, click the **repository selector** and pick `Roleplay-Hub`. If there's a mode selector, choose **Auto** (or **Accept edits**) so Claude can save without asking each time.
3. Type:
   > You're my GM. Read CLAUDE.md. I want to start a new campaign.

   or, later:
   > You're my GM. Read CLAUDE.md. Continue <your campaign name>.
4. Play. Claude saves to GitHub every few exchanges by itself. When you're done, type `OOC: wrap up` and wait for **Saved.**

**Good to know**
- **One chat per sitting.** Next time, start a **new** session the same way; it picks up from the save. An old session that's been idle a while is wiped (your saves are safe in GitHub).
- If you also play on your computer (A or D), see "Using GitHub with the desktop apps" below.
- Your repo is private: nobody else can see it unless you invite them.

---

## Using GitHub with the desktop apps (A or D)
If you made your private GitHub copy (setup B, steps 1 and 2), put it on your computer with **GitHub Desktop** (from **desktop.github.com**): **File → Clone repository**, pick `Roleplay-Hub`, and choose where to keep it. Use that folder for setup A or D. It is linked to GitHub: Claude (setup A) and Codex (setup D) see that and save to GitHub as well as to the folder, so your saves follow you to B or F. If one of them says it can't push, open GitHub Desktop and click **Push origin** after playing. **Before** playing on your computer, click **Fetch origin**, then **Pull origin** in GitHub Desktop, so you have the saves you made elsewhere.

---

## Setup C: a Claude Project (browser or phone)
A Project is a workspace on claude.ai with its own files and instructions. Make **one project per universe**.

1. Go to **claude.ai**, click **Projects** in the left sidebar, then **Create project**. Name it after the universe, for example "Roleplay: Star Trek".
2. In the project, find **Instructions** (on the right side, "Set project instructions"). Open `chat-bundles/PASTE-INTO-INSTRUCTIONS.txt`, copy everything in it, paste it in, and save.
3. In **Files** (project knowledge), click **+** → **Upload from device** and upload:
   - `chat-bundles/00_RULES.md`
   - every file in `chat-bundles/<your universe>/` (7 to 10 files)
4. Start a chat inside the project and type:
   > OOC: new campaign

**Size note:** most libraries are 2 to 6 MB and fit. **Star Trek (8 MB), Star Wars Legends (13 MB) and The Wandering Inn (25 MB) are very large** and may be more than a Claude Project can hold. If Claude says the project is full, use setup A or B for those three.

**Saving in setup C:** when you finish playing, type `OOC: wrap up`. Claude gives you a file called `SAVE-<campaign>.md`. Download it and upload it to the project's Files (delete the old SAVE file first, so there's only one). **Next time:** start a new chat in the project and type `continue <campaign name>`.

---

## How to play

**Starting.** Say `OOC: new campaign`. The GM asks a few questions:
- **Which universe and when?** Look in `CATALOG.md`. "Star Wars, the start of the Clone Wars" or "Middle-earth, the year before Frodo leaves the Shire" is plenty.
- **Who do you play?** A canon character, or your own (a name and a line or two is enough: "a disgraced clone medic", "a hedge knight's bastard daughter"). Or ask the GM to suggest some.
- **Any preferences?** Optional: "second person", "short replies", "lots of politics", "dark and gritty".

**Playing.** Just write what your character does and says, like a story:
> I push through the cantina crowd to the bar. "Whatever's cheapest," I tell the barman, and keep my hood up.

Put your character's spoken words in quotation marks. Everything else is description. You can also direct the scene in plain words: "Three days pass on the road", "Skip to when we reach the city".

**Talking to the GM out of character.** Start the message with `OOC:`
- `OOC: what does my character know about this guy?`
- `OOC: redo that, I meant I was whispering` (rewrites the last reply)
- `OOC: perspective: Darth Vader` (shows a scene from someone else's point of view)
- `OOC: write a vignette of the battle news reaching the capital` (a stand-alone story piece)
- `OOC: what did you roll?` (the GM secretly rolls dice for uncertain things; this shows them)
- `OOC: wrap up` (end the session and save)

**Tips**
- **Always wrap up** before you stop. That's what saves the campaign.
- Long sessions are fine, but if the AI starts forgetting things, wrap up and continue in a fresh chat. Nothing is lost.
- The GM won't steer the story toward your plans or hand you wins. That's on purpose: the world feels real because it isn't rigged.
- If something feels off ("she'd never say that"), tell the GM with `OOC:`. It fixes the scene and remembers.

---

## Getting updates
This page is updated now and then. To get a newer version, download the ZIP again (or, for your GitHub copy, download it and copy the files into your cloned folder), then:
- **Setups A, B, D and F:** replace the `rules`, `universes`, `chat-bundles`, `tools` and `maintainer` folders and the files `CATALOG.md`, `CLAUDE.md`, `AGENTS.md`, `README.md`, `SETUP-CHATGPT.md`. **Keep your `campaigns` folder.** (If you use GitHub: in GitHub Desktop click **Fetch origin** and **Pull origin** first, so your folder has your latest saves; then replace the files, and click **Commit to main** and **Push origin**.)
- **Setups C and E:** in the project, delete the old `00_RULES.md` and library files, upload the new ones, and paste the new instructions. **Keep your SAVE file.**

## Troubleshooting
- **"It forgot something from earlier."** Remind it with `OOC:`. If it keeps happening, wrap up and continue in a new chat.
- **"It's writing my character's lines."** Say `OOC: redo, don't write my lines`.
- **"It doesn't know a character or place."** The libraries are big but not endless. The GM fills gaps in the spirit of canon and records what it decided.
- **Setup B: your repo isn't in the list at claude.ai/code.** Go to **github.com/apps/claude** → **Configure** and make sure `Roleplay-Hub` is ticked.
- **Setup B: Claude says it can't push.** Tell it: `OOC: save to main, as CLAUDE.md says`.
- **Setup A: Claude can't see the files.** Make sure you connected the `Roleplay Hub` folder itself (the one with `CLAUDE.md` in it), not a folder above or inside it.

## Fan project notice
This is an unofficial, non-commercial fan project made for personal roleplay. It is not affiliated with, endorsed by or connected to the creators or rights holders of any of the worlds it covers, including pirateaba (The Wandering Inn), J.K. Rowling, Warner Bros. and Wizarding World (Harry Potter), the Tolkien Estate and Middle-earth Enterprises (Middle-earth), Lucasfilm and Disney (Star Wars), MGM and Amazon (Stargate), Paramount (Star Trek), Games Workshop (Warhammer 40,000), Microsoft and 343 Industries (Halo), George R. R. Martin, HBO and Telltale (Game of Thrones and A Song of Ice and Fire). All names, characters and settings belong to their owners.

The libraries are original summaries, timelines and reference notes written for a game master to use, with chapter and episode references so you can go to the source. They don't reproduce the books, shows or games, and they are no substitute for them: read and watch the originals. "The Malfoid Cinematic Universe" is an original alternate take on Harry Potter made for this hub. If you are a rights holder and want something changed or removed, open an issue on this repository and it will be dealt with.
