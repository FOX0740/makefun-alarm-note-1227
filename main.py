"""Your Alarm Clock Writes Your Excuse Note: one-line entry.

Writes a single original line, in the alarm clock's own voice and
well under the 200-character cap, to ``entry.txt`` in the output
directory.  The output directory comes from the ``OUTPUT_DIR``
environment variable when set (local testing and the grade-local
process driver), otherwise ``/output`` as the bounty rules specify.
Standard library only, deterministic.
"""

import os

# The note: the clock owns the blame, but only just barely.
LINE = (
    "Dear boss: I rang at seven, he negotiated like a hostage, and "
    "I accepted nine snoozes because nobody pays me enough to "
    "witness that face again."
)


def main():
    """Write the line to ``<output>/entry.txt``, world-readable."""
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # The grader reads outputs as another user; keep the file 0644.
    os.chmod(path, 0o644)
    # Read back and verify: exactly the one line, inside the cap, so
    # a truncated or garbled write fails loudly here, not at grading.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n" and len(LINE) <= 200, written


if __name__ == "__main__":
    main()
