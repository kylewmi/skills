# Figure catalogue

Pick the figure by **what the reader needs to see**, never by what looks nice.

General rules for every figure:
- One idea per figure.
- Labels inside the figure are ≤8 characters.
- The caption names the view.
- A `.pv` tag goes on every figure.
- Colour comes from `var(--h)` (accent) and `var(--ink)` / `var(--mute)` (structure).
- SVG `viewBox` widths: ~300 for a half-width figure in `.side`, ~620 for full width in `.side`, ~1000 for `.stack`.

Text classes for SVG text: `.st` normal, `.sb` bold, `.sm` muted, `.sk` 楷体 note. All are 22 px+ at render scale. Keep the viewBox ≈ the rendered px width, so a font-size of 22 stays 22.

## Choosing the figure

| The reader needs to see… | Figure | Pair it with |
|---|---|---|
| Two models side by side (rented vs owned, old vs new) | **split schema**: two mini-flows under two headers, divided by a dashed rule; the weak path is dashed/greyed, the strong one solid in `--h` | a curve or number showing why it matters now |
| A process | **step stack**: numbered outlined boxes joined by short arrows; the last (payoff) step filled with `--h`; a `.sk` note under it | a mock-up of what the user sees at that step |
| Something happening over time | **curve**: a thin axis with 2–3 tick words, no values unless they are data; one mute curve vs one `--h` curve; `示意` if not data | — |
| A sweet spot / optimum | **bell or U curve** with a dashed vertical at the peak and a label | 3 tiles that sort examples into too-little / just-right / too-much (the right one filled) |
| Amounts compared | **bars to one scale** with the value at the end; the winner in `--h`, the rest light mute | a table of what each option is for |
| A share of a whole / proportion | a row of N small squares or people icons, k of them filled | — |
| Dates / a calendar | **timeline axis**: dots on a line, date above, job below; the critical date in the section hue with a callout box | a stat stack (big number + 2-line explanation, ×3) |
| How people read or perceive | **abstract page**: grey lines with the read parts in `--h` | big % tile beside it |
| A list of options / formats | **2×2 mini-cards**, each a tiny drawing + name | a table of "when to use which" |
| What the user literally sees | **mock-up**: chat bubbles, a form field, a button, a tweet card; label `示意` | the mechanism flow |
| Rankings / structure / a chain of entities | tree or chain with logos and labelled arrows | KPI stack |

## SVG snippets

```html
<!-- arrowhead: define once per svg -->
<defs><marker id="a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">
  <path d="M0 0L10 5L0 10z" fill="var(--h)"/></marker></defs>

<!-- step box: outlined, and the payoff step filled -->
<rect x="40" y="10" width="520" height="54" rx="5" fill="#fff" stroke="var(--h)" stroke-width="2"/>
<text class="st" x="300" y="45" text-anchor="middle" style="fill:var(--h)">1 · 设定关键词</text>
<rect x="40" y="250" width="520" height="54" rx="5" fill="var(--h)"/>
<text class="st" x="300" y="285" text-anchor="middle" style="fill:#fff;font-weight:700">4 · 成为订阅者</text>

<!-- bar to scale: width = value / max * full -->
<rect x="0" y="0" width="520" height="30" fill="var(--h)"/><text class="sb" x="530" y="24">≈2×</text>
<rect x="0" y="60" width="260" height="30" fill="var(--rule)"/><text class="sm" x="270" y="84">1×</text>

<!-- curve: mute vs hue -->
<path d="M20 160 C120 150 160 40 220 60 S300 150 360 160" fill="none" stroke="var(--mute)" stroke-width="2" opacity=".5"/>
<path d="M20 160 C140 160 170 70 230 70 L380 66" fill="none" stroke="var(--h)" stroke-width="3"/>

<!-- timeline dot: open = normal, filled hue = key date -->
<line x1="20" y1="60" x2="980" y2="60" stroke="var(--ink)" stroke-width="1.5"/>
<circle cx="200" cy="60" r="11" fill="var(--h)"/><circle cx="420" cy="60" r="11" fill="var(--paper)" stroke="var(--ink)" stroke-width="2"/>

<!-- chat-bubble mock-up -->
<rect x="20" y="20" width="300" height="50" rx="25" fill="#fff" stroke="var(--rule)"/>
<text class="st" x="44" y="53">评论：指南</text>
<rect x="160" y="90" width="420" height="80" rx="16" fill="var(--h)"/>
<text class="st" x="184" y="124" style="fill:#fff">想要指南？回复你的邮箱</text>
```

## Stat stack (HTML, not SVG)
```html
<div style="display:grid;grid-template-columns:auto 1fr;gap:14px 20px;align-items:center">
  <b style="font-size:44px;color:var(--h)">3 天</b><span>感恩节前：中位发送日</span>
  <b style="font-size:44px;color:var(--h)">61%</b><span>感恩节当周邮件与节日挂钩</span>
</div>
```
