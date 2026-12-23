<h1 align="center">BeforeU-report</h1>

<p align="center">
  <img alt="License: MITNC-1.0" src="https://img.shields.io/badge/license-MITNC--1.0-red.svg">
  <img alt="Agent Skill" src="https://img.shields.io/badge/Agent-Skill-4B5563.svg">
</p>

<p align="center">
  面向学生课程交付物的本地 agent skill：用于课程作业、实验报告、小报告、论述题、练习题、源文档填空、数据分析作业、截图附件、参考文献和提交前检查。
</p>

<p align="center">
  <img alt="BeforeU-report 导入 meme" src="assets/beforeu-report-import-meme.jpeg" width="720">
</p>

## 更新日志

### 2026-06-14

- SKILL：Word/DOCX 拟人排版改成数值硬规则（标题居中加粗、正文黑色宋体约 12pt、1.5 倍行距、首行缩进 2 字符、不加装饰性视觉）。
- SKILL：新增 DOCX 闭环硬规则（officecli validate + get/view 反读实际结构，清理 docProps 元数据）。
- SKILL：新增 DOCX 工具分层选型——officecli 默认引擎、Pandoc `--reference-doc` 做 Markdown/LaTeX→DOCX、docxtemplater 填老师模板、Word/WPS 为分页与视觉权威，python-docx 仅兜底。
- SKILL：非 DOCX 路径明确优先级 Typst+PDF > LaTeX；公式统一行内 `$...$`；渲染检查补分页实测与中文字体本机修复口径。
- SKILL：小报告/论述题加三料合并门槛、列举编号实测计数、独立见解反例边界、短句要点式文风、字数区间实测校验。
- SKILL：边界新增不编造个人信息（署名用真名、学号默认不写）；Review 与最终回复补字数核对、列举计数、最终版/中间版标注。
- README：移除 Codex 专属徽章，校验路径去本地绝对路径，工具名表述中性化。

## 目录

- [更新日志](#更新日志)
- [适合场景](#适合场景)
- [它会帮你做什么](#它会帮你做什么)
- [安装教程](#安装教程)
- [必选依赖](#必选依赖)
- [使用方式](#使用方式)
- [工作原则](#工作原则)
- [常见模式](#常见模式)
- [文件结构](#文件结构)
- [校验](#校验)
- [许可证](#许可证)

## 适合场景

- 课程作业、课堂练习、练习册答案整理。
- 实验报告、实验数据计算、误差分析、思考题。
- 小报告、课程短文、论述题、材料分析题。
- Word 源文档填空、作业模板补全、格式保留。
- CSV、表格、计算结果、截图附件和数据分析作业。
- 生物、化学、计算类课程的结果整理和提交前检查。

## 它会帮你做什么

| 能力 | 说明 |
| --- | --- |
| 拆题清单 | 先确认每道题、每个附件、指定数量和提交要求，避免漏题。 |
| 原件保护 | 不直接覆盖老师给的源文件，优先复制到工作副本。 |
| 内容完成 | 按题干写答案、报告、计算、分析、结论和思考题。 |
| 文档填空 | 保留源文档版式，在原题下方或指定位置填写。 |
| 引用整理 | 作业要求来源时，补充可靠来源，不编造文献。 |
| 提交前 review | 从老师视角检查漏题、占位符、附件、文件名、路径痕迹和格式问题。 |

## 安装教程

推荐直接把项目地址发给你正在使用的 agent，让它自动安装：

```text
https://github.com/beforeugone520/BeforeU-report 帮我安装这个 skill 吧
```

这句话适合发给任意支持本地 skill 的 agent。安装后，用下面这句话检查它是否已经识别：

```text
你能使用 beforeu-report 这个 skill 吗？
```

也可以手动安装。

Codex：

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
git clone https://github.com/beforeugone520/BeforeU-report.git \
  "${CODEX_HOME:-$HOME/.codex}/skills/beforeu-report"
```

Claude Code：

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/beforeugone520/BeforeU-report.git \
  ~/.claude/skills/beforeu-report
```

OpenCode：

```bash
mkdir -p ~/.config/opencode/skills
git clone https://github.com/beforeugone520/BeforeU-report.git \
  ~/.config/opencode/skills/beforeu-report
```

如果已经安装过，更新时进入对应目录运行：

```bash
git pull
```

## 必选依赖

BeforeU-report 支持 LaTeX 和 Typst 工作流。生成正式报告、公式文档或 PDF 前，skill 会先检查必选依赖；如果缺失，会先尝试帮用户安装，再继续生成。

| 依赖 | 必选 | 用途 | 检查命令 |
| --- | --- | --- | --- |
| Typst | 是 | 渲染 `.typ` 源稿和整洁 PDF | `typst --version` |
| LaTeX | 是 | 渲染 `.tex` 源稿，支持复杂公式和传统报告格式 | `xelatex --version` |
| Pandoc | 否 | 可选格式转换增强 | `pandoc --version` |

安装或更新后建议先运行：

```bash
python3 scripts/check_dependencies.py
```

如果提示缺少必选依赖，运行：

```bash
python3 scripts/install_dependencies.py
python3 scripts/check_dependencies.py
```

Linux 下脚本会优先使用可用包管理器自动安装，例如 `apt-get`、`dnf`、`yum` 或 `pacman`；macOS 下会尝试使用 `brew`。如果系统不支持自动安装，脚本会输出手动安装命令。

LaTeX 支持 `xelatex`、`lualatex` 或 `pdflatex`。中文课程报告推荐优先安装 `xelatex`。

## 使用方式

支持显式触发的 agent 中可以直接调用：

```text
$beforeu-report 帮我完成这份实验报告，并做提交前检查
```

也可以自然语言触发：

```text
帮我把这个 Word 作业模板填完，保留原格式，最后检查有没有漏题。
```

```text
这些 CSV 是实验数据，帮我算结果、写误差分析，再整理成课程报告。
```

```text
帮我写一篇课程小报告，需要有自己的观点和参考来源，别写得太像论文综述。
```

需要公式或 PDF 排版时可以这样说：

```text
帮我把这份实验报告整理成 Typst 和 PDF，公式用 LaTeX 风格写，生成前先检查依赖。
```

```text
这份作业有推导公式，帮我输出 .tex 源稿和 PDF。
```

## 工作原则

- 保护原件：不直接覆盖老师给的源文件。
- 按题干完成：拆清每道题、每个交付项和指定数量。
- 使用真实材料：不伪造数据、截图、命令输出、检索结果或实验结果。
- 风格克制：有源文档时优先保留原格式；没有源文档时适度整理。
- 老师视角 review：交付前检查漏题、占位符、格式、附件和文件名。
- 清理需确认：不会自动删除中间文件，清理前必须让用户确认。

## 常见模式

### 实验报告

常用结构：

- 题目
- 实验目的
- 实验原理
- 仪器与试剂
- 实验步骤
- 数据与计算
- 结果与讨论
- 误差分析
- 实验结论
- 思考题

计算内容需要包含公式、代入、单位换算和最终结果。数据异常时应写成异常结果分析，不强行得出正常结论。

### 手写友好

当用户说“手写”“抄写”“只要文字”“别太长”“适中”“方便抄”等表达时，输出完整但不冗长的版本，便于抄写。

### 源文档填空

当用户提供 Word 文档、练习册、作业模板或题干模板时：

- 从原件副本开始工作。
- 保留原题干和样式。
- 在指定位置填写答案。
- 不额外添加封面、复杂样式或报告式重排。

### 小报告与论述题

重点检查：

- 主问题和补充问题是否都覆盖。
- 是否要求列举固定数量。
- 是否要求独立见解。
- 是否要求参考文献或信息来源。
- 是否需要结合多个角度分析。

### 数据分析与截图

涉及 CSV、命令输出、在线工具、BLAST、截图或实时检索结果时，应优先使用真实工具结果和可靠来源。

## 文件结构

```text
beforeu-report/
  SKILL.md
  agents/
    openai.yaml
  scripts/
    check_dependencies.py
    install_dependencies.py
    dependency_utils.py
  tests/
    test_dependencies.py
  README.md
  LICENSE
  AGENTS.md
  requirements-dev.txt
```

`SKILL.md` 是 agent 读取的核心说明。`README.md` 面向开源使用者，说明安装和使用方式。

## 校验

使用 skill creator 的 quick validator（路径以本机 skill-creator 安装位置为准）：

```bash
python3 <skill-creator>/scripts/quick_validate.py /path/to/beforeu-report
```

## 许可证

MITNC-1.0（MIT + NO CLAUDE）
