"""Letter to my future self: one crypto lesson, kept short."""

import os

LINES = [
    "Dear future me,",
    "Bu Lastri's stall, 2:14 a.m.: down 40% in one red candle, hand "
    "shaking, you pressed Sell. Rp2,300,000 - the rent - gone in nine "
    "minutes. Oyen slept on your foot.",
    "Bu Lastri refilled your tea. \"My stall closes at three,\" she "
    "said. \"That screen never does.\"",
    "She was right: rent should never sleep on a screen. Now it sits in "
    "the bank; I trade only what I can watch fall calmly.",
    "If your hand shakes, read this first. That candle lasted nine "
    "minutes. Oyen stayed. Be Oyen.",
    "- Me, 2026",
]

LETTER = "\n".join(LINES)


def write_entry(text):
    """Write the letter where the grader looks for it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        os.chmod(path, 0o644)
        return path
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        path = os.path.join(fallback, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        os.chmod(path, 0o644)
        return path


def main():
    assert 1 <= len(LETTER) <= 500, len(LETTER)
    path = write_entry(LETTER)
    print(LETTER)
    print(f"\n[{len(LETTER)} characters -> {path}]")


if __name__ == "__main__":
    main()
