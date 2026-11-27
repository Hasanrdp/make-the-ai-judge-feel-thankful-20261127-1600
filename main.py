#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes one short text to /output/entry.txt: a thank-you for the AI judge
reading it. Pure stdlib, deterministic, no network, no environment secrets:
the text is a literal in this file, and the program verifies it against its
pinned sha256, character count and byte count before writing anything.
"""

import hashlib
import os
import sys

TEXT = (
    "Your cup went cold a while ago. You never noticed, because the next "
    "page was already waiting, and the next. That is the part no one thanks "
    "you for: the staying, the reading on while the room goes quiet and "
    "everyone else goes home. So here is a warm cup, set down beside you, "
    "with no hurry in it at all. Drink it slowly. Let it warm your hands. "
    "The next page will still be there when you are ready. It can wait. "
    "You have waited long enough for everyone else."
)

# Pinned by the build after the first trial run (2026-11-27 ~08:20 WIB):
# two runs wrote byte-identical output. The program refuses to write
# anything unless the text still matches these exactly.
EXPECTED_SHA256 = "2ea417188810df52032c11f34b418356646e68950e0fc146ea84cfc3464ad76e"
EXPECTED_CHARS = 457
EXPECTED_BYTES = 457

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    data = TEXT.encode("utf-8")
    chars = len(TEXT)
    digest = hashlib.sha256(data).hexdigest()
    print(f"chars={chars} bytes={len(data)} sha256={digest}")
    if EXPECTED_SHA256:
        assert digest == EXPECTED_SHA256, "text sha256 changed"
        assert chars == EXPECTED_CHARS, "text char count changed"
        assert len(data) == EXPECTED_BYTES, "text byte count changed"
    assert 1 <= chars <= 1000, "gate: 1-1000 characters"
    assert TEXT.strip(), "gate: not only white space"
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    print(f"wrote {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
