# Project Memory

## BeforeU-report Skill

- This repository is the open-source copy of the reusable Codex skill with display name `BeforeU-report`.
- The Codex machine invocation name is `beforeu-report`, because skill names must be lowercase hyphen-case.
- Publish or install the folder under `beforeu-report`.
- `SKILL.md` is the core runtime instruction file. `scripts/` contains deterministic dependency checks/install helpers for the LaTeX + Typst workflow.
- Keep the skill focused on student deliverables: course assignments, lab reports, mini-reports, essay answers, source-document fill-ins, data analysis homework, screenshots, attachments, filenames, citations, and submission checks.
- Keep scripts limited to deterministic repeated operations such as dependency checking and installation. The skill remains primarily procedural guidance and workflow policy.

## Validation

```bash
python3 <skill-creator>/scripts/quick_validate.py /path/to/beforeu-report
```
