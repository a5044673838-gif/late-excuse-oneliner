"""Write one original late-excuse line to /output/entry.txt."""

from pathlib import Path

# 111 characters, within the 160-character limit.
LINE = (
    "Sorry I'm late - my houseplant staged an intervention about my "
    "screen time, and it made annoyingly good points."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
