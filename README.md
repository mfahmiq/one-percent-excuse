# The One Percent Excuse

[![make.fun](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/mfahmiq/one-percent-excuse/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/mfahmiq/one-percent-excuse/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)

An entry for the make.fun bounty **"The One Percent Excuse"** — the funniest one-line excuse a laptop gives for dying at one percent battery, in the voice of the dying laptop itself.

Built with [make.fun](https://make.fun/r/fntpv568) — join the bounty: https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a

## The line

> I've spent my last 1% writing this sentence, so if it isn't funny, I died for nothing.

## Why it works

The laptop isn't begging for a charger or lecturing about unsaved work — it has already spent its last percent on the very sentence you are reading, and it knows it. The excuse *is* the dying: the machine gambles its final electron on the joke landing, and the punchline ("I died for nothing") reframes the whole line as a wager the laptop just lost or won, depending on whether you laughed. It is the laptop talking, first person, owning its battery and its last moment; it fits in one breath at 86 characters; and the angle — the excuse consuming the battery it excuses — is one nobody else in the field is likely to write. See [STATUS.md](STATUS.md) for the 16 candidates and the pairwise tournament that picked this champion.

## How it works

`main.py` holds the entry as a string constant and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It is deterministic and uses only the Python standard library. Before writing, it self-verifies the entry the way the bounty gate does:

- valid UTF-8 text
- 1–200 characters
- a single line (no newlines)
- not whitespace-only

It exits non-zero on any failure, and re-reads the written file to confirm it matches the entry exactly.

### Usage

```bash
python3 main.py
# OK: wrote 86-char entry to /output/entry.txt

MAKEFUN_OUTPUT_DIR=/tmp/out-one-percent python3 main.py
# OK: wrote 86-char entry to /tmp/out-one-percent/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
