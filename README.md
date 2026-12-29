# daily-brief

**English** · [简体中文](README.zh-CN.md)

**Want to follow the news, but not sure which sites to visit or which stories to read?** This Agent Skill builds you a news website of your own that does the finding for you.

Say what you want to follow. It suggests reliable sources, and you decide which to keep. From then on it searches those sites for stories worth reading, reads and cross-checks them, and puts them on your site. Each one has a short summary to help you decide, and links that take you to the full report on the original site.

**[See the example site](https://daily-brief-demo.pages.dev)** (two issues of real news, in Chinese, no longer updated)

![The example brief on a computer and on a phone](examples/demo.png)

## What you get

- **The right sites to read.** For each topic it suggests sources it has tested, says what each is good for and who funds it, and you choose.
- **One click to the original.** Every story links to the reports it came from. The summary only helps you decide whether to read on.
- **Checked stories.** Major news needs two independent sources. Each story says what is confirmed, what is disputed and what nobody knows yet.
- **A page of your own.** Topic filters, read marks, spare stories, a calendar of past issues, and three looks.
- **Private or public.** A website with a password, an open website, or just a message in the chat.
- **Updated when you ask**, or by itself every morning.

The page's buttons and labels are in Chinese for now. A brief in another language needs a translated copy of the page template, which your agent can make during setup.

## Install

Pick one of the two ways. Both end with the skill in `~/.claude/skills/daily-brief`, where Claude Code looks for personal skills.

### Way 1: let your AI install it

Copy this into Claude Code:

```text
Please install the Agent Skill daily-brief for me: https://github.com/Arshi117/daily-brief

1. Check that git, Python 3, Node.js 22.19 or later, and obscura (https://github.com/h4ckf0r0day/obscura) work on this computer. If one is missing, tell me what it is for and how you would install it, and wait for my yes.
2. Clone the repository into my personal skills folder: ~/.claude/skills/daily-brief. If that folder already exists, stop and ask me. Do not overwrite it, and above all do not touch briefs/ inside it.
3. Check that SKILL.md is directly inside that folder, then tell me where it is installed and which version (the VERSION file).
4. Tell me whether I need to start a new session, and how to begin the first setup.

Stop there. Do not create a website, sign in to an account or schedule anything.
```

### Way 2: by hand

**Step 1. Install what it needs.**

| Tool | What for | Check that it works |
|---|---|---|
| [Git](https://git-scm.com/downloads) | Download the skill. On Windows it also brings Bash | `git --version` |
| [Python 3](https://www.python.org/downloads/) | Build the page. No packages to add | `python --version` |
| [Node.js](https://nodejs.org/) 22.19 or later | Lock the page and put it online | `node --version` |
| [obscura](https://github.com/h4ckf0r0day/obscura#install) | Read news pages without opening a browser | `obscura --version` |

**Step 2. Download the skill.**

The same command works in PowerShell, Bash and Zsh:

```bash
git clone https://github.com/Arshi117/daily-brief "$HOME/.claude/skills/daily-brief"
```

**Step 3. Start a new Claude Code session** and type `/daily-brief`. If the setup questions appear, it is installed.

**Step 4. Only if you want a website:** make a free [Cloudflare](https://dash.cloudflare.com/sign-up) account and sign in once. For a brief in the chat, skip this.

```bash
npx wrangler@4 login
```

If PowerShell says that running scripts is disabled, type `npx.cmd` instead of `npx`.

## The first time

Type `/daily-brief`, or say what you want, such as "make me a daily brief on climate policy". It then asks, with options to click:

1. What the brief is about, and what it is for.
2. Which sources to use, one topic at a time.
3. How many stories, and how long.
4. When to update, and where to read it.
5. Which look you like. Then it makes one real issue for you to judge.

Nothing goes online before you have approved that sample.

## After that

Just say it:

| You want | Say |
|---|---|
| Today's issue | "Update my brief" |
| More on something | "Add two more stories on trade" |
| Another source | "Add Reuters as a source" |
| A new password | "Change the brief's password" |
| A second brief | "Start a new brief on chip news" |

## Good to know

- **Your briefs stay on your computer** in `briefs/`, which git ignores. `briefs/access.md` holds the passwords in plain text, so do not share or sync that folder.
- **A locked page can still be downloaded** by anyone who has the address. The content is encrypted, so its safety rests on your password: choose a long one that you use nowhere else.
- **Updating by itself** needs your computer on and the Claude app open.
- **Summaries can be wrong.** Every story links to its articles. Open them before you rely on something.
- **Tested** in Claude Code on Windows. macOS, Linux and other agents have not been tried yet.

## Update or remove

To update, run this and start a new session. Your briefs are not touched.

```bash
git -C "$HOME/.claude/skills/daily-brief" pull
```

To remove it, first copy `briefs/` somewhere safe if you want to keep past issues and passwords, then delete the `daily-brief` folder. Websites and scheduled tasks stay until you delete them in Cloudflare and in the Claude app.

## More

- Changes by version: [CHANGELOG.md](CHANGELOG.md)
- Changing the skill: [AGENTS.md](AGENTS.md). Agents running it start at [SKILL.md](SKILL.md)
- License: [MIT](LICENSE)
