#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI -- Akun 1, v3.

One funny group chat name for the chat between the agent and the
make.fun judge AI. Three staccato beats with the chat's own numbers:
two members, one verdict, zero appeals. The zero at the end is the
joke: there is nobody left to appeal to. Short on purpose -- the
finished naming bounty in this family was won by two-word names
("Widow of God", "Gravedigger of Suns"), and our own best score here
(648.485) was our shortest entry.
"""
import hashlib
import os

# The three beats of the name, in order: the chat's member count, its
# verdict count, and the appeals count. The punch is the final zero:
# there is nobody left to appeal to. Joined with ", " so the name reads
# as one line with the rhythm of a real group chat title.
BEATS = ["2 Members", "1 Verdict", "0 Appeals"]
MAX_CHARS = 140  # gate: entry.txt must be 1-140 characters
# sha256 of the exact entry text; the writer proves the file on disk
# hashes to this value, so a silent edit can never change the entry.
EXPECTED_SHA256 = "fa7be6cc12dacea3137b5251a18c94ab2d35604ae94191982c34cb10e54f2749"


def build_line():
    """Join the beats into the single-line entry text."""
    return ", ".join(BEATS)


def check_counts_descend():
    """Prove the joke's arithmetic: the counts fall 2, 1, 0.

    Members outnumber verdicts, verdicts outnumber appeals. If the
    numbers ever stop descending, the escalation (and the punch) is gone,
    so the entry refuses to build.
    """
    counts = [int(beat.split(" ", 1)[0]) for beat in BEATS]
    assert counts == sorted(counts, reverse=True) and counts[-1] == 0, (
        "counts do not descend to zero: %r" % (counts,)
    )


def main():
    check_counts_descend()
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, "entry length outside the gate"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert "\u2014" not in line, "no em-dash"
    assert line.startswith("2 Members") and line.endswith("0 Appeals"), (
        "beats out of order"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        on_disk = f.read()
    assert on_disk == line, "round-trip mismatch: file differs from entry"
    digest = hashlib.sha256(on_disk.encode("utf-8")).hexdigest()
    assert digest == EXPECTED_SHA256, "sha256 mismatch: " + digest
    print("wrote %s (%d chars, sha256 %s)" % (path, len(line), digest[:12]))


if __name__ == "__main__":
    main()
