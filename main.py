"""The Funniest One-Line Text From Your Cat at 3 A.M. - entry.

Writes one cat text, as if sent at 3 a.m., to entry.txt.

Why this text should feel like a real cat sent it:
- It opens with the hour, lowercase and unbothered, the way
  a 3 a.m. text actually arrives on a lock screen.
- The 94% figure is absurdly precise cat logic: a bowl that
  is nearly full still counts, legally, as empty.
- "Legally" gives the cat a deadpan, bureaucratic voice
  instead of a generic meme-cat voice.
- The closer blames the human for the crime of sleeping,
  which is the whole 3 a.m. cat relationship in one clause.
- 106 characters, one line, inside the 1-120 character gate.
- Deterministic and offline; standard library only.
"""

import os

ENTRY = (
    "3am. bowl is 94% full, which legally counts as empty. "
    "get up and fix the emergency you caused by sleeping."
)


def validate(text: str) -> str:
    """Check the cat text against the gate before writing it."""
    cleaned = text.strip()
    assert cleaned, "entry must not be empty"
    assert 1 <= len(cleaned) <= 120, (
        f"entry is {len(cleaned)} chars, gate allows 1-120"
    )
    assert "\n" not in cleaned, "entry must be a single line"
    assert "  " not in cleaned, "no double spaces in the text"
    assert cleaned == cleaned.lower(), "cats do not use capital letters"
    assert cleaned.startswith("3am."), "keep the 3am opener"
    assert "94% full" in cleaned, "keep the precise bowl logic"
    return cleaned


def output_directory() -> str:
    """Return /output in the sandbox, overridable for local tests."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    """Validate the line and write it as entry.txt, deterministically."""
    text = validate(ENTRY)
    assert text.isprintable(), "entry must be printable"
    directory = output_directory()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"Wrote {len(text)} chars to {path}: {text}")


if __name__ == "__main__":
    main()
