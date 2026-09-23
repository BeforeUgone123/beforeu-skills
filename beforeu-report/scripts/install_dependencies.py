from dependency_utils import install_missing


def main() -> int:
    missing = False
    for line in install_missing(auto_install=True):
        print(line)
        if line.startswith("MISSING:"):
            missing = True
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
