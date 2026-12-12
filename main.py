import os
from pathlib import Path

TEXT = "Session expired. Your 80-page thesis has been given a Viking funeral."


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
