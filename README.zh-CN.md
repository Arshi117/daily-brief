# daily-brief

**不知道该去哪个网站、看哪篇报道？这个 Agent Skill 帮你做一个自己的新闻网站，挑好值得看的，点开就能读原文。**

[English](README.md) · **简体中文** · [看示例网站](https://daily-brief-demo.pages.dev)

![示例网站在电脑和手机上的样子](examples/demo.png)

## 开始使用

把这段发给你的 AI 工具（Claude Code、Codex、Gemini CLI 等支持 Agent Skill 的都可以）：

```text
请把 https://github.com/Arshi117/daily-brief 安装到你的个人 skill 文件夹。
它需要 git、Python 3、Node.js 22.19 以上和 obscura（https://github.com/h4ckf0r0day/obscura），缺哪个都先问我再装。如果文件夹已经存在，也先问我，不要覆盖。
装好后告诉我怎么开始。
```

然后新开一个会话，说“用 daily-brief 做一个简报”，跟着问题选就行。

<details>
<summary><b>自己动手装</b></summary>

1. 装好 [Git](https://git-scm.com/downloads)、[Python 3](https://www.python.org/downloads/)、[Node.js](https://nodejs.org/) 22.19 以上，以及用来读新闻网页的 [obscura](https://github.com/h4ckf0r0day/obscura#install)。
2. 把 skill 下载到你所用工具的 skill 文件夹。命令在 PowerShell、Bash 和 Zsh 里都一样。

   Claude Code：

   ```bash
   git clone https://github.com/Arshi117/daily-brief "$HOME/.claude/skills/daily-brief"
   ```

   Codex 和 Gemini CLI：

   ```bash
   git clone https://github.com/Arshi117/daily-brief "$HOME/.agents/skills/daily-brief"
   ```

3. 新开一个会话来启动：Claude Code 输入 `/daily-brief`，Codex 输入 `$daily-brief`，其他工具直接说要用 daily-brief。
4. 想要网站才需要做：注册一个免费的 [Cloudflare](https://dash.cloudflare.com/sign-up) 账号，再登录一次。如果 PowerShell 提示禁止运行脚本，把 `npx` 换成 `npx.cmd`。

   ```bash
   npx wrangler@4 login
   ```

以后要更新，运行下面这条（Codex 和 Gemini CLI 把 `.claude` 换成 `.agents`）：

```bash
git -C "$HOME/.claude/skills/daily-brief" pull
```

</details>

## 它能做什么

- **帮你找到该看的网站。** 推荐试读过的来源，写明谁出资，由你挑选。
- **一点就到原文。** 摘要只帮你决定看不看。
- **核对过再给你。** 写明哪些已证实、哪些有争议、哪些还没人知道。
- **网站是你自己的。** 可以设密码或公开，叫它才更新；你的工具有定时任务的话，也可以每天自动更新。

## 使用前要知道

- 你认可样刊之前，什么都不会放到网上。
- **网站的网址和密码都记在 skill 文件夹里的 `briefs/access.md`**，忘了就打开它看。密码是明文，不要分享或上传这个文件。
- **选定的来源记在 `briefs/<简报>/brief.md` 里**，你做过的其他决定也在，每份简报各有一个文件夹。想增减来源，直接跟 AI 说就行。
- 往期也在 `briefs/` 文件夹里，删掉这个 skill 之前，先把它复制到别处。
- 摘要可能有错，重要的事请看原文。
- **目前只在 Windows 的 Claude Code 上试过。** 写法上已经兼顾其他工具，但还没有人实际跑过。你试了的话，欢迎[提个 Issue](https://github.com/Arshi117/daily-brief/issues) 说说结果。
- Codex 默认不让联网，运行时会请你允许。

## 许可证

[MIT](LICENSE)
