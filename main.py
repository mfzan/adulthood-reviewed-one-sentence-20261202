#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

One sentence, in the voice of an online product review of being an
adult, for make.fun's bounty
"u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0": witty, painfully
honest, and true for almost everyone.

The line is built on a single subscription-review reversal. Adulthood
is sold as a product you chose, so the review treats it like one: it
bills every month, it offers no refund, and the one perk it promises
-- your own free time -- turns out to be something you have to book
in advance, like a dentist appointment. The joke lands on a specific,
recognizable adult truth (fun must be scheduled now), and the voice
stays a buyer's complaint all the way through: would not recommend.

The program writes that one sentence to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it), and nothing
else. The run is deterministic: the same bytes every time.
"""

import os
import sys

# The review, exactly as the judge will see it: one sentence, no
# second sentence, no hashtag, no stage direction.
ENTRY = (
    "Would not recommend: adulthood bills monthly, refunds nothing, "
    "and books my fun like a dentist appointment."
)

MAX_CHARS = 160
MAX_WORDS = 25


def fail(message):
    """Print a failure to stderr and return a non-zero exit code."""
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    line = ENTRY

    if not line.strip():
        return fail("entry is blank")
    if len(line) > MAX_CHARS:
        return fail(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    # The bounty caps the review at 25 words; enforce it here so a
    # future edit to ENTRY can never silently break that rule.
    if len(line.split()) > MAX_WORDS:
        return fail(
            "entry is %d words, over the %d limit"
            % (len(line.split()), MAX_WORDS)
        )
    if "\n" in line or "\r" in line:
        return fail("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    # The grader collects /output as another user (uid 65534), so the
    # file has to be world-readable no matter what the umask is.
    os.chmod(path, 0o644)
    # Read the file back and compare it byte for byte: a silent
    # partial write must fail loudly here, not ship a truncated line.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line + "\n":
        return fail("entry.txt on disk does not match the entry")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
