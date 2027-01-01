---
name: daily-brief
description: "Sets up and makes personal news briefs, each on its own ordinary website (Cloudflare Pages, not a Claude artifact). First use: asks with ready-made options what kind of brief the reader wants, agrees the sources with them topic by topic, then the number of stories, spare stories, length, updating and where to read it (chat, a private website with a password, or a public website), and shows a sample. After that: reads the approved sources, cross-checks, writes the day's issue, files the last one under its date and gives the link. Use whenever someone asks for today's brief or news, to update or add to a brief, to change its sources, topics or number of stories, or to start a new brief on any subject (今日简报, 更新简报, 做今天的新闻, 国际简报, 今天有什么新闻, 再加几篇, 加一个来源, 改简报设置, 改简报密码, 做一个简报, 新建简报, 我想每天看某方面的新闻, 做一个类似的简报网站). Not for a quick factual question about one news event: answer that directly."
---

# Daily brief

The reader wants to follow a subject in a few minutes a day but finds it hard to judge which news is true or good. So a brief is worth only as much as its checking: every line comes from an article read in full, and it says plainly what is confirmed, disputed or unknown.

## Precedence

The reader's current request > the global rules and guides (browser routing, privacy check before publishing) > the brief's own `brief.md` > this skill.

## What your tool offers

This skill works in any agent tool that reads files and runs commands. Where a step needs one of these, use what your tool has:

| Need | In Claude Code | Without it |
|---|---|---|
| Ask with options | `AskUserQuestion` | Numbered options in chat; wait for the answer |
| Look at a page | The built-in browser | Any browser tool you have; else `bash scripts/shots.sh` and look at the pictures |
| Update by itself | A scheduled task | Your tool's own scheduler; if it has none, say so and update on request |
| Scratch folder | The session scratchpad | A new folder in the system's temporary folder |

`<skill folder>` is the folder this file is in. The commands are for bash; on Windows run them in Git Bash. If a sandbox blocks the network or writing to the skill folder, ask the reader to allow it, and do not work around it.

## Start here: which path?

Each brief has a folder `briefs/<id>/` in this skill, with `brief.json` (settings the build reads), `brief.md` (sources, decisions), `pages/` (every issue, readable) and `site/` (what goes online). `briefs/access.md` lists the address and password of each; it stays on this computer and never goes online, into a repository or into a shared copy of this skill. Look there first.

| Situation | Do |
|---|---|
| No brief exists yet, or the reader wants a new one | [references/setup.md](references/setup.md) |
| They ask for today's issue, and one brief exists or they name it | "Make an issue" below. Ask nothing: the answers are already saved |
| They ask for today's issue, and several briefs could fit | Ask which, with the briefs' names as options |
| The skill is started by name with no request and a brief exists | Ask one question with options: update a brief (one option each, up to two), change a brief's settings, start a new brief |
| They want something changed | "Change a brief" below |

The questions belong to setup. A reader who has to answer them every morning stops using the brief.

## Make an issue

1. **Read `brief.json` and `brief.md`.** If `pages/` is missing, recover it from the website as in [references/website.md](references/website.md). Already have an issue for today? Ask whether to replace it or add to it, unless the request says so.
2. **Scan the front pages** of the sources in parallel, for example `timeout 45 obscura fetch <url> --dump links`. Note what more than one of them leads with; that is a better sign of importance than any single front page. A site that fails, blocks or shows a bot check is skipped, not worked around.
3. **Pick the stories**: as many main ones as `stories` says and as many spare ones as `extras` says, spread the way `brief.md` says. Prefer what changes something for many of its readers. On a thin day, fewer good stories beat filler; say so. A story from the last issue that moved on becomes the short follow-up at the bottom instead of a repeat, if the brief has follow-ups.
4. **Read each article in full** before writing about it. Search results, headlines and link previews are not enough. If the text stops at a paywall, choose another article.
5. **Cross-check.** Major news needs two independent sources; a wire story reprinted twice is one source. For news about a government or company, do not rest on media it funds or owns. Where numbers or accounts differ, show both.
6. **Write** `issue.json` and `articles.html` in the scratch folder, as described in [references/issue-format.md](references/issue-format.md).
7. **Build**: `python <skill folder>/scripts/build_issue.py <skill folder>/briefs/<id> <issue.json> <articles.html>`. It files the previous issue under its date, adds the new one to the calendar and refuses bad input. Fix what it reports; do not edit the built page around it.
8. **Check it in a browser** at a desktop and a phone width: headline and map labels do not break or overlap, filters, "再看一篇", the sidebar index, and opening the previous issue from the calendar. Opening an old issue needs a local server, since the page fetches it. With pictures only, say that the buttons and the calendar were not tried.
9. **Put it online**: check the new text for private information, then pack, deploy and verify as in [references/website.md](references/website.md), "Put an issue online". Deploy `site/` only: `pages/` is readable by anyone who gets it. If the brief has no website yet, create one only with the reader's yes.
10. **Tell the reader**, in their language: the link, one line per story, and anything they should know, such as a source that was down or a story resting on one source. In Chinese say "更新了", not "发布了".

## When a scheduled task runs it

Nobody is there to answer, so ask nothing and use no question dialog. The reader's yes to updating this brief's existing website is standing; it covers nothing else.

- Today's issue already exists: stop and say so.
- A source that fails is skipped. If fewer than 3 good main stories can be read in full and checked, publish none and say why: a missing issue is better than a weak one.
- For step 8, run `bash scripts/shots.sh <skill folder>/briefs/<id> <scratch folder>/shots` and look at every picture it lists, to the bottom.
- Anything that would need a decision (private information in the text, a password or address missing, a check or deploy that fails twice) means: do not deploy, leave the live site as it is, and report it.
- Never change sources, settings, the password, who can read the site, or this skill.

## Change a brief

Ask only about what they want changed, with options where the choice is open, then save it in the brief's folder so it is not asked or said twice.

- **Sources**: only the reader adds or drops one. For a new topic, agree its sources first, as in round 2 of [references/setup.md](references/setup.md). Before adding, open a few recent articles and confirm they can be read in full under the brief's rules (free, no login).
- **Number of stories or spare stories, topics**: edit `brief.json`. A new topic needs a key and a label there; its filter button appears by itself.
- **More on something today**: research it the same way, add it to today's `articles.html` as an extra, and build the same date again. If that file is gone, take the articles from `pages/index.html`.
- **Who can read it, the password or the address**: whenever a site gets locked, ask which password first; [references/website.md](references/website.md).
- **Colours**: set `look` in `brief.json` to a name in `assets/palettes.json` (`white`, `paper`, `grey`), or add a palette there with the same keys and readable contrast (4.5:1 for text). Show pictures of the choices before asking. The lock screen follows the latest issue.
- **Updated by itself, or when**: change the scheduled task; `brief.md` says which tool runs it and its ID.
- **Look or controls**: for one brief, copy `assets/template.html` to `briefs/<id>/template.html` and edit the copy, which the build then prefers. For all briefs, edit the one in `assets/`. Rebuild today's issue. Older issues take their look from the current page, so they follow along.

## Done when

- An issue: the build passed; every story's articles were read in full this session; the page was checked at both widths; the live site serves the file that was packed; the reader has the link.
- A setup: the reader approved the sources, the summary of settings and the sample; `briefs/<id>/` holds all of it, so the next issue needs no questions.
