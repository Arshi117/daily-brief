# daily-brief

**Not sure which news sites to visit or which stories to read? This Agent Skill builds your own news website: it picks the stories worth reading and links you to the originals.**

**English** · [简体中文](README.zh-CN.md) · [See the example site](https://daily-brief-demo.pages.dev) (in Chinese)

![The example site on a computer and on a phone](examples/demo.png)

## Get started

Paste this into Claude Code:

```text
Install https://github.com/Arshi117/daily-brief into my personal skills folder.
It needs git, Python 3, Node.js 22.19 or later, and obscura (https://github.com/h4ckf0r0day/obscura). Ask me before installing any that are missing. If the folder already exists, ask me first and do not overwrite it.
Tell me when it is ready and how to start.
```

Then open a new session, type `/daily-brief` and answer the questions.

<details>
<summary><b>Install it by hand</b></summary>

1. Install [Git](https://git-scm.com/downloads), [Python 3](https://www.python.org/downloads/), [Node.js](https://nodejs.org/) 22.19 or later, and [obscura](https://github.com/h4ckf0r0day/obscura#install), which reads the news pages.
2. Download the skill. The command is the same in PowerShell, Bash and Zsh:

   ```bash
   git clone https://github.com/Arshi117/daily-brief "$HOME/.claude/skills/daily-brief"
   ```

3. Open a new Claude Code session and type `/daily-brief`.
4. Only if you want a website: make a free [Cloudflare](https://dash.cloudflare.com/sign-up) account and sign in once. If PowerShell says that scripts are disabled, use `npx.cmd`.

   ```bash
   npx wrangler@4 login
   ```

To update later:

```bash
git -C "$HOME/.claude/skills/daily-brief" pull
```

</details>

## What it does

- **Finds the right sites.** It suggests sources it has tested, says who funds them, and you choose.
- **Takes you to the original.** The summary only helps you decide whether to read on.
- **Checks before it tells you.** Each story says what is confirmed, what is disputed and what nobody knows yet.
- **Makes a site that is yours.** Locked with a password or open to all, updated when you ask or every day by itself.

## Before you use it

- Nothing goes online until you have approved a sample.
- **Your site's address and password are in `~/.claude/skills/daily-brief/briefs/access.md`.** Look there if you forget them. The password is in plain text, so do not share or upload this file.
- Past issues are in `briefs/` too. Copy that folder somewhere safe before you delete the skill.
- Summaries can be wrong. Read the original before you rely on one.
- Tested only in Claude Code on Windows so far. The page's buttons are in Chinese.

## License

[MIT](LICENSE)
