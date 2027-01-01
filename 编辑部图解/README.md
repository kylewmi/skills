# 编辑部图解

把文章、报告或方法拆成读者能跟着推理的长图。每节先给判断，再讲依据，用一张图说明机制，最后留下一句值得记住的话。长文可以拆成系列。

> 把这份报告做成两张编辑部图解。第一张讲发生了什么，第二张解释原因，并标出判断成立的条件。

## 安装

复制整个 `编辑部图解` 文件夹到 `~/.agents/skills/`，保留目录名和内部结构。使用已有的本地版本时，请先比较文件，避免覆盖自己的改动。工作流和排版要求见 [SKILL.md](SKILL.md)。

脚本需要 zsh、Python 3、Pillow 9.1 或更新版本，以及 Google Chrome 或 Chromium。以下命令适用于 macOS。打开终端，进入本技能目录，运行以下命令。

```zsh
python3 -m venv .venv
export PYTHON="$PWD/.venv/bin/python"
"$PYTHON" -m pip install 'Pillow>=9.1'
work="$HOME/编辑部图解示例"
./scripts/new.sh "$work" 2 '#235975'
```

打开工作目录的 `p.html`，替换标题、正文和图表。模板中的组件供选用，按 [图形示例](references/figures.md) 绘制需要的图，删掉未使用的部分。节数参数用来生成配色，实际章节由 HTML 决定。保留末尾的高度测量脚本。

在同一个终端运行以下命令，按内容高度导出。

```zsh
./scripts/render.sh "$work" p:1200
```

检查 `out/p_preview.jpg` 和两倍分辨率的 `out/p.jpg`。如果出现 `DEAD SPACE`，先调整并排的图文高度再导出。需要固定尺寸时可使用 `p:1200x1372`，先确认所有内容都能放下。

## 本地设置

- `PYTHON` 指向装有 Pillow 的 Python 解释器，默认使用 `python3`。如果 Chrome 没有安装在 macOS 的标准位置，请把 `CHROME` 设置为浏览器可执行文件的完整路径。
- 默认使用 [@kylewmi](https://x.com/kylewmi) 的头像和署名。制作自己的作品时，请在新建页面前替换 `assets/avatar.jpg` 和 `assets/template.html` 中的署名。删除头像后可只保留文字。已有页面使用工作目录中的 `me.jpg`。
- 从原文直接制作时不需要另装其他技能。原工作流提及的「图解海报」辅助工具可选，未包含在此目录中。
- [霞鹜文楷](https://github.com/lxgw/LxgwWenKai/tree/v1.330) v1.330 随附 [SIL 开源字体许可证](assets/fonts/OFL.txt)。参考图片用于学习编排，版权归各自的权利人。
