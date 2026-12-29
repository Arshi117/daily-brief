# Issue format

Two files go into `scripts/build_issue.py`.

## issue.json

```json
{
 "date": "2026-01-15",
 "headline": ["特朗普考虑对古巴动武，", "以色列炸死真主党参谋长"],
 "lead": "两处局势升温，美中关系也添了变数。今天共五条，约五分钟读完。",
 "arc": true,
 "pins": [
  {"name": "古巴", "note": "美舰现身近海", "lon": -82.4, "lat": 23, "to": "cuba"},
  {"name": "基辅", "note": "停火后又遭袭", "lon": 30.5, "lat": 50.4, "to": "followup", "up": true}
 ],
 "sources": ["德国之声", "卫报", "BBC"],
 "cutoff": "12 月 27 日下午"
}
```

- `headline`: one string per phrase. Lines break only between phrases, so a word is never split.
- `arc`: draws the dashed Washington–Beijing line. Use it only when a story is about the two of them.
- `pins`: 3 to 5 places; leave `pins` and `arc` out if the brief has no map. `to` is the id of a main story, or `followup`. `note` is at most about 8 characters. `up: true` puts the label above the dot; use it when two places are close together, and for a place near the bottom edge (about 25° south or lower), whose label would otherwise cover the topic buttons.
- `sources`: only the ones used in this issue.
- `cutoff`: when the reading was done, in the brief's time zone (`clock`), without naming the zone.

## articles.html

One `<article>` per story: main ones first, then the extras, then the follow-up section if there is one.

```html
<article id="cuba" data-c="pol">
<div><p class="cat">政治</p><h2><span>特朗普称，数周内决定</span><span>是否对古巴动武</span></h2>
<dl>
<div><dt>事实</dt><dd>…</dd></div>
<div><dt>为何重要</dt><dd>…</dd></div>
<div><dt>双方说法</dt><dd>…</dd></div>
<div class="q"><dt>还不确定</dt><dd>…</dd></div>
</dl>
<div class="src"><a href="https://…">德国之声中文网</a><a href="https://…">卫报（英文）</a></div></div>
<figure><figcaption>…</figcaption>…</figure>
</article>
```

- `data-c`: a topic key from the brief's `brief.json`; two are allowed, separated by a space. `.cat` shows its label.
- An extra: `<article id="x-finland" class="extra" data-c="pol" hidden>`, with `政治 · 加读` as its `.cat`.
- Ids are short ASCII words. The page adds the "read" button and the sidebar index by itself.
- Follow-up: `<section id="followup"><h2>上期后续：…</h2><p>…</p><p>来源：<a href="https://…">…</a></p></section>`

### The labels carry the judgement

Pick 3 or 4 that fit, or 5 in a detailed brief, which adds 背景 and 原因. Keep a label to 5 characters, or it breaks over two lines. News: 事实, 为何重要, 双方说法, 还不确定 (with `class="q"`). Opinion or philosophy: 作者观点, 例子, 用在生活里. AI learning: 核心观点, 可以删掉, 应该加上, 今天就试 (always something to try today). Each answer is one or two short sentences in plain Chinese; explain a term the first time.

### One figure per story, showing something the text does not

| Use | Markup inside `<figure>` |
|---|---|
| What is confirmed or not | `<ul class="facts"><li><b>已核实</b><span>…</span></li></ul>` |
| Order of events | `<ol class="steps"><li><b>3 月</b><span>…</span></li><li class="now">…</li></ol>` |
| Shares or comparison | `<div class="bars"><span>用过 AI，58%</span><i style="width:58%"></i></div>` (one scale for all bars) |
| Up to three key numbers, each at most 4 characters with its unit | `<div class="nums"><div><b>16</b><span>…</span></div></div>` |
| A question to think about | `<p class="ask"><span>…，</span><span>…？</span></p>` |

Add `<p class="note">` under a chart for where the numbers come from and what limits them. Never draw a number that no article gives.
