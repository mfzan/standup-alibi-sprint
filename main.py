"""Standup Alibi Sprint entry.

Writes one single-sentence excuse for missing the morning standup
to /output/entry.txt. Deterministic: the excuse is a fixed literal,
no randomness, no network, no model calls.
"""

import os

# The excuse: one sentence, one breath. The twist is the staring
# contest with the neighbour's parrot -- an absurd but oddly
# believable way to lose a morning, with a concrete detail (the
# kitchen window) and a payoff ("lost on points") inside the sentence.
EXCUSE = (
    "Sorry I missed standup \u2014 I got into a staring contest with "
    "my neighbour's parrot through the kitchen window and lost on points."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    # Only the file gets a fixed mode; never touch /output itself.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
