// Turns a brief's pages into the folder that goes on its website, and keeps the register of
// addresses and passwords (briefs/access.md).
//
//   node site.mjs register <briefs> <id> [--title T] [--who private|public] [--url U]
//                          [--random | --password-file F]
//       Adds or updates the brief's row. A random password is written to the file and never printed.
//   node site.mjs pack <briefs> <id>
//       Fills briefs/<id>/site/ from the readable issues in briefs/<id>/pages/. A private brief is
//       encrypted with the password in access.md; a public one is copied. Deploy site/ and nothing else.
//   node site.mjs open <briefs> <id>
//       The reverse, for a private brief: turns locked pages in site/ back into readable ones in pages/.
//
// AES-256-GCM, key from the password by PBKDF2-SHA256. The salt stays the same for a brief while its
// password does, so a device that remembers the key keeps working from one issue to the next.
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const { subtle } = globalThis.crypto;
const ITER = 600000, NONE = '—';
const COLS = ['编号', '简报', '网址', '谁能看', '密码'];
const HEAD = `# 简报的网址和密码

这个文件只能存在本机：不要上传、同步、分享或提交到代码仓库，也不要放进网站文件夹。改密码：直接改“密码”这一格，再让 Claude 更新那份简报。

`;
const fail = m => { console.error(m); process.exit(1); };
const b64 = u => Buffer.from(u).toString('base64');
const un64 = s => new Uint8Array(Buffer.from(s, 'base64'));

// ---- register
const file = briefs => join(briefs, 'access.md');
const cells = line => line.trim().replace(/^\||\|$/g, '').split(/(?<!\\)\|/).map(c => c.trim().replace(/\\\|/g, '|'));
function rows(briefs) {
  if (!existsSync(file(briefs))) return [];
  const lines = readFileSync(file(briefs), 'utf8').split(/\r?\n/).filter(l => l.trim().startsWith('|'));
  if (!lines.length) return [];
  const head = cells(lines[0]);
  if (COLS.some(c => !head.includes(c))) fail(`access.md: the table must have the columns ${COLS.join(', ')}`);
  return lines.slice(2).map(l => { const c = cells(l); return Object.fromEntries(head.map((h, i) => [h, c[i] ?? ''])); });
}
function write(briefs, list) {
  const line = c => `| ${c.map(x => String(x).replace(/\|/g, '\\|')).join(' | ')} |`;
  writeFileSync(file(briefs), HEAD + [line(COLS), line(COLS.map(() => '---')), ...list.map(r => line(COLS.map(c => r[c] || NONE)))].join('\n') + '\n');
}
function password(briefs, id) {
  const row = rows(briefs).find(r => r['编号'] === id);
  if (!row) fail(`access.md has no row for ${id}: run register first`);
  const p = row['密码'];
  if (!p || p === NONE) fail(`${id} is private but has no password in access.md. Set one first.`);
  return p.normalize('NFC');
}
function register(briefs, id, args) {
  const opt = {};
  for (let i = 0; i < args.length; i++) {
    const k = args[i].replace(/^--/, '');
    opt[k] = k === 'random' ? true : args[++i];
  }
  const list = rows(briefs);
  let row = list.find(r => r['编号'] === id);
  if (!row) list.push(row = { 编号: id });
  if (opt.title) row['简报'] = opt.title;
  if (opt.url) row['网址'] = opt.url;
  if (opt.who) row['谁能看'] = { private: '私人', public: '公开' }[opt.who] ?? fail('--who is private or public');
  if (opt.random) {
    // No look-alike characters, so it can be typed on a phone.
    const abc = 'abcdefghjkmnpqrstuvwxyz23456789', pick = [];
    while (pick.length < 16) for (const x of crypto.getRandomValues(new Uint8Array(32))) if (x < 248 && pick.length < 16) pick.push(abc[x % 31]);
    row['密码'] = pick.join('').replace(/(.{4})(?=.)/g, '$1-');
  }
  if (opt['password-file']) row['密码'] = readFileSync(opt['password-file'], 'utf8').trim() || fail('the password file is empty');
  if (row['谁能看'] === '公开') row['密码'] = NONE;
  write(briefs, list);
  const p = row['密码'];
  console.log(`Saved ${id} in ${file(briefs)}. Password: ${p && p !== NONE ? 'set (not shown)' : 'none'}.`);
}

// ---- encryption
const enc = new TextEncoder(), dec = new TextDecoder();
async function derive(pw, salt) {
  const base = await subtle.importKey('raw', enc.encode(pw), 'PBKDF2', false, ['deriveKey']);
  return subtle.deriveKey({ name: 'PBKDF2', salt, iterations: ITER, hash: 'SHA-256' }, base, { name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
}
const payload = html => { const m = html.match(/<script type="application\/json" id="sealed">([^<]+)<\/script>/); return m && JSON.parse(m[1]); };
const unseal = async (key, p) => dec.decode(await subtle.decrypt({ name: 'AES-GCM', iv: un64(p.iv) }, key, un64(p.data)));
const pages = dir => existsSync(dir) ? readdirSync(dir).filter(f => /^(index|\d{4}-\d\d-\d\d)\.html$/.test(f)) : [];

async function pack(briefs, id) {
  const row = rows(briefs).find(r => r['编号'] === id);
  if (!row) fail(`access.md has no row for ${id}: run register first`);
  const who = row['谁能看'];
  if (who !== '私人' && who !== '公开') fail(`access.md: 谁能看 for ${id} must be 私人 or 公开`);
  const lock = who === '私人', from = join(briefs, id, 'pages'), site = join(briefs, id, 'site'), todo = pages(from);
  if (!todo.includes('index.html')) fail(`no index.html in ${from}`);
  const plain = Object.fromEntries(todo.map(f => [f, readFileSync(join(from, f), 'utf8')]));
  for (const f of todo) if (payload(plain[f])) fail(`pages/${f} is a locked page; run open first`);
  // A deploy replaces the whole site, so an issue missing here would vanish from it.
  const list = plain['index.html'].match(/const issues=(\[.*?\]);\n/s)?.[1] ?? fail('index.html has no issues list');
  const gone = [...list.matchAll(/['"](\d{4}-\d\d-\d\d)['"]/g)].slice(1).map(m => m[1]).filter(d => !plain[`${d}.html`]);
  if (gone.length) fail(`the calendar lists issues that are not in pages/: ${gone.join(', ')}`);
  mkdirSync(site, { recursive: true });
  // Everything in site/ goes online, so nothing else may sit there, access.md above all.
  const alien = readdirSync(site).filter(f => !/^(index|404|\d{4}-\d\d-\d\d)\.html$|^robots\.txt$/.test(f));
  if (alien.length) fail(`site/ holds files that must not go online: ${alien.join(', ')}. Take them out first.`);
  const stray = pages(site).filter(f => !todo.includes(f));
  if (stray.length) fail(`site/ has issues that pages/ lacks: ${stray.join(', ')}`);
  const n = lock ? await seal(password(briefs, id), plain, site) : copy(plain, site);
  writeFileSync(join(site, 'robots.txt'), `User-agent: *\n${lock ? 'Disallow: /' : 'Allow: /'}\n`);
  // Without a 404 page, Cloudflare Pages answers every unknown address with index.html.
  writeFileSync(join(site, '404.html'), '<!DOCTYPE html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>没有这一页</title><p>没有这一页。<a href="/">回到简报</a></p></html>\n');
  console.log(`${lock ? 'Locked with the password in access.md' : 'Public, readable by anyone'}: ${todo.length} issues, ${n} new or changed.`);
  console.log(`Deploy the folder ${site}`);
}

function copy(plain, site) {
  let n = 0;
  for (const [f, text] of Object.entries(plain)) {
    const out = join(site, f);
    if (existsSync(out) && readFileSync(out, 'utf8') === text) continue;
    writeFileSync(out, text); n++;
  }
  return n;
}

async function seal(pw, plain, site) {
  // Keep the salt if the present password still opens what is there.
  const root = plain['index.html'].match(/:root\{color-scheme:[^}]*--band:[^}]*\}/)?.[0] ?? fail('index.html has no palette: build it again');
  let salt, key, n = 0;
  const old = pages(site).map(f => payload(readFileSync(join(site, f), 'utf8'))).find(Boolean);
  if (old) {
    salt = un64(old.salt); key = await derive(pw, salt);
    if (!await unseal(key, old).catch(() => null)) salt = null;
  }
  if (!salt) { salt = crypto.getRandomValues(new Uint8Array(16)); key = await derive(pw, salt); }
  for (const [f, text] of Object.entries(plain)) {
    const out = join(site, f), was = existsSync(out) && payload(readFileSync(out, 'utf8'));
    const iv = crypto.getRandomValues(new Uint8Array(12));
    const title = (text.match(/<title>([^<]*)<\/title>/) ?? [])[1] ?? '';
    if (was && was.salt === b64(salt) && await unseal(key, was).catch(() => null) === text && readFileSync(out, 'utf8') === gate(title, was, root)) continue;
    const data = new Uint8Array(await subtle.encrypt({ name: 'AES-GCM', iv }, key, enc.encode(text)));
    const page = gate(title, { salt: b64(salt), iter: ITER, iv: b64(iv), data: b64(data) }, root);
    if (await unseal(key, payload(page)) !== text) fail(`${f}: the locked page does not open again`);
    for (const m of text.matchAll(/<h[12][^>]*>(.*?)<\/h[12]>/gs)) {
      const t = m[1].replace(/<[^>]+>/g, '').trim();
      if (t.length > 6 && page.includes(t)) fail(`${f}: "${t}" is readable in the locked page`);
    }
    writeFileSync(out, page); n++;
  }
  return n;
}

async function open(briefs, id) {
  const pw = password(briefs, id), folder = join(briefs, id, 'pages'), site = join(briefs, id, 'site'), keys = {};
  mkdirSync(folder, { recursive: true });
  let n = 0;
  for (const f of pages(site)) {
    const p = payload(readFileSync(join(site, f), 'utf8'));
    if (!p) fail(`site/${f} is not a locked page`);
    keys[p.salt] ??= await derive(pw, un64(p.salt));
    const plain = await unseal(keys[p.salt], p).catch(() => fail(`site/${f}: the password in access.md does not open it`));
    writeFileSync(join(folder, f), plain); n++;
  }
  console.log(`Opened ${n} pages into ${folder}.`);
}

// `root` is the latest issue's palette, so the lock looks like the brief behind it.
const gate = (title, p, root) => `<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>${title}</title>
<meta name="robots" content="noindex">
<style id="gate-style">
${root}
*{box-sizing:border-box}
body{margin:0}
#gate{min-height:100vh;min-height:100dvh;background:var(--band);color:var(--on);font:17px/1.7 "PingFang SC","Microsoft YaHei",sans-serif;display:grid;grid-template-rows:14px 1fr}
#gate::before{content:"";background:repeating-linear-gradient(115deg,var(--s1) 0 26px,var(--s0) 26px 44px,var(--s2) 44px 70px,var(--s0) 70px 88px)}
#gate form{width:min(100% - 40px,380px);margin:auto;padding-block:40px;display:grid;gap:14px}
#gate h1{font-size:32px;line-height:1.3;margin:0 0 6px}
#gate label{display:block}
#gate input[type=password]{display:block;width:100%;margin-top:6px;min-height:48px;padding:0 14px;font:inherit;border:1px solid var(--soft);border-radius:4px;background:var(--bg);color:var(--ink)}
#gate .keep{display:flex;gap:10px;align-items:center;min-height:44px;font-size:16px}#gate .keep input{width:20px;height:20px;margin:0;accent-color:var(--btn)}
#gate button{min-height:48px;font:inherit;font-weight:700;border:0;border-radius:4px;background:var(--btn);color:var(--onbtn);cursor:pointer}#gate button:disabled{opacity:.6;cursor:default}
#gate p{margin:0;min-height:1.7em}
#gate :focus-visible{outline:3px solid var(--red);outline-offset:3px}
</style>
</head>
<body>
<main id="gate"><form>
<h1>${title}</h1>
<label>密码<input type="password" id="pw" autocomplete="current-password" required></label>
<label class="keep"><input type="checkbox" id="keep">在这台设备上记住</label>
<button id="enter">打开</button>
<p id="say" role="alert"></p>
</form></main>
<script type="application/json" id="sealed">${JSON.stringify(p)}</script>
<script>
{
const $=i=>document.getElementById(i),un=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)),P=JSON.parse($('sealed').textContent),slot='brief-key-'+P.salt;
const say=t=>{$('say').textContent=t};
const bits=async pw=>{
  const k=await crypto.subtle.importKey('raw',new TextEncoder().encode(pw.trim().normalize('NFC')),'PBKDF2',false,['deriveBits']);
  return new Uint8Array(await crypto.subtle.deriveBits({name:'PBKDF2',salt:un(P.salt),iterations:P.iter,hash:'SHA-256'},k,256));
};
const read=async(raw,p)=>{
  const k=await crypto.subtle.importKey('raw',raw,'AES-GCM',false,['decrypt']);
  return new TextDecoder().decode(await crypto.subtle.decrypt({name:'AES-GCM',iv:un(p.iv)},k,un(p.data)));
};
const enter=async raw=>{
  const page=new DOMParser().parseFromString(await read(raw,P),'text/html');
  // The brief calls this for each earlier issue it fetches.
  window.briefOpen=async text=>{const s=new DOMParser().parseFromString(text,'text/html').getElementById('sealed');return s?read(raw,JSON.parse(s.textContent)):text};
  for(const e of page.head.querySelectorAll('style,link')){const c=document.importNode(e,true);if(c.media==='print')c.media='all';document.head.append(c)}
  $('gate-style').remove();$('sealed').remove();
  const code=[...page.body.querySelectorAll('script')].map(s=>{s.remove();return s.textContent});
  $('gate').replaceWith(...[...page.body.childNodes].map(n=>document.importNode(n,true)));
  for(const t of code){const s=document.createElement('script');s.textContent=t;document.body.append(s)}
};
document.querySelector('#gate form').addEventListener('submit',async e=>{
  e.preventDefault();$('enter').disabled=true;say('正在打开…');
  try{
    const raw=await bits($('pw').value);
    const keep=$('keep').checked;
    await enter(raw);
    if(keep)try{localStorage.setItem(slot,btoa(String.fromCharCode(...raw)))}catch(x){}
  }catch(x){
    if(!$('gate'))throw x;
    say(self.crypto?.subtle?'密码不对，请再试一次。':'这个浏览器打不开加密页面，请换一个新一点的浏览器。');
    $('enter').disabled=false;$('pw').select();
  }
});
(async()=>{
  let kept;try{kept=localStorage.getItem(slot)}catch(x){}
  if(kept)try{await enter(un(kept));return}catch(x){try{localStorage.removeItem(slot)}catch(y){}}
  $('pw')?.focus();
})();
}
</script>
</body>
</html>
`;

const [cmd, briefs, id, ...rest] = process.argv.slice(2);
if (!briefs || !/^[a-z0-9-]+$/.test(id ?? '')) fail('Usage: node site.mjs register|pack|open <briefs> <id> ... (see the top of this file)');
if (cmd === 'register') register(briefs, id, rest);
else if (cmd === 'pack') await pack(briefs, id);
else if (cmd === 'open') await open(briefs, id);
else fail('Usage: node site.mjs register|pack|open <briefs> <id> ... (see the top of this file)');
