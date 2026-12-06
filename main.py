"""Machine-written warning label: one line, written to /output/entry.txt."""

import os

LINE = "WARNING: This human will read this label, ignore it completely, then ask me why nobody ever warned them."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
