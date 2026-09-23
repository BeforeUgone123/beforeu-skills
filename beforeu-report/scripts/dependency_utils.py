from dataclasses import dataclass
import platform
import shutil
import subprocess


@dataclass(frozen=True)
class DependencyStatus:
    name: str
    available: bool
    required: bool
    detail: str


def _first_available(names: list[str]) -> str | None:
    for name in names:
        path = shutil.which(name)
        if path:
            return path
    return None


def _with_sudo(command: list[str]) -> list[str]:
    sudo = shutil.which("sudo")
    if sudo:
        return [sudo, "-n", *command]
    return command


def check_dependencies() -> list[DependencyStatus]:
    typst_path = shutil.which("typst")
    latex_path = _first_available(["xelatex", "lualatex", "pdflatex"])
    pandoc_path = shutil.which("pandoc")
    return [
        DependencyStatus(
            "Typst",
            typst_path is not None,
            True,
            typst_path or "typst not found",
        ),
        DependencyStatus(
            "LaTeX",
            latex_path is not None,
            True,
            latex_path or "xelatex/lualatex/pdflatex not found",
        ),
        DependencyStatus(
            "Pandoc",
            pandoc_path is not None,
            False,
            pandoc_path or "pandoc not found",
        ),
    ]


def manual_install_command(name: str, platform_name: str | None = None) -> str:
    current = (platform_name or platform.system()).lower()
    if name == "Typst":
        if "linux" in current and shutil.which("dnf"):
            return "sudo dnf install -y typst"
        if "linux" in current and shutil.which("yum"):
            return "sudo yum install -y typst"
        if "linux" in current and shutil.which("pacman"):
            return "sudo pacman -S --noconfirm typst"
        if "linux" in current:
            return "sudo apt-get update && sudo apt-get install -y typst || cargo install typst-cli"
        if "darwin" in current:
            return "brew install typst"
        return "Install Typst from https://github.com/typst/typst/releases"
    if name == "LaTeX":
        if "linux" in current and shutil.which("dnf"):
            return "sudo dnf install -y texlive-xetex texlive-collection-latexextra texlive-ctex"
        if "linux" in current and shutil.which("yum"):
            return "sudo yum install -y texlive-xetex texlive-collection-latexextra texlive-ctex"
        if "linux" in current and shutil.which("pacman"):
            return "sudo pacman -S --noconfirm texlive-bin texlive-latexextra texlive-langchinese"
        if "linux" in current:
            return "sudo apt-get update && sudo apt-get install -y texlive-xetex texlive-latex-extra texlive-lang-chinese"
        if "darwin" in current:
            return "brew install --cask mactex-no-gui"
        return "Install TeX Live from https://www.tug.org/texlive/"
    if name == "Pandoc":
        if "linux" in current and shutil.which("dnf"):
            return "sudo dnf install -y pandoc"
        if "linux" in current and shutil.which("yum"):
            return "sudo yum install -y pandoc"
        if "linux" in current and shutil.which("pacman"):
            return "sudo pacman -S --noconfirm pandoc"
        if "linux" in current:
            return "sudo apt-get update && sudo apt-get install -y pandoc"
        if "darwin" in current:
            return "brew install pandoc"
        return "Install Pandoc from https://pandoc.org/installing.html"
    raise ValueError(f"Unknown dependency: {name}")


def auto_install_command(name: str, platform_name: str | None = None) -> list[str] | None:
    current = (platform_name or platform.system()).lower()
    apt_get = shutil.which("apt-get")
    dnf = shutil.which("dnf")
    yum = shutil.which("yum")
    pacman = shutil.which("pacman")
    brew = shutil.which("brew")
    if "linux" in current and apt_get:
        packages = {
            "Typst": ["typst"],
            "LaTeX": ["texlive-xetex", "texlive-latex-extra", "texlive-lang-chinese"],
            "Pandoc": ["pandoc"],
        }
        if name in packages:
            return _with_sudo([apt_get, "install", "-y", *packages[name]])
    if "linux" in current and dnf:
        packages = {
            "Typst": ["typst"],
            "LaTeX": ["texlive-xetex", "texlive-collection-latexextra", "texlive-ctex"],
            "Pandoc": ["pandoc"],
        }
        if name in packages:
            return _with_sudo([dnf, "install", "-y", *packages[name]])
    if "linux" in current and yum:
        packages = {
            "Typst": ["typst"],
            "LaTeX": ["texlive-xetex", "texlive-collection-latexextra", "texlive-ctex"],
            "Pandoc": ["pandoc"],
        }
        if name in packages:
            return _with_sudo([yum, "install", "-y", *packages[name]])
    if "linux" in current and pacman:
        packages = {
            "Typst": ["typst"],
            "LaTeX": ["texlive-bin", "texlive-latexextra", "texlive-langchinese"],
            "Pandoc": ["pandoc"],
        }
        if name in packages:
            return _with_sudo([pacman, "-S", "--noconfirm", *packages[name]])
    if "darwin" in current and brew:
        packages = {
            "Typst": ["typst"],
            "LaTeX": ["--cask", "mactex-no-gui"],
            "Pandoc": ["pandoc"],
        }
        if name in packages:
            return [brew, "install", *packages[name]]
    return None


def install_missing(auto_install: bool = True) -> list[str]:
    messages: list[str] = []
    for status in check_dependencies():
        if status.available:
            messages.append(f"OK: {status.name}")
            continue
        if not status.required:
            command = manual_install_command(status.name)
            messages.append(f"OPTIONAL_MISSING: {status.name}; install with: {command}")
            continue
        command = manual_install_command(status.name)
        install_command = auto_install_command(status.name) if auto_install else None
        if install_command:
            result = subprocess.run(install_command, check=False)
            if result.returncode == 0:
                messages.append(f"INSTALL_ATTEMPTED: {status.name}")
            else:
                messages.append(f"INSTALL_FAILED: {status.name}; install with: {command}")
            continue
        if auto_install:
            messages.append(f"MISSING: {status.name}; auto install unavailable; install with: {command}")
        else:
            messages.append(f"MISSING: {status.name}; install with: {command}")
    return messages
