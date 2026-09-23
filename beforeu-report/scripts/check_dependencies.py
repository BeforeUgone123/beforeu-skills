from dependency_utils import check_dependencies


def main() -> int:
    missing_required = False
    for status in check_dependencies():
        label = "OK" if status.available else "MISSING"
        required = "required" if status.required else "optional"
        print(f"{label}: {status.name} ({required}) - {status.detail}")
        if status.required and not status.available:
            missing_required = True
    return 1 if missing_required else 0


if __name__ == "__main__":
    raise SystemExit(main())
