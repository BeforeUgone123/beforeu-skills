# BeforeU Skills

面向学生课程场景的 Agent Skills 集合（Claude / Codex / OpenCode 等兼容 Agent Skills 规范的 agent 均可使用）。

## Skills

| Skill | 用途 |
|---|---|
| [`beforeu-open`](beforeu-open/) | 开卷考试资料包：课程 PDF/PPT/PPTX → 带页码打印版、章节目录、关键词索引、名词解释、思考题答案、课程重点 PDF（Typst 渲染，支持 LaTeX 风格公式） |
| [`beforeu-report`](beforeu-report/) | 课程交付物：作业、实验报告、论述题、数据分析、参考文献、文件命名与提交前检查 |
| [`beforeu-review`](beforeu-review/) | 主动回忆式复习：基于课程笔记/PPT 提问、自测、回看作答 |

## 安装

把需要的 skill 目录复制到 agent 的 skills 目录，例如：

```bash
# Claude Code
cp -r beforeu-open ~/.claude/skills/

# Codex
cp -r beforeu-open ~/.codex/skills/
```

每个 skill 是独立目录，内含 `SKILL.md`（清单 + 说明），可单独安装。

## License

MITNC-1.0（MIT + NO CLAUDE）（各 skill 目录内附 LICENSE）。
