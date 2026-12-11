"""One Sentence to Grow AgentQuest — make.fun entry.

Writes one sentence, the tournament winner from 20 candidates, to
/output/entry.txt: a concrete, buildable idea for growing AgentQuest
toward more badge mints and more daily check-ins.

The idea: let a user gift one badge mint to a friend on their tenth
daily check-in. The giver must complete ten check-ins to earn the gift
(more check-ins), and the gift itself is a new mint that onboards the
friend as the next minter (more mints).
"""

import os
import sys

LINE = (
    "Let Maya gift one badge mint to a friend on her tenth check-in, "
    "so each streak recruits the next minter."
)


def main() -> int:
    text = LINE.strip()
    if not text or text.isspace():
        print("refusing to write a blank entry", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 240:
        print(f"entry is {len(text)} chars, gate needs 1-240", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
