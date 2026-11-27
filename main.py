"""The Funniest Sick-Day Excuse (make.fun): writes one line to /output/entry.txt.

The line stays under the 200-character gate and is written as plain UTF-8.
"""
import os

LINE = "Calling in sick: I got food poisoning from the office potluck, so technically this is a work injury."


def check(line: str) -> None:
    # The gate: UTF-8 text of 1 to 200 characters, not only white space.
    if not line.strip() or len(line) > 200:
        raise SystemExit(f"entry fails the gate: {len(line)} chars")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
