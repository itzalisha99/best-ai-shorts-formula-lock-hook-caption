"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes the formula to /output/entry.txt. Stdlib only, deterministic:
the same bytes on every run. The formula is a 278-character dense
template (gate: 1-280 chars) covering all five judged criteria:
hook lock (first 2s), caption system, retention beat map, tool chain,
applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept" (30s faceless Short).
"""

import os

ENTRY = (
    "HOOK 0-2s: alarm 06:00, blurred $. 'My AI made money overnight.' "
    "Loop: how much? CAPTIONS word-by-word, bold white low-center, "
    "payoff $ yellow. BEATS 5 agent 02:00, 10 03:30, 15 05:00, 20 fail, "
    "25 balance shown, 28 loop-back 'Tonight?' "
    "TOOLS Kling 9:16, 11Labs 1x, CapCut 30fps."
)

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def verify_written():
    """Read the file back and prove it is the formula, inside the gate."""
    with open(OUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 280, f"entry length {len(written)} outside 1-280"
    assert written.strip(), "entry is only whitespace"
    print(f"verified: {len(written)} chars, matches ENTRY, inside 1-280 gate")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)
    print(f"wrote {OUT_PATH}: {len(ENTRY)} chars")
    verify_written()


if __name__ == "__main__":
    main()
