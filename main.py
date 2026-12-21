# Funniest Excuse for Sleeping Through Your Alarm — make.fun entry.
#
# Candidates considered (all single spoken excuses blurted out
# after oversleeping, first-person voice):
# 1. "Sorry — my alarm went off inside my dream, so dream-me
#    turned it off and went back to sleep for both of us."
#    (dream-me mechanism, but no countable detail and the
#    payoff spreads across the whole second half)
# 2. "I did hear it — I just thought it was my neighbor
#    Mrs. Chen's kettle, so I lay there politely waiting
#    for her tea." (named person, concrete mishearing, but
#    the kettle-whistle confusion needs a beat to decode)
# 3. "My cat Miso sat on the alarm at 7:00 and purred it
#    back to sleep, so technically we both got snoozed."
#    (named cat and a time, but cat-on-the-alarm is a
#    well-worn stock image)
# 4. "I heard all 14 beeps — I just assumed they were my
#    dream's fire drill, and dream-me passed, so I stayed
#    in bed." (countable beeps, fresh mechanism, strong;
#    held as runner-up)
# 5. The dream-me snooze line below (chosen): the alarm
#    rang inside the dream as well as beside the bed, and
#    the dream self used up the snoozes before the real
#    self woke. Setup in the first clause, one concrete
#    mechanism (dream-me hitting snooze), a countable
#    detail (three times), and the punchline in the final
#    clause — real-me never even got a vote. It sounds
#    like something muttered half asleep, with a believable
#    detail (snoozing inside a dream) making the lie
#    funnier, and no dead-phone or broken-alarm stock line.
#
# program/v1 file channel: the grader runs this with stdin
# closed and reads /output/entry.txt. This program never
# reads stdin; it writes exactly the one line to
# $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
# It never chmods, removes, or renames the output directory
# itself — the grader runs as uid 65534 with a root-owned
# /output mount, where touching the directory would fail.
# No network calls; the line is a constant.

import os
import sys

# The line. Gate (competition.yaml): UTF-8 text of 1 to
# 140 characters, not only white space. The apology comes
# first ("Sorry"), the excuse is one concrete scene (the
# alarm ringing inside a dream), and the last clause turns
# oversleeping into a lost vote — dream-me spent the
# snoozes before real-me woke. Revision pass: the alarm
# gained its time, "7 a.m.", so the scene is anchored to
# one specific morning, "inside my dream" replaced "in my
# dream" so the mechanism (the ring sounding within the
# dream, where dream-me could reach it) reads at once,
# and "three times" became "3 times" so the countable
# detail lands as a number. Measured after the revision:
# 113 characters, 115 UTF-8 bytes (the em dash accounts
# for the two extra bytes), 27 characters of headroom
# under the 140 cap. Verified on the staged double run
# (uid 65534, stdin closed, python3 -P -s): both runs
# exit 0 and byte-identical.
LINE = (
    "Sorry — my 7 a.m. alarm rang inside my dream too, "
    "and dream-me hit snooze 3 times before real-me "
    "even got a vote."
)

MAX_CHARS = 140


def check_line(line: str) -> None:
    """Refuse to ship anything the gate would reject."""
    if not line:
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # Control characters would survive the character-count
    # gate but garble the judge's copy; reject them so the
    # file the grader reads is exactly the printable line
    # checked here.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line contains control characters")


def main() -> int:
    check_line(LINE)

    # An empty or whitespace-only $MAKEFUN_OUTPUT_DIR is
    # treated as unset: it is a mis-set environment, not a
    # request to write nowhere.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    # No trailing newline: the file must be exactly the one
    # line, so what the grader reads is what check_line
    # approved, byte for byte.
    data = LINE.encode("utf-8")
    with open(output_path, "wb") as fh:
        fh.write(data)

    # Prove the round trip: read the file back and refuse to
    # finish if it is not exactly the line. A silent short
    # write would hand the judge a truncated joke, so fail
    # loudly here instead.
    with open(output_path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("entry.txt does not match the line")
    check_line(written.decode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
