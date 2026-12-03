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


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR (or OUT_DIR) is not set")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-200")
    if not text.strip():
        raise SystemExit("entry is whitespace-only")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
