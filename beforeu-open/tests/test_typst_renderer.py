from pathlib import Path
from types import SimpleNamespace

import typst_renderer


def test_compile_typst_uses_paths_relative_to_compile_directory(tmp_path, monkeypatch):
    source = Path("run/_support/typst/目录.typ")
    output = Path("run/目录.pdf")
    full_source = tmp_path / source
    full_source.parent.mkdir(parents=True)
    full_source.write_text("#set text(lang: \"zh\")[目录]", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(typst_renderer.shutil, "which", lambda name: "/usr/bin/typst")

    def fake_run(command, cwd, text, capture_output):
        resolved_input = Path(cwd) / command[2]
        if not resolved_input.exists():
            return SimpleNamespace(returncode=1, stderr=f"input not found: {resolved_input}", stdout="")
        return SimpleNamespace(returncode=0, stderr="", stdout="")

    monkeypatch.setattr(typst_renderer.subprocess, "run", fake_run)

    typst_renderer._compile_typst(source, output)
