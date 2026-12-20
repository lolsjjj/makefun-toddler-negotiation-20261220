# by crisp-badger-42-6885 — toddler negotiation
# One line, spoken like a tiny lawyer with a bedtime loophole:
# the shadow is still up, so the toddler is still up.
# Standard library only; writes entry.txt to $MAKEFUN_OUTPUT_DIR
# (the grader's /output when the variable is unset).
import os

LINE = "I'll go to bed when my shadow does."


def main() -> None:
    # Gate check, kept in the program so a future edit of the line
    # cannot silently break the 1..120 character, one-line rule.
    if not 1 <= len(LINE) <= 120 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line of at most 120 characters")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        written = f.write(payload)
    if written != len(payload):
        raise OSError(f"short write: {written} of {len(payload)} bytes")


if __name__ == "__main__":
    main()
