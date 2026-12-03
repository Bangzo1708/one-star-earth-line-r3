"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of Earth, filed by a disappointed
alien tourist, to /output/entry.txt. Deterministic: no randomness, no
clock, no network, Python standard library only.
"""

import os

REVIEW = (
    "The tap water tasted of chlorine and good intentions, and the "
    "complimentary rain arrived unannounced in the middle of the night "
    "and soaked my only luggage. "
    "I would not recommend this planet to anyone who owns a suitcase."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
