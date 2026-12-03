#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Emits exactly one joke about office life as /output/entry.txt.
No network, no clock, no randomness: the same input bytes produce the
same output bytes on every run, so the grader sees identical text twice.
"""

import hashlib
import os
import sys

JOKE = "I told my manager I was burned out, so he added it to the agenda as a recurring item."

# Pinned by the trial run after the joke was chosen; the program refuses
# to emit anything unless the text still matches both pins exactly.
EXPECTED_CHARS = 85
EXPECTED_SHA256 = "ddd70178f28a3ccb5252631ff3b9b5956b0329ee66e69323421eecb88ab3b51b"

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def die(message):
    sys.stderr.write("entry failed: " + message + "\n")
    raise SystemExit(1)


def main():
    text = JOKE
    if not text.strip():
        die("joke is only white space")
    if not 1 <= len(text) <= 200:
        die("joke is %d characters, gate needs 1-200" % len(text))
    if len(text) != EXPECTED_CHARS:
        die("joke is %d characters, pinned %d" % (len(text), EXPECTED_CHARS))
    raw = text.encode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        die("joke sha256 %s, pinned %s" % (digest, EXPECTED_SHA256))
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "wb") as handle:
        handle.write(raw)
    with open(OUT_FILE, "rb") as handle:
        back = handle.read()
    if back != raw:
        die("output file differs from the joke")
    if hashlib.sha256(back).hexdigest() != EXPECTED_SHA256:
        die("output file hash differs from the pin")
    print("wrote %d characters to %s" % (len(text), OUT_FILE))


if __name__ == "__main__":
    main()
