---
name: 编辑部图解
description: 编辑部图解 — turn an article, thread, guide, report, announcement or method (link, text or screenshot) into a long-read editorial explainer image (or a 2–3 page series) for X, in @kylewmi's house style. Built on the principles of magazine explainer design, not a copy of any one poster. The page is a chain of argument units (claim → evidence → mechanism figure → condensed panel → action → takeaway). It can be read at three depths (5 s skim / 30 s scan / full read). Attribute claims in natural prose. Colour is navigation (one muted hue per section, derived from the subject's brand). Figures show mechanisms, not decoration. A series frame (page map → bottom line → next-page teaser → full citation). Warm paper, serif type, restraint. Use when she says 编辑部风 / 手册风 / 杂志风 / 长图解 / 深度图解 / 像 FTS 那种 / 做成一页读物 / 做成系列图, or gives a method/strategy/guide/research article that needs to be read and understood rather than glanced at, or asks to revise such a page. For a 10-second visual-first poster of one announcement use 图解海报; for videos use 文章解说.
---

# 编辑部图解

Make a page that a reader who skims for 5 seconds still gets right, and that a reader who reads every word still trusts.

This skill comes from studying magazine-style explainer pages. Don't reproduce any one page; apply the principles below to whatever the material is. The look (paper, serif, muted hues) is only the consequence of these principles.

Talk to her in 简体中文, plainly.

## 最新版式偏好（2026-11-23，优先于下文示例和模板）

所有同类图直接从主标题开始。删除顶部栏目名、英文刊头（如 FIELD NOTES）、页码及刊头横线，收回空出的高度。系列页序通过文件名表达。右下角有本地头像时保留头像，@kylewmi 用清晰的粗体（bold / 700）。

- 标题或首屏点明原文的核心概念，保留作者的判断。问句可作副标题。来自英文原文的核心术语采用「中文（原文英文）」写法，例如「超级智能（Superintelligence）」。
- 画面去掉「未核实」「本号归纳」「机制示意」「原文数据」、FIG / 图号等编辑标记。确需交代证据边界时，用导语、正文或图注自然交代谁提出、核实到了哪一步。
- 流程卡使用固定编号列；各行文字左缘一致，行内编号与文字按视觉中心对齐。单行步骤等高，多行随内容撑开。首行上方与末行下方的内边距对称。
- 删除标签后收回占位，按材料重新排版。末节、分隔线、署名和画布底边分开检查，避免叠加空白。导出后同时查看整图缩略图和流程卡局部。

## The seven principles (the reason behind every layout decision)

### 1. The unit is an argument, not a topic
Each section answers one question and runs in a fixed order:

| Step | Element | Job |
|---|---|---|
| ① | kicker `01 / 机制` | where am I |
| ② | headline = a claim or an action (动词开头 / 判断句), never a topic label like "关于收费" | what to believe or do |
| ③ | 2–3 short paragraphs, **ONE bold sentence** = the thesis | why |
| ④ | figure(s) | how it works / what it looks like |
| ⑤ | condensed panel: table or 3 idea cards | the facts in reference form |
| ⑥ | 1–2 bullets | what to do |
| ⑦ | takeaway line in 楷体, section colour | what to remember |

Because the order never changes, the reader learns it once and then navigates by it.

Not every unit needs every step, but ②③④⑦ are mandatory. If a section has no claim, it isn't a section: merge it into another one.

### 2. Three reading depths, designed in this order
- **Skim (5 s)**: title → section headlines → takeaways → bottom line. *This alone must tell the whole story.* Test it: read only those lines aloud. If the story breaks, rewrite the headlines and takeaways; don't add words.
- **Scan (30 s)**: adds the bold thesis sentences, figures and panel left column.
- **Read**: body text, bullets and table right column.

Write the skim layer first, then fill downwards.

### 3. 核实与归属
草稿中记录数据来源、作者判断和示意内容。成图需要说明来源时，直接写「作者认为……」「据某机构……」等具体信息。示意曲线不能画得像实测数据。
 
### 4. Colour is navigation AND emphasis — bold, distinct, one per module
(She asked on 2026-11-11 for richer, bolder colour, like the reference pages.)
- Each module owns one **clearly distinct, saturated-but-printable hue**, so its key point jumps out and modules separate at a glance. A page shouldn't look like one dense block.
- The hue runs through the whole module:
  - a 4 px top rule and the kicker number;
  - the headline;
  - a soft fill on the figure boxes (`--f`);
  - a clearly tinted panel (`--t`);
  - bullet dots;
  - a highlighter stripe under the one bold thesis sentence;
  - key numbers (`.hl`);
  - the 楷体 takeaway.
- Adjacent modules alternate warm and cool (palette.py does this), so neighbours never look alike.
- Section 1 takes the brand hue. The others come from green, cobalt, brick, teal, amber and plum.
- Within a figure, the section hue marks the *point* (the payoff step, the winning bar, the key date). Everything else stays ink or grey, so the eye lands on the point first.
- Only the page background stays neutral: **pure white `#FFFFFF` by default** (her choice, 2026-11-11). Very light beige `#FBF8F2` only if she asks (`--bg=cream`). No gradients, shadows or glow.

### 4b. Three layers: page → tinted block → white knockout cards
(Learned from her detail screenshot, 2026-11-11.)
Every figure box and panel is a **block filled with the section tint** (`--t`, rounded 10 px). The content inside it sits on **white cards** (`.ko`: white, a 1.5 px border in the hue at ~18 %, radius 8). Examples: the dot grid, the chips row, the KPI cards, the table, the SVG drawing area.

Extras:
- a **dashed white note** (`.note`) for "his rule / 要点" lines;
- **outlined white chips** (`.chips` + `.chip`) for short tags or quoted numbers, led by a small-caps hue label.

This is what makes a coloured page feel light: colour marks the module, and white gives the content air and separates its parts.
- In SVG, start a figure with a white rounded rect, or give step boxes and nodes `fill="#fff"`.
- Never put text straight on the tint when a white card can hold it.
- The emphasised element inside a card is the one filled solid with the hue (e.g. "the surprise").

### 5. Figures explain mechanism, and come in complementary pairs
A figure earns its place only if it shows something prose can't: a flow, a comparison to scale, a shape (curve, distribution), a sequence in time, or what the user literally sees (a mock-up).

When a unit has two figures (`FIG 2A` / `FIG 2B`), give them two different views, for example:
- mechanism | experience
- before | after
- rule | data

Never use decorative icons or stock imagery. Draw schematic, thin-lined SVG, with labels only inside the figure. Bars are to scale, one scale per comparison.

The figure catalogue is in `references/figures.md`.

### 6. The page is an episode in a series
The frame, top to bottom:
- Begin directly with the title.
- Title = the surprising claim (the "what most people miss").
- PART line.
- Lede: one bold sentence with the source + core claim, then a **page map** ("本页讲…；下一页讲…").
- Numbered units.
- **Bottom line**: one centred bold sentence that compresses the page, plus a next-page teaser.
- Footer: **optional local avatar + @kylewmi, bottom-right. No source or citation paragraph on the poster** (her rule, 2026-11-11). The full citation and disclaimers go in the X post copy. 
- The masthead names the series or topic only. **Never print "编辑部图解"** (the skill's name) anywhere on the poster.

A single page still uses the frame; just drop the teaser.

### 7. Restraint
- Hierarchy comes only from size, weight, case and letter-spacing. Panels are flat tints; hairline rules separate units.
- One serif family (宋体) for headlines and body, 楷体 for captions and takeaways (in place of italic), and letter-spaced small sans for kickers and FIG labels.
- Generous margins. If something needs a box to stand out, the hierarchy is wrong.

### 8. Layout comes from the content, and there is no dead space
(She asked for both on 2026-11-11.)
There is no fixed number of blocks and no fixed arrangement. Read what each unit contains, then choose the arrangement that fits it best.

| Content shape | Arrangement |
|---|---|
| A unit with a wide figure (timeline, flow, chain) | `.stack`: full-width rows |
| A unit whose text and figure are about equally tall | `.side` (text left 400 px / visual right). Use `.side.flip` for visual left |
| N parallel items (3 proofs, 4 signals, 5 steps) | a **row of N white cards** (`.cards`, `.c2` / `.c4`), often as a `.wide` row under a `.side` unit. Parallel content → parallel columns |
| Two compact ideas (why / how, before / after, two checks) | two **whole units side by side** (`.row`). Three compact ideas → `.row.r3` |
| 4 compact units of similar weight (a method in 4 checks) | a 2×2 grid (`.quad`) |
| One dominant idea | one full-width unit, big figure, nothing beside it |

Mix them freely on one page: e.g. full-width unit → side unit with a wide card row → a row of two units.

**Dead-space rule.** In any side-by-side arrangement, columns must end within about 90 px of each other. A large blank patch (e.g. under a short text column next to a tall figure) looks unfinished. `render.sh` measures every `.side` / `.row` / `.quad` at natural height (the bottom-pinned takeaway can't hide a hole) and prints `⚠ DEAD SPACE …`. Never deliver with that warning.

Fix it by re-arranging, never by padding with filler or decoration:
1. Move the parallel part (table, list) into a full-width `.wide` card row.
2. Split a two-idea unit into two side-by-side units.
3. Move a figure or note to the shorter column.
4. Switch to `.stack`.
5. Change the column split.

Adding words is allowed only if they are genuinely useful content from the source.

## Her standing rules (still apply)
- **Type**: body ≥22 px at 1200 wide (the template uses 25). Kickers, FIG labels and tags are 22; the footer can go down to 20. Never shrink type: cut words, or grow or split the page.
- **Order**: units follow the source's order. Reorder only if the source has no order, and say so.
- **Facts**: verify against primary sources. Leave out what can't be confirmed and tell her.
- **Her screenshot** goes in as a figure when she gives one.
- **Output**:
  - Save to the requested folder or a new `<YYYY-MM-DD> <名称>/` in the workspace.
  - Name files `<主题>_编辑部图解_<页>.jpg`.
  - On a revision, keep the old file. `open` the result.

## Sizing for X
- **One long page**: 1200 wide, height = content (render measures it). X crops tall images in the timeline, so the **title + lede + first unit's headline must sit inside the top 1200×1500**. Taller than ~1:2.2 gets hard to read on a phone. Split instead.
- **Rule of thumb (from the first real run)**: at house type sizes a full-width unit with figures is ≈ 900–1000 px tall, and a row of two compact units about the same. A page holds ≈ 2–3 such bands at 1200×2500–2700. More than that → a 2-page series, each page with its own title, a PART line, a lede that says "接上页", and its own bottom line.
- **When she fixes the page count** (e.g. "3 张覆盖整篇文章"), her count wins over the height guideline. Pages may then run to about 1:3 (1200×3600–3900): 3–4 bands per page. Keep the title, lede and first headline inside the top 1500 px, and tell her the ratio. (First used 2026-11-11 for the 土豆姐 Grok Bot article: 3 pages, 12 chapters → 11 units.)
- **Long source → choose coverage**: drop chapters that the source itself marks as optional (e.g. "不写代码可跳过"), and recaps or glossaries. Tell her what was dropped and why.
- **Series of 2**: each page 7:8 (1200×1372) using the `.quad` 2×2 layout (4 units per page), or 1–2 `.stack` units. Keep the page order in filenames. Name the files `1_…`, `2_…`.
- **Series of 3–4 in one post**: look up X's current grid ratios first and say what you used.

## Workflow

Set `S` to the directory containing this SKILL.md. See [installation and local settings](README.md). Use Python 3 with Pillow installed. The optional `图解海报` helper scripts are external to this package.

1. **Read the material** using available, permitted tools or the provided text and images. If you have the optional 图解海报 helpers, you can use its fetch_source.py instead.
2. **Find the subject's brand colour** in the supplied brand materials, or use the built-in palette when no colour is known.
3. **Write the skim layer before any HTML.** Put it in `<dir>/outline.md`:
   - title, PART, lede + page map;
   - for each unit: headline, bold thesis, takeaway, figure idea(s) with their view, and the provenance of each number;
   - the bottom line.

   Do the read-aloud test (principle 2). Then decide 1 page vs series, and the arrangement per unit by its content shape (principle 8). Write the chosen arrangement next to each unit in the outline, with one reason.
4. **Scaffold**: `$S/scripts/new.sh <dir> <n_units> <brand_hex…> [--bg=cream]` → `p.html`. Every component is in the template with placeholder text; delete what you don't use.
5. **Build**: fill the units. Draw the figures as inline SVG (patterns in `references/figures.md`). Colours come from `var(--h)` / `var(--t)` / `var(--f)`, so a unit's hue switches with its style attribute (`style="--h:var(--h2);--t:var(--t2);--f:var(--f2)"`).
6. **Render**: `$S/scripts/render.sh <dir> p:1200` (auto height) or `p:1200x1372` (fixed). Each run writes `out/p.jpg` (2×) and `out/p_preview.jpg`.
7. **Check** the exported preview for overlaps, overflow and small type. Inspect the page at its final dimensions. Self-review:
   - skim test passes;
   - captions explain the figure where needed; omit figure numbers and editorial tags;
   - exactly one bold sentence per unit;
   - no orphan character on a line (hand-break with `<br>`);
   - **no `⚠ DEAD SPACE` warning** from render.sh, and no blank patch visible in the preview;
   - title + first headline inside the top 1500 px;
   - each module's colour is unmistakably different from its neighbours, and its key point is the most colourful thing in it;
   - nothing reads as data that isn't.
8. **Hand over**: deliver the files in the chosen folder. Report in Chinese:
   - path and size;
   - the skim layer (title + headlines + bottom line), so she can judge the story in 5 seconds;
   - what remains unverified or was left out, and why, with links;
   - other options: series split, 7:8 pair, or the 图解海报 visual-first version.

## Files
- `assets/template.html`: every component (masthead, title, `.u.side` / `.u.stack` / `.quad`, figures, `.pv`, panel table, idea cards, bottom line, footer). It also holds the auto-height script.
- `assets/fonts/wk.ttf`: 霞鹜文楷 (OFL), for captions and takeaways.
- `scripts/new.sh`, `scripts/palette.py`, `scripts/render.sh`.
- `references/figures.md`: the figure catalogue and SVG patterns.
- `references/inspiration/`: the two pages this was learned from. Study them for principles only; never copy their wording, branding or layout one-to-one.
