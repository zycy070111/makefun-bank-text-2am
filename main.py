"""Your bank account texts at 2 a.m. to congratulate you on a very well-lit bad decision.

Joke / recipe mechanics:
Bank voice stays polite while numbers do the damage: a pricey emotional-support lamp versus $6.12 left, ending on 'excellent lighting' as false consolation.

The program is deliberately self-checking: it validates the contest
constraints before writing, then re-reads the file and asserts the bytes
on disk match the intended entry exactly, so a truncated or mangled
output can never pass silently.
"""

import os
from pathlib import Path

ENTRY = "Hi, it's your account: congrats on the $47 emotional-support lamp at 2 a.m. — we now have $6.12, but the lighting is excellent."
MAX_CHARS = 179


def validate(text: str) -> None:
    """Raise AssertionError if the entry breaks any contest constraint."""
    assert text.strip(), "entry must not be empty"
    assert text == text.strip(), "no leading/trailing whitespace allowed"
    assert "  " not in text, "no double spaces allowed"
    assert len(text) <= MAX_CHARS, f"{len(text)} chars exceeds cap of {MAX_CHARS}"

    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert ENTRY.endswith((".", "!", "?")), "entry should end with punctuation"


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY + "\n", encoding="utf-8")
    written = out_path.read_text(encoding="utf-8").rstrip("\n")
    assert written == ENTRY, "re-read output does not match ENTRY"
    print(f"Wrote {out_path} ({len(ENTRY)} chars, cap {MAX_CHARS})")
    print(ENTRY)


if __name__ == "__main__":
    main()
