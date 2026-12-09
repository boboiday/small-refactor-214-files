"""Write the one-line commit message entry."""

from pathlib import Path

ENTRY = "refactor(core): extract one helper; 214 files changed, +12,407/-12,408 — net −1 line, so technically smaller"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
