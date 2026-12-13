# Setting it up with ChatGPT
Everything in `README.md` about *how to play* works the same with ChatGPT. This page is only the setup.

You need **ChatGPT Plus** (or higher). There are four ways:
- **Option 1, the Codex app** (setup D in the README): ChatGPT's desktop app for Mac and Windows. It reads the whole package folder on your computer, every universe at full size, and saves your campaigns there by itself. Best if you play at your computer.
- **Option 2, a ChatGPT Project** (setup E): in the browser or phone app, one universe per project, with a save file you re-upload.
- **Option 3, a Custom GPT** (setup E): like a project, but the save file is attached at the start of each chat.
- **Option 4, GitHub + Codex in the cloud** (setup F): the full library online in your own private GitHub, played from the browser or the ChatGPT phone app.

---

## Option 1: the Codex app (full library, on your computer)
Codex is OpenAI's app for working with the files in a folder. It comes with ChatGPT Plus. Here it plays GM straight from the package folder: no uploading, no size limits, and it writes your saves itself.

1. **Download and unzip** this package (green **Code** button → **Download ZIP**) somewhere you'll keep it, for example `Documents/Roleplay Hub`. Don't move or rename the folders inside.
2. **Install the app:** go to **learn.chatgpt.com/docs/quickstart** and download the app for your system (Mac or Windows; on an older Intel Mac pick the Intel build). Open it and **sign in with your ChatGPT account**.
3. **Open the folder:** choose **Open folder** (or create a project) and pick your `Roleplay Hub` folder, the one with `AGENTS.md` in it. Make sure the work is **Local** (on your computer), not Cloud.
4. In the dropdown at the top, select **Codex**. If it asks what it may do, allow it to **edit files in this folder**.
5. Start a new thread and type:
   > You're my GM. Read AGENTS.md. I want to start a new campaign.

It reads its instructions from `AGENTS.md`, sets up your campaign in the `campaigns` folder, and starts the story. When you're done, type `OOC: wrap up` and wait for **Saved.**

**Next time:** open the app, open the same folder, start a new thread, and type:
> You're my GM. Read AGENTS.md. Continue <your campaign name>.

**Good to know**
- Codex is built for programming, so the first time it may list what it read or offer to "make changes". Just reply in play; if it keeps chatting about files, say `OOC: only play in the chat, as AGENTS.md says`.
- Dice: it rolls with Python if your computer has it, otherwise with Windows' own random numbers. You don't need to install anything.
- **Codex CLI** (for people comfortable with a terminal) works the same: install it, run `codex` inside the `Roleplay Hub` folder, and type the same messages.
- The app's **Work** mode can open the folder too. Codex mode is the one that reads `AGENTS.md` by itself, but the first message above tells either mode to read it.
- **Using git:** if you made your private GitHub copy and cloned it (README, setup B, steps 1 and 2, and "Using GitHub with the desktop apps"), Codex saves to GitHub too, so your saves are shared with option 4. Details in the README under "Using GitHub with the desktop apps".
- Plus includes a usage allowance for Codex. If you hit the limit, it tells you when it resets; your campaign is safe in the folder.

---

## Options 2 and 3: what you'll upload
All the files you need are in the `chat-bundles` folder:
- `00_RULES.md`: the GM's whole rulebook in one file. Upload it to every project.
- `PASTE-INTO-INSTRUCTIONS.txt`: the text you paste into the instructions box. Don't upload it.
- One folder per universe with 7 to 10 library files. Upload the folder of the universe you want to play.

**Limits** (OpenAI's numbers as of December 2026): a Plus project holds **25 files**, a custom GPT **20 files**; each file can be up to 512 MB and 2 million tokens; you can upload 80 files every 3 hours. One universe is 8 to 11 files with the rules, plus one save file per campaign, so you're well inside the limits. The library files were split so none comes close to the per-file cap. Use **one project per universe**.

---

## Option 2: a ChatGPT Project
1. Go to **chatgpt.com**. In the left sidebar, hover over **Projects** and click the **+** (New project).
2. Name it after the universe, for example "Roleplay: Game of Thrones". If it offers a memory choice, pick **Project-only memory** (so your other chats don't leak into the story). Click **Create project**.
3. Open the project, click the **•••** menu in the top right → **Project settings**. Open `chat-bundles/PASTE-INTO-INSTRUCTIONS.txt`, copy all of it, paste it into **Instructions**, and save.
4. Add the files to the project (the **Add files** button on the project page, or drag them in; up to 10 at a time):
   - `chat-bundles/00_RULES.md`
   - every file in `chat-bundles/<your universe>/`
5. Start a new chat **inside the project**. Pick the strongest model you have (a "Thinking" model writes better and follows the rules more closely). Type:
   > OOC: new campaign

**Saving:** when you stop playing, type `OOC: wrap up`. ChatGPT gives you a file called `SAVE-<campaign>.md` (if it shows the save as text instead, copy it into a text file with that name). Add it to the project's files, and delete the old SAVE file if there is one, so there's only ever one per campaign.

**Next time:** start a new chat inside the project and type `continue <campaign name>`.

---

## Option 3: a Custom GPT
Good if you want a "Game Master" you can pick from the sidebar. The catch: a GPT's files are fixed, so you attach your save file at the start of each chat.

1. Go to **chatgpt.com/gpts** → **+ Create**, then the **Configure** tab.
2. **Name:** for example "GM: Star Trek". **Instructions:** paste all of `chat-bundles/PASTE-INTO-INSTRUCTIONS.txt` (it fits the 8,000-character limit).
3. **Knowledge:** upload `chat-bundles/00_RULES.md` and every file in `chat-bundles/<your universe>/`.
4. **Capabilities:** turn on **Code Interpreter & Data Analysis** (the GM uses it for dice, dates and making your save file). Web Search is optional; it lets the GM look up canon the library doesn't have.
5. Click **Create** and choose **Only me**.
6. Open the GM and type `OOC: new campaign`.

**Saving:** `OOC: wrap up`, then download the `SAVE-<campaign>.md` file it gives you and keep it somewhere safe. **Next time:** open the GM, attach your SAVE file to the first message (the paperclip / **+**), and type `continue <campaign name>`.

---

## Option 4: GitHub + Codex in the cloud (play anywhere)
Your package lives in a private GitHub repository; Codex runs in OpenAI's cloud, reads the whole library there, and saves your campaign back to it. Works in the browser and in the ChatGPT phone app.

**One-time setup**
1. Do steps 1 and 2 of **setup B in the README** (a GitHub account, and your own **private** copy called `Roleplay-Hub`, made with **Use this template**).
2. Go to **chatgpt.com/codex** and sign in with your ChatGPT account.
3. **Connect GitHub** when it asks, and give it access to the `Roleplay-Hub` repository.
4. **Create an environment:** choose `Roleplay-Hub` as its repository, keep the other settings, and create (publish) it.

**Playing**
1. On chatgpt.com/codex (or in the ChatGPT app: open **Codex**, choose **Cloud**), pick your `Roleplay-Hub` environment, on the **main** branch.
2. Type:
   > You're my GM. Read AGENTS.md. I want to start a new campaign.

   or, later: `You're my GM. Read AGENTS.md. Continue <your campaign name>.`
3. Play. When you're done, type `OOC: wrap up`.
4. **Keep the save:** Codex in the cloud saves through a *pull request*, a proposed change you approve. When it's done, click **Create PR** (or open the pull request it made), then on the GitHub page that opens click **Merge pull request** → **Confirm merge**. Now the save is in your repository.

**Good to know**
- **Always merge before the next session.** A new session starts from what's merged; an unmerged save is invisible to it.
- One task per sitting: start a new one next time.
- If you also play on your computer, pull first in GitHub Desktop (README, "Using GitHub with the desktop apps").

---

## ChatGPT tips (options 2 and 3)
- **Dice and dates:** the rules have the GM roll dice and count days with Python. ChatGPT does this on its own in Projects; in a Custom GPT it needs Code Interpreter turned on (step 4).
- **If it starts improvising canon wrongly,** tell it: `OOC: check the library for <name>`. The library files are searched, not memorised, so a nudge helps.
- **If replies get short or generic,** remind it: `OOC: follow GM.md in 00_RULES.md`.
- **Very long chats** lose detail. Wrap up and continue in a new chat every so often; nothing is lost.
- Options 2 and 3 only need `chat-bundles/`. The `universes/` folders and `tools/` are for option 1 (and the Claude setups).
