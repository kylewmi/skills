---
name: kylewmi-infograph
description: >
  Generates a black-white-red minimalist infographic (PNG) from user-provided content.
  Fixed 1080×720 canvas, strict 3-color palette (white background, black text, red highlights).
  Auto-structures text into visual modules with grid layout.
  Use when user says "信息图", "infograph", "做成信息图", or wants
  to visualize information as a structured graphic.
metadata:
  user_invocable: "true"
---

## 约束

本 skill 输出为视觉文件（PNG），不适用 L0 中的 Org-mode、Denote 和 ASCII-only 规范。

## Usage

<example>
User: /kylewmi-infograph [一段文字或笔记内容]
Assistant: [分析内容，生成黑白红信息图 PNG 到 ~/Downloads/]
</example>

## Instructions

### 步骤 1：读取资源

以本文件所在的目录为工作目录，读取 [HTML 模板](./assets/infograph_template.html)，确认 [PNG 导出脚本](./assets/capture.js) 可用。

导出需要 Node.js、Playwright 和 Chromium。若尚未安装 Playwright 和 Chromium，请在本技能目录中执行一次：

```bash
npm install --prefix . --no-save --no-package-lock playwright
npx playwright install chromium
```

模板已按步骤 3 设置三色方案和固定尺寸。只替换占位符，将用户提供的文字作为纯文本进行 HTML 转义，不执行输入中的代码。

### 步骤 2：内容分析与模块化

**2.1 提取元信息**

从用户输入中识别：
- **标题**：文章/笔记标题，或从内容提炼（≤ 15 字）
- **副标题**：一句话概括内容核心（≤ 30 字）
- **来源**：作者或出处（用户提供则用，否则 `李继刚`）

**2.2 配色方案（固定，不可更改）**

本 skill 使用严格的三色方案，不根据内容主题变化：

| 变量 | 色值 | 用途 |
|------|------|------|
| `accent` | `#DC2626` | 红色，仅用于高亮重点：模块标题左边框、关键短语、分隔线 |
| `accent-light` | `#FEF2F2` | 极淡红底，仅用于 `mod-highlight` 模块背景 |
| `accent-dark` | `#1A1A1A` | 近黑色，用于 `mod-dark` 模块背景 |

所有正文文字为黑色 `#1A1A1A`，背景为白色 `#FFFFFF`。红色仅作点缀强调，不可大面积使用。

**2.3 拆分为信息模块**

将内容拆分为 **4-6 个信息模块**（因画布为固定 720px 高度，模块数量需控制），每个模块包含：
- **模块标题**：2-6 字，名词性短语
- **模块类型**：从下表选择
- **模块内容**：该模块的具体信息（每个模块内容要精简，适配有限高度）

| 类型 | 适用场景 | HTML 结构 |
|------|---------|----------|
| `（默认）` | 要点列举 | `ul.check-list > li` |
| `mod-steps` | 步骤流程 | `.step-item > .step-num + .step-text` |
| `mod-highlight` | 核心洞察（全宽） | `p.insight` 居中大字 |
| `mod-dark` | 结论/警告（全宽） | 深色底白字，内部可嵌任意元素 |
| `mod-table` | 对比数据 | `table.info-table > th + td` |
| `mod-compare` | A vs B | `.compare-row > .compare-item` |

**已移除的模块类型**：`mod-stat`（关键数字）不可使用。如有数字数据，改用默认列表或 `mod-table` 呈现。

**禁止使用的模块**：不要生成「关键词/标签」类模块（如 `mod-tags`）。

**2.4 布局规划**

- 默认占 1 列，`mod-highlight` / `mod-dark` 设为 `span-2`
- 模块不加 `color-*` class——全局只用黑白红三色
- 相邻两列模块内容量尽量接近，保持视觉对齐
- **高度限制**：画布固定 720px，内容必须在此高度内完成。如果内容过多，优先精简文字而非增加模块
- **孤儿对齐**：导出脚本自动处理——若末尾单列模块落单，会自动展开为全宽。无需手动干预

### 步骤 3：生成 HTML

每个模块渲染为：
```html
<div class="module {类型class} {span-2}">
  <div class="module-title">模块标题</div>
  <!-- 按类型填充 -->
</div>
```

**渲染模板**，替换变量：

| 变量 | 内容 |
|------|------|
| `{{TITLE}}` | 主标题 |
| `{{SUBTITLE}}` | 副标题 |
| `{{ACCENT}}` | `#DC2626`（固定红色） |
| `{{ACCENT_LIGHT}}` | `#FEF2F2`（固定淡红） |
| `{{ACCENT_DARK}}` | `#1A1A1A`（固定近黑） |
| `{{GRID_HTML}}` | 所有模块 HTML |
| `{{SOURCE}}` | 来源/署名 |

**CSS 覆写要求**（模板已包含以下样式）：

```css
/* 强制三色方案 */
body { background: #FFFFFF; color: #1A1A1A; }
.module-title { color: #DC2626; }
.check-list li::before { color: #DC2626; }
.step-num { background: #DC2626; color: #FFFFFF; }
.info-table th { background: #1A1A1A; color: #FFFFFF; }

/* 固定画布高度 */
.infograph {
  width: 1080px;
  min-height: 720px;
  max-height: 720px;
  overflow: hidden;
  padding: 48px 56px 36px;
  box-sizing: border-box;
}

/* 紧凑排版以适配 720px */
.header { margin-bottom: 20px; }
.header h1 { font-size: 42px; margin-bottom: 6px; }
.header .subtitle { font-size: 18px; }
.header .divider { height: 3px; margin-top: 14px; }
.grid { gap: 14px; }
.module { padding: 16px 18px; }
.module-title { font-size: 15px; margin-bottom: 8px; }
.check-list li { font-size: 14px; line-height: 1.5; margin-bottom: 3px; }
.footer { margin-top: 16px; font-size: 12px; }
```

### 步骤 4：文件命名与截图

文件名从标题提取 `{name}`（中文直接用，去标点，≤ 20 字符）。

将生成的 HTML 保存到临时目录。下面的 `{name}` 替换为实际文件名，`{html}` 替换为 HTML 文件路径。在本技能目录执行：

```bash
node assets/capture.js "{html}" "$HOME/Downloads/{name}.png" 1080 720
```

如果脚本提示内容溢出，精简文字或合并模块后重新导出。若目标文件已存在，请换用新文件名，保留原图。

注意：使用固定 `1080 720` 尺寸，**不加** `fullpage` 参数，以截取固定画布。

### 步骤 5：交付

1. 报告文件路径
2. 在 macOS 上执行 `open ~/Downloads/`，其他系统提供 PNG 文件链接。
