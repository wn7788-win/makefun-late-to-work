"""Entry for make.fun: The Funniest One-Line Excuse for Being Late to Work."""

from pathlib import Path

TEXT = (
    "Sorry — my smart lock updated overnight and spent twenty minutes "
    "deciding whether I still lived at my own address."
)


MAX_CHARS = 140  # this bounty's /output/entry.txt character gate


def main() -> None:
    # Guard the one-line contract before writing the entry.
    assert "\n" not in TEXT, "entry must be a single line"
    assert 0 < len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars, limit {MAX_CHARS}"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
