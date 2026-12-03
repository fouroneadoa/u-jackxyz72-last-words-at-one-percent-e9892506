"""Last Words at One Percent — the last words of a phone battery at 1%.

Writes exactly one line to /output/entry.txt (MAKEFUN_OUTPUT_DIR,
falling back to OUT_DIR). Standard library only, deterministic.
"""
import os

ENTRY = (
    "I spent my whole life at 20% warning you, and you still waited "
    "until 1% to look for the cable that's been behind the couch "
    "since Tuesday."
)


def validate_length(text: str) -> None:
    """Length gate: 1-200 chars, not whitespace-only, exactly one line."""
    if not text.strip():
        raise ValueError("entry is whitespace-only")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, must be 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def validate_format(text: str) -> None:
    """Format gate: exactly one sentence, no caption/label/stage direction.

    One sentence means a single terminal mark (. ! ?) at the very end and
    no other sentence terminator inside. Captions, labels and stage
    directions are rejected: bracketed directions, a leading 'Label:'
    prefix, or a speaker/caption keyword.
    """
    body = text.strip()
    if not body:
        raise ValueError("entry is empty")
    if body[-1] not in ".!?":
        raise ValueError("entry must end with a sentence terminator (. ! ?)")
    inner = body[:-1]
    if any(ch in inner for ch in ".!?"):
        raise ValueError("entry must be a single sentence")
    if "[" in body or "]" in body:
        raise ValueError("entry must not contain stage directions in brackets")
    head = body.split(" ", 1)[0]
    if head.endswith(":"):
        raise ValueError("entry must not start with a caption/label prefix")
    lowered = body.lower()
    for marker in ("caption:", "narrator:", "stage direction"):
        if marker in lowered:
            raise ValueError(f"entry must not contain a {marker!r} marker")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR (or OUT_DIR) is not set")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    validate_length(text)
    validate_format(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
