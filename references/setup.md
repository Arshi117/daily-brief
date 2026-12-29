# Set up a brief

Five short rounds: what they want, which sources, how much, how it runs, then a real sample. Sources come second because they decide what the brief can be; numbers come third because they are easier to choose once the sources are known.

## How to ask

- With a question dialog (`AskUserQuestion` in Claude Code): up to 4 questions a round, 2 to 4 options each. That one adds "Other" by itself, where the reader types their own answer, so do not add one. Without a dialog, ask the same questions in chat as numbered options, say they can write their own, and wait for the answer. "Dialog" below means either.
- Ask in the reader's language. Keep each option to a few plain words, with one line on what it means for them. Put the recommended option first, marked "（推荐）".
- Skip every question the reader has already answered, including in the request that started this. "每天五条财经新闻" settles topic and number.
- Use a typed answer as it stands. If it is unclear, ask one follow-up in chat rather than another dialog.
- "随便" or "你定" means take the recommended option and say which one was taken.

## Round 1: what kind of brief

| Question | Options (plus Other) |
|---|---|
| 想看什么类型的简报？(multi-select) | 国际时事 · 科技与 AI · 财经商业 · 思想文化 |
| 主要想用它做什么？ | 快速知道大事（推荐） · 弄懂来龙去脉 · 工作或学习用得上 |
| 用什么语言看？ | 中文简报，中外来源都用（推荐） · 中文简报，只用中文来源 · 英文简报 |
| 有什么不想要的？(multi-select) | 付费文章 · 社交媒体 · 公司自家宣传 · 政府出资的媒体 |

If the topic is broad or typed in, follow up once about focus: regions, industries, companies, people or words to watch, and anything they already see enough of. If they already have a brief on similar topics, ask in the same dialog how the two divide the work, such as one for the day's events and one for the background; save the answer in `brief.md`, so that they do not get the same stories twice.

Tell them plainly if an answer costs something. Ruling out government-funded media, for example, also removes the BBC World Service, DW and Al Jazeera.

## Round 2: agree the sources, one topic at a time

This is a discussion, not a form. Settle one topic's sources before opening the next: a reader can judge ten names for one subject, not forty for four. Start by saying the order and where they are, such as "一共 3 类，先定国际时事（1/3）".

For each topic:

1. **Find about 10 candidates** for this topic, plus any the reader names. Mix countries, owners and leanings, so that one side's account is never the only one. For a narrow subject, include the primary sources: regulators, journals, project or company blogs.
2. **Test each one now**: the front page loads, and two or three recent articles can be read to the end under the reader's rules. `scripts/test_sources.py` does this for a whole list at once. Drop what fails, so the table may be shorter than 10; do not pad it. Never go around a paywall or a bot check.
3. **Show a table in chat**, for every topic and before the dialog opens; names inside a question give the reader nothing to judge by. Columns: name with link, what it is good for, who funds it or which way it leans, language. Mark the 3 to 5 you would keep and say why. A source already approved for an earlier topic goes at the top as "已选，可兼用", with its section for this topic; it needs no second discussion unless the reader wants one. Below the table, say what the choice is weak on.
4. **Then ask**, naming the topic: 用推荐的这几家（推荐） · 全部都要 · 我来增减 · 换个方向重新找. Repeat for what changed until they say yes. Sources they reject are dropped without argument; if that leaves a side uncovered, say so once.
5. **Confirm and move on**: one line with what was settled, then the next topic: "国际时事定好了：A、B、C。接下来定财经商业（2/3）". Look up the next topic's candidates only now, since the last answers show the reader's taste.

**Gate before round 3.** After the last topic, write the whole list in chat, grouped by topic, one row per source: name with link, what it is good for, who funds it or which way it leans. Do not open the next dialog until that list is in the chat; counts such as "国际 9 家" do not pass. Check it against the topics: if one never got its table in step 3, say so and add the candidates that were left out, so that the reader can still choose them. Then ask only this question, not together with round 3: 就这些（推荐） · 再改改. If the reader says "剩下的你定" on the way, take your recommendation for the remaining topics and show those in this final list too.

Keep 3 to 5 sources a topic, and about 6 or more in all: with fewer, major stories get missed. The first brief missed one with four sources and caught it with a dozen. Past about 20 in all, each issue takes noticeably longer to make; say so if they choose that many.

## Round 3: how much

| Question | Options (plus Other) |
|---|---|
| 每天大概看几篇？ | 5 篇，约 5 分钟（推荐） · 3 篇，约 3 分钟 · 8 篇，约 8 分钟 |
| 读完还想看，默认备几篇？ | 每个分类 1 篇（推荐） · 3 篇 · 10 篇 · 不用备 |
| 每篇写多细？ | 要点版：事实、为何重要、还不确定（推荐） · 一句话速览 · 详细版，加背景和各方说法 |
| 各分类怎么分？ | 看当天哪条重要（推荐） · 每类至少一篇 · 以某一类为主 |

Spare stories are read and checked like the main ones, so ten of them roughly triples the work of a 5-story issue. Say so if they choose many.

## Round 4: how it runs

| Question | Options (plus Other) |
|---|---|
| 什么时候更新？ | 我叫你才更新（推荐） · 每天早上自动 · 只在工作日自动 |
| 在哪里看？ | 私人网站，要输入密码（推荐） · 公开网站，有网址就能看 · 直接发在对话里 |
| 要不要跟进上一期的新闻？ | 要，在底部写两三句（推荐） · 不用 |
| 简报叫什么名字？ | two or three names suggested from the topics |

- **Website, private or public**: ask for the address name, and for a private one the password, straight away. Read [website.md](website.md) for those questions, the account check, and recording the address and password.
- Automatic updating: offer it only if your tool can run a prompt on a schedule; otherwise say that this brief is updated on request and leave the question out. Ask at what time, and say before they choose that a local scheduled task runs only while the computer is on and, in most tools, the app is open. Create it only after the sample is approved, at the time they give, with a prompt that names this skill and the brief and points to "When a scheduled task runs it" in SKILL.md. Record its ID and the tool that runs it in `brief.md`, then run it once so that the reader can approve the tools it needs. If today's issue is already online, that run would stop at once and prove nothing: say that the first real run is the next day's, and offer to look at it then.
- In chat only: skip the website and the build. Send the same content as a message, with links.

## Round 5: confirm, choose the look, then a real sample

1. **Sum up** all settings in one short table (the password only as "已设置") and ask: 就这样，选网页风格（推荐） · 我想改几处.
2. **Agree the look before making the sample**, so the reader judges a page they already like. Send `assets/looks.png` (three looks of the same page, side by side), then ask:
   - "网页用哪种风格？" 1 白底黑字，像报纸（推荐） · 2 暖米纸，看久了柔和 · 3 深灰，适合晚上看. These are `white`, `paper` and `grey` in `look`. Say that they can describe another under "其它": a colour, a mood, or a website they like.
   - "要不要顶部的世界地图？" only when the news is spread over the world: 要（推荐） · 不要.

   For a look of their own, add a palette to `assets/palettes.json` with the same keys and text contrast of at least 4.5:1, build any earlier issue or a short dummy with it, and show a picture. Repeat until they say yes. In a chat-only brief, skip this step.
3. **Save** the settings (below).
4. **Make one real issue** from today's news, following "Make an issue" in SKILL.md up to and including the browser check. Fix what the check finds first, so that the reader does not see a broken page.
5. **Open the sample in the browser for them.** Nothing is online yet:
   - Serve `briefs/<id>/pages/` on this computer with `python -m http.server <port> --bind 127.0.0.1 --directory <that folder>`, in the background. In Claude Code, put that command in an entry in the session folder's `.claude/launch.json` and call `preview_start` with its name. Do not open the file itself; past issues would not load.
   - Show the page, from the top: in Claude Code bring the browser pane to the front (`show_pane`, pane `preview`) at its own size; elsewhere open `http://127.0.0.1:<port>/` in your browser tool, or give the reader that link to open. If you checked it in the same browser, clear the read marks and opened extras that left behind (`localStorage.clear()`, then reload).
   - Tell them where it is open, and what to try: the topic filters, "标为已读", "再看一篇", "往期". If they are on another device or cannot open the link, send the pictures from `scripts/shots.sh` instead.
6. **Ask what they think**, only after the page is open: 很好，就这样 · 内容要调整 · 样子要调整. A real page brings out more than any question does, so expect a change or two. After each change, build again, reload the open page and ask again. When they are happy, stop the server and remove the entry, if you made one.
7. **Create the website**: run the privacy check, then create, pack, deploy and verify as in [website.md](website.md), and record the address in `briefs/access.md`. Open the live address in the browser too, so that they can type the password themselves.
8. **Close** with the link, where `briefs/access.md` is (never print a password), and how to use the brief: what to say for the next issue, to change a setting, or to add a source.

## What to save

`briefs/<id>/`, with a short ASCII id such as `ai-weekly`:

- `brief.json`:

```json
{
 "title": "AI 学习周报",
 "topics": {"eco": "经济", "pol": "政治"},
 "stories": 5,
 "extras": 5,
 "map": true,
 "clock": "北京时间",
 "look": "white",
 "key": "ai-weekly-",
 "site": "my-ai-weekly",
 "about": "One plain sentence on what the brief is, for search engines and link previews."
}
```

  `map` is for news spread over the world; leave it false otherwise. `key` is the id plus a hyphen, and keeps read marks of different briefs apart. `site` is the website's project name; leave it out for a brief read in chat. `extras` is a total, so "one per topic" with 4 topics is 4.

- `brief.md`: when it is updated, the source table with notes, grouped by topic, and the reader's decisions as a numbered list: purpose, focus, what is ruled out, length, spread between topics, follow-ups. If another brief exists, use its `brief.md` as the model.

The page's buttons and labels are Chinese. For another language, translate a copy of the template at `briefs/<id>/template.html`.

`briefs/` is personal and holds passwords. Leave the whole folder out when sharing this skill; a new user then starts at round 1.
