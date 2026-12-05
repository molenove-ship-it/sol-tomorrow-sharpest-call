"""SOL Tomorrow: The Sharpest Call Wins.

Writes a one-or-two-sentence Solana price call for tomorrow to
/output/entry.txt. The call is a fixed, deterministic string: no input,
no network, no randomness. A built-in gate check refuses to write an
entry that would fail the competition gate (UTF-8 text, 1-300 chars,
not only whitespace).
"""

import os

ENTRY = (
    "SOL closes tomorrow near $61.50, sliding from today's $64 after "
    "losing $68 support on heavy selling and falling open interest, "
    "with the $62.35 low giving way as momentum traders press "
    "shorts below the 50-day average. "
    "The call fails if SOL reclaims $70, the level it was rejected "
    "from on Dec 4."
)

OUTPUT_PATH = "/output/entry.txt"


def gate_check(text):
    """Mirror of the competition gate: 1-300 UTF-8 chars, not blank."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 300:
        raise ValueError(
            "entry is %d characters, gate requires 1-300" % len(text)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != encoded.decode("utf-8"):
        raise ValueError("entry is not valid UTF-8")
    return True


def main():
    gate_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(ENTRY)))


if __name__ == "__main__":
    main()
