import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import dependency_utils


def test_check_dependencies_reports_required_latex_and_typst(monkeypatch):
    monkeypatch.setattr(dependency_utils.shutil, "which", lambda name: f"/bin/{name}")

    statuses = dependency_utils.check_dependencies()

    by_name = {status.name: status for status in statuses}
    assert by_name["Typst"].required is True
    assert by_name["LaTeX"].required is True
    assert by_name["Pandoc"].required is False
    assert by_name["Typst"].available is True
    assert by_name["LaTeX"].detail == "/bin/xelatex"
    assert by_name["Pandoc"].detail == "/bin/pandoc"


def test_latex_available_when_any_supported_engine_exists(monkeypatch):
    def fake_which(name):
        if name == "lualatex":
            return "/usr/bin/lualatex"
        return None

    monkeypatch.setattr(dependency_utils.shutil, "which", fake_which)

    latex = [status for status in dependency_utils.check_dependencies() if status.name == "LaTeX"][0]
    assert latex.available is True
    assert latex.detail == "/usr/bin/lualatex"


def test_manual_install_commands_are_platform_specific():
    assert "typst" in dependency_utils.manual_install_command("Typst", "linux").lower()
    assert "texlive" in dependency_utils.manual_install_command("LaTeX", "linux").lower()
    assert "pandoc" in dependency_utils.manual_install_command("Pandoc", "darwin")


def test_install_missing_reports_system_tools_without_running(monkeypatch):
    statuses = [
        dependency_utils.DependencyStatus("Typst", False, True, "typst not found"),
        dependency_utils.DependencyStatus("LaTeX", False, True, "xelatex/lualatex/pdflatex not found"),
        dependency_utils.DependencyStatus("Pandoc", True, True, "/bin/pandoc"),
    ]
    monkeypatch.setattr(dependency_utils, "check_dependencies", lambda: statuses)
    monkeypatch.setattr(dependency_utils, "auto_install_command", lambda name: None)

    messages = dependency_utils.install_missing(auto_install=True)

    assert any(message.startswith("MISSING: Typst") for message in messages)
    assert any(message.startswith("MISSING: LaTeX") for message in messages)
    assert "OK: Pandoc" in messages


def test_install_missing_attempts_supported_system_install(monkeypatch):
    statuses = [
        dependency_utils.DependencyStatus("Pandoc", False, True, "pandoc not found"),
    ]
    calls = []
    monkeypatch.setattr(dependency_utils, "check_dependencies", lambda: statuses)
    monkeypatch.setattr(dependency_utils, "auto_install_command", lambda name: ["install", name])
    def fake_run(command, check=False):
        calls.append(command)
        return dependency_utils.subprocess.CompletedProcess(command, 0)

    monkeypatch.setattr(dependency_utils.subprocess, "run", fake_run)

    messages = dependency_utils.install_missing(auto_install=True)

    assert calls == [["install", "Pandoc"]]
    assert "INSTALL_ATTEMPTED: Pandoc" in messages


def test_auto_install_command_supports_dnf(monkeypatch):
    def fake_which(name):
        if name == "dnf":
            return "/usr/bin/dnf"
        if name == "sudo":
            return "/usr/bin/sudo"
        return None

    monkeypatch.setattr(dependency_utils.shutil, "which", fake_which)

    assert dependency_utils.auto_install_command("Pandoc", "linux") == [
        "/usr/bin/sudo",
        "-n",
        "/usr/bin/dnf",
        "install",
        "-y",
        "pandoc",
    ]


def test_install_missing_reports_failed_install(monkeypatch):
    statuses = [dependency_utils.DependencyStatus("Pandoc", False, True, "pandoc not found")]
    monkeypatch.setattr(dependency_utils, "check_dependencies", lambda: statuses)
    monkeypatch.setattr(dependency_utils, "auto_install_command", lambda name: ["install", name])
    monkeypatch.setattr(
        dependency_utils.subprocess,
        "run",
        lambda command, check=False: dependency_utils.subprocess.CompletedProcess(command, 1),
    )

    messages = dependency_utils.install_missing(auto_install=True)

    assert any(message.startswith("INSTALL_FAILED: Pandoc") for message in messages)


def test_missing_optional_pandoc_is_not_required(monkeypatch):
    def fake_which(name):
        if name in {"typst", "xelatex"}:
            return f"/bin/{name}"
        return None

    monkeypatch.setattr(dependency_utils.shutil, "which", fake_which)

    statuses = dependency_utils.check_dependencies()
    pandoc = [status for status in statuses if status.name == "Pandoc"][0]
    assert pandoc.available is False
    assert pandoc.required is False


def test_install_missing_skips_optional_missing(monkeypatch):
    statuses = [dependency_utils.DependencyStatus("Pandoc", False, False, "pandoc not found")]
    monkeypatch.setattr(dependency_utils, "check_dependencies", lambda: statuses)
    monkeypatch.setattr(dependency_utils, "manual_install_command", lambda name: "install pandoc")

    messages = dependency_utils.install_missing(auto_install=True)

    assert messages == ["OPTIONAL_MISSING: Pandoc; install with: install pandoc"]
