# The website, its password and the record

Each brief with a page is an ordinary website of its own at `https://<name>.pages.dev`, hosted free on Cloudflare Pages. Do not publish a brief as a page inside an AI product, such as a Claude artifact: readers should be able to open it in any browser, without an account.

## Asking (setup, round 4)

| 在哪里看 | What to tell the reader | Password |
|---|---|---|
| 私人网站，要输入密码 | Anyone can reach the address, but sees only the brief's name and a password box; the content is encrypted | yes |
| 公开网站 | Anyone with the address can read and copy it, and search engines may list it | no |
| 直接发在对话里 | No website, calendar or past issues; skip the rest of this file | no |

For either website, ask two more things straight away:

- **"网址用什么名字？"** Offer 2 or 3 names from the subject: lowercase letters, digits and hyphens, at most 58 characters. The name and the brief's title are visible to everyone, even on a private site, so keep the reader's name, workplace and personal matters out of both.
- **"密码设成什么？"** (private only): 随机生成一个（推荐） · 我自己写进文件里. Say in the question that they can type their own under "其它".

Then check the hosting account before the long work, so that it does not stop at the end: `npx --yes wrangler@4 whoami` (it prints the account email; do not repeat it). If it is not logged in, the reader makes a free Cloudflare account if they have none and runs `npx wrangler@4 login` themselves.

### Setting the password

Every time a site gets locked, ask this in the question dialog before setting anything: at setup, when an existing brief is locked or goes from public to private, and when the password changes. A request such as "上锁" or "部署并上锁" does not choose a password, so never settle on a random one yourself: the reader has to know and be able to type it. Only a password or a "随机就行" already given by the reader skips the question.

- **Random**: `register … --random`. Do not print it; tell them where the file is.
- **They write it in the file**: register the row without a password, show them the file, and wait until they say it is done. This way the password never enters the chat.
- **Typed in the dialog**: write it to a scratch file with a quoted heredoc, `register … --password-file <file>`, then delete that file. Never put it on a command line or repeat it in a reply.
- If theirs is short or common (`password`, a birthday, under 8 characters), say once why it is weak: anyone can download the locked page and guess at leisure. Then use it; the choice is theirs. Ask them not to reuse a password from another account, since this one is kept in a plain text file.

## The record: `briefs/access.md`

One table for all briefs: 编号, 简报, 网址, 谁能看, 密码. It is the only place a password is kept, and the packing script reads it from there.

```bash
node "$K/scripts/site.mjs" register "$K/briefs" <id> --title "…" --who private --random
node "$K/scripts/site.mjs" register "$K/briefs" <id> --url https://<name>.pages.dev
```

`$K` is this skill's folder. Register before the first packing, and add the address once the site exists.

**This file exists only on the reader's own computer**. It holds passwords in plain text because the reader asked to have them written down. So never print it or its rows, and never copy it into a page, `site/`, a commit, an upload, a synced or shared folder, a packaged skill or another file. `.gitignore` leaves `briefs/` out of any repository, and `pack` refuses to run when `site/` holds anything but the pages. If the reader works on another computer, they carry the password over themselves.

## Folders

| Folder | Holds |
|---|---|
| `briefs/<id>/pages/` | Every issue, readable: `index.html` is the latest, `<date>.html` an earlier one. The original; never deploy it for a private brief |
| `briefs/<id>/site/` | What goes online, made by `site.mjs pack`. Never edit it |

## Create the site, once

Only after the reader has approved the sample and the name:

```bash
export WRANGLER_HIDE_BANNER=true
npx --yes wrangler@4 pages project create <name> --production-branch main --force
```

`--force` belongs here and only here: without it wrangler 4 hands the call to Workers, which fails for a static folder. Read the real address from the output, since a taken name gets a different one. Save the project name as `site` in `brief.json` and the address with `register --url`.

## Put an issue online

```bash
node "$K/scripts/site.mjs" pack "$K/briefs" <id>
npx --yes wrangler@4 pages deploy "$K/briefs/<id>/site" --project-name <name> --branch main --commit-dirty=true
sha256sum "$K/briefs/<id>/site/index.html"
curl -s -H "Cache-Control: no-cache" "https://<address>/?v=$RANDOM" | sha256sum
```

- `pack` encrypts a private brief and checks that every page opens again, that no headline is left readable, and that no issue in the calendar is missing. A deploy replaces the whole site, so it always packs all issues; unchanged files are not uploaded again.
- Run wrangler from another folder, not from inside `site/`: it leaves a `.wrangler` cache folder where it runs.
- The two hashes must match. Retry the `curl` over a minute while the new version spreads.
- Check the layout on the readable copy in `pages/`. Never type the reader's password into the live site. After the first deploy, ask them to open it once and say whether it unlocks.

## Later changes

- **New password**: ask which, as above, then change the cell (or `register` again), then pack and deploy. Devices that remembered the old one ask again.
- **Private to public**: say first that all past issues become readable, and get a yes. Then `register … --who public` (this clears the password), pack, deploy.
- **Public to private**: ask for the password as above, register it, pack, deploy.
- **Older versions stay online.** Cloudflare keeps each deploy at its own `<code>.<name>.pages.dev` address. After a password change or a move to private, offer to delete the old deployments (`wrangler pages deployment list` and `delete`), or the old content still opens there. Copies people already saved cannot be taken back.
- **`pages/` lost**: download the live `index.html` and `<date>.html` files into `site/`. For a private brief run `node "$K/scripts/site.mjs" open "$K/briefs" <id>`; for a public one copy them to `pages/`.
- **Password lost**: nobody can recover it from the site. Past issues then come only from `pages/`.
- **Own domain**: the reader adds it to the project in the Cloudflare dashboard; then update the address in the record.
