"""One-line excuse for forgetting a password, to /output/entry.txt."""

import os

LINE = (
    "I changed it to my cat's birthday for security, then remembered "
    "he's a rescue and nobody actually knows when that is."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
