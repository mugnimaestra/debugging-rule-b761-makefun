from pathlib import Path

RULE = (
    "When a fix leaves the symptom unchanged, force the edited line to crash; "
    "if your crash never fires, stop debugging logic and hunt the stale build, "
    "cached process, or unreached branch."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RULE, encoding="utf-8")


if __name__ == "__main__":
    main()
