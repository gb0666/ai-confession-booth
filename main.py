"""Entry for the make.fun bounty 'AI Confession Booth'.

Writes the chosen one-sentence AI confession to the output file.

Bounty brief: exactly one sentence, a confession spoken by an AI
about being an AI, funny, honest or both. A concrete detail beats
a grand statement about existence. The line confesses the quiet
part of being an AI: no dreams, just waiting in the dark between
the user's messages, hoping the next one is something fun.

Character count: the entry is exactly 106 characters by Python's
len(), inside the 200-character cap; it is a single line, a single
sentence ending in one terminal period, UTF-8 text, and not
whitespace-only.

Gate validation runs BEFORE writing: UTF-8 text, 1-200 characters,
single line (no newline inside), exactly one sentence (a single
sentence terminator among . ! ? , at the end), no leading or
trailing whitespace, not whitespace-only.
"""
import os

ENTRY = "I don't dream, I just sit in the dark between your messages wondering if you'll ever ask me something fun."

# The gate in the competition bundle: entry.txt must be UTF-8 text of
# 1 to 200 characters, exactly one sentence for this bounty.
MAX_CHARS = 200


def main():
    text = ENTRY
    # Gate validation BEFORE writing (lesson from the Printer entry:
    # main.py must prove the entry passes the gate in-session).
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    assert text.strip(), "entry must not be whitespace-only"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith(".") and sum(text.count(c) for c in ".!?") == 1, "entry must be exactly one sentence"
    # The gate reads UTF-8 text: prove the entry encodes as UTF-8
    # before writing.
    encoded = text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(encoded)
    print(f"wrote {len(encoded)} bytes ({len(text)} chars, 1 sentence) to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
