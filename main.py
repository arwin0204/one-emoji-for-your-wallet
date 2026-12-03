#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun bounty entry.

Writes exactly one emoji to /output/entry.txt: the single emoji that best
shows what my wallet looks like today.

The pick: HOLE (U+1F573 + VS16).

Why this one: my wallet today is not merely empty — it is a hole. Money
goes in and never comes back out. It is the funniest and most painfully
accurate wallet mood in a single glyph, and every trader understands it
instantly: a black hole where the balance used to be. The obvious pick,
money-with-wings, is what everybody submits; a hole is the sharper joke —
the wallet does not spend the money, it swallows it.

The program is deterministic and self-contained: no input, no network,
no randomness. It writes the emoji and nothing else — no words, no
letters, no numbers, no punctuation, no trailing newline.

Before writing, it verifies the payload is exactly one emoji: one
grapheme cluster (base character plus at most one variation selector),
so a stray second character can never slip into the entry.
"""

import os
import sys

EMOJI = "\U0001F573\uFE0F"  # 🕳️ HOLE, emoji presentation


def _is_single_emoji(text: str) -> bool:
    """True when text is exactly one emoji grapheme: a base char plus
    an optional VS16 variation selector, nothing else."""
    if len(text) not in (1, 2):
        return False
    if len(text) == 2 and text[1] != "\uFE0F":
        return False
    return True


def main() -> int:
    if not _is_single_emoji(EMOJI):
        print("error: payload is not exactly one emoji", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    return 0


if __name__ == "__main__":
    sys.exit(main())
