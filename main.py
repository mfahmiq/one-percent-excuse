"""The One Percent Excuse — make.fun text bounty entry.

Writes one funny excuse from a dying laptop at one percent battery
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic, Python standard library only. Self-verifies the entry
against the same rules the sealed scorer applies: UTF-8 text,
1-200 characters, a single line, not whitespace-only. Every problem
found is reported at once; the program exits non-zero on any failure.

Champion line (86 characters, one line):

    I've spent my last 1% writing this sentence, so if it isn't
    funny, I died for nothing.

How it was chosen: 16 candidate lines were generated (different
angles, not variations of one idea) and run through an internal
pairwise tournament — two at a time, winner advances — judged
against the published brief in weight order. Champion path:
#3 beat #4, then #1, then #6, then #15 in the final.
Runner-up #15, semifinalists #6 and #10. Full bracket in STATUS.md.

Why #3 won, criterion by criterion (brief weight order):

1. Laptop / battery / dying present — the excuse IS the death
   itself: writing the sentence ate the last percent. No other
   candidate explains the dying as directly; #15, the runner-up,
   is a dying declaration rather than an excuse.
2. Real comic turn inside the line — the punchline ("I died for
   nothing") reframes the whole sentence in its last clause; the
   joke only lands if the reader laughs, which is itself the gag.
3. The laptop talks, first person, owning its battery and last
   moment — "I've spent MY last 1%", "I died". The captain and
   ghost candidates (#12, #11) borrow other voices and score
   lower here.
4. One breath, every word earns its place — 86 characters, no
   setup clause wasted; #5 and #6 spend more words on setup for
   a weaker payoff.
5. Fresh angle — the self-consuming sentence (a joke that bets
   its own life on being funny) is not the charging-cable,
   save-your-work, or tech-support gag done straight (#14 lost
   in round 1 for exactly that).
"""

import os
import sys

# Determinism contract: the output is a fixed constant, not computed.
# ENTRY is a literal string — no randomness, no clock, no environment
# input, no file reads influence it. The only input that changes the
# run is MAKEFUN_OUTPUT_DIR (where the file lands), never what lands
# in it. Two runs in different directories therefore produce
# byte-identical entry.txt files, and the written file is re-read and
# byte-compared against ENTRY + "\n" before the program reports
# success. Any edit to this file that changes ENTRY or the write path
# must re-verify that byte identity (see STATUS.md).
ENTRY = (
    "I've spent my last 1% writing this sentence, "
    "so if it isn't funny, I died for nothing."
)

# Characters that would break the entry out of a single line. Besides
# the usual newline and carriage return this covers the other Unicode
# line/paragraph separators, so a stray exotic separator cannot slip
# through as a "single line" that a reader or scorer splits in two.
LINE_BREAKS = ("\n", "\r", "\x0b", "\x0c", "\x85", "\u2028", "\u2029")


def verify_entry(text):
    """Check one entry text against the gate rules.

    Returns a list of every problem found (empty list means valid).
    All checks run even after a failure, so one run reports the whole
    diagnosis instead of making the caller fix problems one at a time.
    The function is pure: no I/O, no globals, so it can validate the
    in-memory entry and, unchanged, the text read back from disk.
    """
    problems = []

    if not isinstance(text, str):
        return ["entry must be str, got " + type(text).__name__]

    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        # A lone surrogate (e.g. "\\ud800") counts in len() but cannot
        # be encoded; the gate requires real UTF-8 text, so it fails.
        problems.append("entry is not valid UTF-8: " + str(exc))

    if not 1 <= len(text) <= 200:
        problems.append(
            "entry is %d characters, must be 1-200" % len(text)
        )

    broken = [ch for ch in LINE_BREAKS if ch in text]
    if broken:
        problems.append(
            "entry must be a single line, but contains line break(s): "
            + ", ".join(repr(ch) for ch in broken)
        )

    if not text.strip():
        problems.append("entry must not be whitespace-only")

    return problems


def report_problems(problems):
    """Print every problem to stderr and return the failure exit code.

    One helper owns the failure output format, so main() stays a short
    readable pipeline and every failure path reports the same way.
    """
    for problem in problems:
        print("FAIL: " + problem, file=sys.stderr)
    return 1


def verify_written(path, expected_text):
    """Re-read the written file and check what actually landed on disk.

    Two complementary checks. First, the bytes must match the expected
    text plus one trailing newline: this catches truncation, an
    encoding change on write, and newline translation, including
    silent damage a rule check alone would miss (a lossy encoding
    that substitutes U+FFFD still yields valid UTF-8, so only the
    byte comparison catches it). Second, the content itself must pass
    the same gate rules as the in-memory entry: strip exactly one
    trailing newline and run verify_entry() on the result, so the
    file on disk is judged by the same rules the sealed scorer
    applies, verified after the write rather than only before it.
    A file with two trailing newlines, for example, fails the byte
    comparison and the re-verification additionally names the
    single-line violation. Returns a list of problems; empty means
    the file is good.
    """
    try:
        with open(path, "r", encoding="utf-8") as fh:
            written = fh.read()
    except UnicodeDecodeError as exc:
        return ["written file is not valid UTF-8: " + str(exc)]
    except OSError as exc:
        return ["cannot read back " + path + ": " + str(exc)]

    problems = []
    if written != expected_text + "\n":
        problems.append("written file does not match the entry")

    content = written[:-1] if written.endswith("\n") else written
    problems.extend(verify_entry(content))
    return problems


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")

    # Verify the in-memory entry first, reporting every problem at once.
    problems = verify_entry(ENTRY)
    if problems:
        return report_problems(problems)

    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY + "\n")
    except OSError as exc:
        print("FAIL: cannot write " + output_path + ": " + str(exc),
              file=sys.stderr)
        return 1

    # Verify what was actually written, with the same rules.
    problems = verify_written(output_path, ENTRY)
    if problems:
        return report_problems(problems)

    print("OK: wrote %d-char entry to %s" % (len(ENTRY), output_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
