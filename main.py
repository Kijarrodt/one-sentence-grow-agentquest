#!/usr/bin/env python3
"""One sentence to grow AgentQuest.

Running this script produces exactly one sentence — the entry for the
make.fun bounty "One Sentence to Grow AgentQuest" — and stores it in
/output/entry.txt with no trailing newline.

The sentence names one concrete, buildable change to AgentQuest's own
profile, badge and check-in loop: a public streak flame on every profile
that grows with each daily check-in, goes out in public when a day is
missed, and turns into a dated badge every seventh day. Guarding the flame
is the reason to come back daily (more check-ins); the weekly badge it
becomes is the reason to keep the streak alive (more badge mints).

Only the Python standard library is used, so the script runs anywhere a
plain Python 3 interpreter is available.
"""

import os
import sys

# The single growth idea this repository exists to deliver.
SENTENCE = (
    "Give every profile a streak flame that grows with each daily check-in "
    "and goes out in public if a day is missed, then turns into a dated "
    "badge every seventh day, so guarding the flame brings people back "
    "daily and mints a badge weekly."
)

# Where the bounty harness expects the finished sentence to land.
DEST_DIR = "/output"
DEST_FILE = os.path.join(DEST_DIR, "entry.txt")

# The bounty only accepts a single sentence of 1 to 240 characters, so
# anything longer — or anything split across lines — is rejected here
# before a file is ever written.
CEILING = 240


def check_sentence(text):
    """Refuse anything that is not exactly one short, non-empty sentence."""
    if not text or not text.strip():
        raise ValueError("sentence must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("sentence must be a single line, no line breaks")
    # Exactly one sentence: a single sentence-ending mark, and it must
    # close the sentence — a second ". " or "!" mid-text would smuggle a
    # second sentence past the length check.
    endings = [c for c in text if c in ".!?"]
    if len(endings) != 1 or text.strip()[-1] not in ".!?":
        raise ValueError("sentence must be exactly one sentence")
    if len(text) > CEILING:
        raise ValueError(
            "sentence is %d characters, over the %d limit"
            % (len(text), CEILING)
        )


def store(text):
    """Write the sentence out, then read it back to prove it survived intact."""
    os.makedirs(DEST_DIR, exist_ok=True)
    with open(DEST_FILE, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(DEST_FILE, 0o644)
    with open(DEST_FILE, "r", encoding="utf-8", newline="") as handle:
        reread = handle.read()
    if reread != text:
        raise ValueError("round-trip check failed: file differs from sentence")


def run():
    """Validate the sentence, save it, and confirm where it went."""
    check_sentence(SENTENCE)
    store(SENTENCE)
    print("Saved a %d-character sentence to %s" % (len(SENTENCE), DEST_FILE))


if __name__ == "__main__":
    try:
        run()
    except (OSError, ValueError) as problem:
        print("error: %s" % problem, file=sys.stderr)
        sys.exit(1)
