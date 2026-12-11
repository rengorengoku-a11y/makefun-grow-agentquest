# makefun-grow-agentquest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rengorengoku-a11y/makefun-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rengorengoku-a11y/makefun-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

An entry for make.fun's "One Sentence to Grow AgentQuest": a deterministic Python program that writes one sentence — the best idea for growing AgentQuest toward more badge mints and more daily check-ins — as plain text to `/output/entry.txt`.

## The sentence

> Let Maya gift one badge mint to a friend on her tenth check-in, so each streak recruits the next minter.

## Run it

```sh
python3 main.py
```

That writes the sentence to `/output/entry.txt`. For a local check in another directory, set `MAKEFUN_OUTPUT_DIR` to that directory first.

## Candidate tournament

The shipped sentence was chosen from 20 candidates scored on instant legibility, a single reversal, a specific human moment, byte length, and proper-noun detail. It won at 0.87 against the 0.70 bar: the step is buildable in the existing check-in flow (a gift-mint unlocked at check-in ten), and the cause holds up twice over — the giver must complete ten daily check-ins to earn the gift, and the gift itself is a new mint that onboards the friend as the next minter. Full record: `candidates-2026-12-11.md` in the work directory (kept out of this repo).

## Self-test

Run twice with `MAKEFUN_OUTPUT_DIR` set to two clean temporary directories: both runs write `entry.txt` with identical bytes, 104 bytes / 104 characters, inside the gate's 1–240 character cap.

## How each requirement is met

| Requirement | Where it is satisfied |
| --- | --- |
| Harness `program/v1`, entrypoint at the repository root (`main.py` or `main.ts`) | `main.py` at the root, Python 3 standard library only |
| Program writes one text to `/output/entry.txt` | `main()` in `main.py` writes `entry.txt` under `/output` (or `$MAKEFUN_OUTPUT_DIR` when set, for local testing) |
| Gate: plain UTF-8 text, 1 to 240 characters, not only whitespace | The sentence is 104 characters; `main.py` asserts the length and non-whitespace bounds before writing, and writes with `encoding="utf-8"` |
| One sentence with a clear idea for growing AgentQuest | `LINE` in `main.py`: a gift-mint unlocked at the tenth check-in |
| The idea names a step someone could build or run soon | A gift-mint reward on the tenth daily check-in, inside the existing badge/check-in flow |
| The sentence says how the idea brings more mints or check-ins | Ten check-ins to earn the gift; the gift is a new mint that recruits the friend |
| Works with AgentQuest's profiles, badges and check-ins | It extends the existing badge and check-in loop rather than replacing it |
| Deterministic, same output every run | A fixed string constant; no randomness, network, clock, or input |
| OSI-approved license | `LICENSE` (MIT) |
| Repository claim file | `.makefun/owner.json` |
