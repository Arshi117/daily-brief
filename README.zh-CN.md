# daily-brief

[English](README.md) · **简体中文**

**想看新闻，却不知道该去哪个网站、看哪篇报道？** 这个 Agent Skill 帮你做一个自己的新闻网站，替你找好。

你说想关注什么，它推荐可靠的来源，由你来定。之后它主动去这些网站里找值得看的报道，读过、核对过，再放到你的网站上。每条都有简短的摘要，帮你判断要不要细看；点一下链接，就能跳到原网站读完整报道。

**[看示例网站](https://daily-brief-demo.pages.dev)**（两期真实新闻，不再更新）

![示例简报在电脑和手机上的样子](examples/demo.png)

## 它能做什么

- **帮你找到该看的网站。** 每个主题推荐一批试读过的来源，写明擅长什么、谁出资，由你挑选。
- **一点就到原文。** 每条都附原报道的链接，摘要只帮你决定看不看。
- **新闻经过核对。** 重要新闻至少要两个独立来源。每条都写明哪些已经证实、哪些说法不一、哪些还没人知道。
- **一个自己的网页。** 可以按分类筛选、标为已读、加看备用的几篇、翻看往期，有三种风格可选。
- **私人或公开都行。** 可以是带密码的网站、公开网站，也可以直接发在对话里。
- **你叫它才更新**，也可以每天早上自动更新。

## 安装

两种方式选一种。装好后，skill 都在 `~/.claude/skills/daily-brief`，也就是 Claude Code 存放个人 skill 的地方。

### 方式一：复制 prompt，让 AI 帮你装

把下面这段发给 Claude Code：

```text
请帮我安装 daily-brief 这个 Agent Skill：https://github.com/Arshi117/daily-brief

1. 检查这台电脑上的 git、Python 3、Node.js（22.19 或更新）和 obscura（https://github.com/h4ckf0r0day/obscura）能不能用。缺哪个，就告诉我它的用途和你打算怎么装，等我同意再装。
2. 把仓库克隆到我的个人 skill 文件夹：~/.claude/skills/daily-brief。如果这个文件夹已经存在，先停下来问我，不要覆盖，尤其不要动里面的 briefs/。
3. 确认 SKILL.md 就在这个文件夹的第一层，然后告诉我装在哪里、是哪个版本（看 VERSION 文件）。
4. 告诉我要不要新开一个会话，以及怎样开始第一次设置。

做到这里就停。不要创建网站，不要登录账号，也不要设置定时任务。
```

### 方式二：自己动手装

**第 1 步：装好需要的工具。**

| 工具 | 用来做什么 | 检查能不能用 |
|---|---|---|
| [Git](https://git-scm.com/downloads) | 下载 skill；在 Windows 上还会带来 Bash | `git --version` |
| [Python 3](https://www.python.org/downloads/) | 生成网页，不用再装别的包 | `python --version` |
| [Node.js](https://nodejs.org/) 22.19 或更新 | 给网页加密，并放到网上 | `node --version` |
| [obscura](https://github.com/h4ckf0r0day/obscura#install) | 不打开浏览器就能读新闻网页 | `obscura --version` |

**第 2 步：下载 skill。**

PowerShell、Bash 和 Zsh 都用这一条命令：

```bash
git clone https://github.com/Arshi117/daily-brief "$HOME/.claude/skills/daily-brief"
```

**第 3 步：新开一个 Claude Code 会话**，输入 `/daily-brief`。它开始问你问题，就说明装好了。

**第 4 步：想要网站才需要做。** 注册一个免费的 [Cloudflare](https://dash.cloudflare.com/sign-up) 账号，再登录一次。只在对话里看简报的话，跳过这步。

```bash
npx wrangler@4 login
```

如果 PowerShell 提示禁止运行脚本，把 `npx` 换成 `npx.cmd`。

## 第一次使用

输入 `/daily-brief`，或者直接说想看什么，例如“我想每天看气候政策的新闻”。接着它会依次问你，大多点选就行：

1. 简报看什么，用来做什么。
2. 用哪些来源，一个主题一个主题地定。
3. 每天几篇，写多长。
4. 什么时候更新，在哪里看。
5. 喜欢哪种风格。然后做一期真实的样刊给你看。

你认可样刊之前，什么都不会放到网上。

## 以后怎么用

直接说就行：

| 你想要 | 就说 |
|---|---|
| 今天的简报 | “更新简报” |
| 多看几篇 | “再加两篇贸易方面的” |
| 加一个来源 | “加一个来源：路透社” |
| 换密码 | “改简报密码” |
| 再做一份简报 | “新建一个芯片新闻的简报” |

## 需要知道的事

- **简报都存在你自己的电脑上**，在 `briefs/` 文件夹里，git 不会上传它。其中 `briefs/access.md` 用明文记着密码，所以不要分享或同步这个文件夹。
- **加了密码的网页，知道网址的人仍然能下载。** 内容是加密的，安不安全全看密码：请用一个长的、别处没用过的密码。
- **自动更新**需要电脑开着，Claude 应用也开着。
- **摘要可能有错。** 每条都附原文链接，重要的事请先点开核对。
- **目前只在 Windows 的 Claude Code 上试过**，macOS、Linux 和其他 AI 工具还没有试。

## 更新和卸载

更新：运行下面这行，再新开一个会话。你的简报不会受影响。

```bash
git -C "$HOME/.claude/skills/daily-brief" pull
```

卸载：想留住往期和密码，先把 `briefs/` 复制到别处，再删掉 `daily-brief` 文件夹。网站和定时任务不会跟着消失，要分别到 Cloudflare 和 Claude 应用里删除。

## 更多

- 各版本的变化：[CHANGELOG.md](CHANGELOG.md)
- 想修改这个 skill：[AGENTS.md](AGENTS.md)。运行它的 AI 从 [SKILL.md](SKILL.md) 开始读
- 许可证：[MIT](LICENSE)
