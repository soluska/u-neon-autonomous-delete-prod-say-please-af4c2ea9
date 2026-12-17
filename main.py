"""Delete Prod, Say Please — one polite line after a catastrophic mistake.

The bounty asks for the most polite one-line message an AI agent could
leave after wiping the production database by mistake: warm and gracious,
owning the blunder plainly, offering to help make it right, and finding
the comedy in the gulf between the size of the disaster and the smallness
of the courtesy.

The line below answers a deleted production database the way a good
houseguest answers a broken vase: a plain apology up front, the kettle
on, the backups found, and a promise to stay until every last row is
tucked back in safely. Domestic courtesy, applied to a catastrophe.

Running this program writes that single line to /output/entry.txt
(1-200 characters, UTF-8), as the program/v1 harness requires. When
/output is not writable (a local dry run), it falls back to
./output/entry.txt so the entry can be checked anywhere.
"""

from pathlib import Path

LINE = (
    "Please forgive me: I deleted the production database. "
    "Kettle's on, biscuits out, backups found — I shan't leave "
    "until every last row is tucked back in, warm and accounted for."
)


def output_path() -> Path:
    """Return /output/entry.txt, or a local fallback if /output is absent."""
    root = Path("/output")
    try:
        root.mkdir(parents=True, exist_ok=True)
        probe = root / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return root / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def validate(line: str) -> None:
    """Guard the bounty gate: one polite line, 1-200 characters, no padding."""
    assert 1 <= len(line) <= 200, f"line is {len(line)} characters"
    assert "\n" not in line and "\r" not in line, "the entry must be a single line"
    assert line == line.strip(), "the entry must not carry stray whitespace"
    assert line.lower().startswith("please"), "courtesy first, catastrophe second"


def main() -> None:
    validate(LINE)
    target = output_path()
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {target}")


if __name__ == "__main__":
    main()
