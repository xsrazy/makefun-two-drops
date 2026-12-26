"""A Memorial in the Pot.

Entry for the make.fun bounty "Two Drops Left: The
Passive-Aggressive Coffee Machine Note". Writes one polite,
passive-aggressive line for the shared coffee machine to
/output/entry.txt, exactly the same bytes on every run: a
thank-you for the two drops that prove coffee existed here,
and a kind request for a fresh pot instead of a memorial.
The line won a head-to-head duel between assistant-made
candidates and GPT+ candidates, where "memorial" landed the
sting and the laugh in a single closing word.
"""

import os

LINE = (
    "Thank you for leaving two drops, just enough to prove coffee "
    "existed here. Next time, kindly make a fresh pot instead of "
    "a memorial."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, LINE.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
