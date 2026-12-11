"""It Works on My Machine: One Line Excuse — entry program.

Writes one single-line excuse to /output/entry.txt. Zero dependencies.
"""

import os

# The confession: exact differed thing (the uncommitted fix), exact
# hour (1 a.m.), exact watcher (the CEO, live) — 133 characters.
EXCUSE = (
    "It works on my machine: I fixed it there at 1 a.m., admired it, "
    "and never committed — so the CEO just demoed Tuesday's version, live."
)


def main() -> None:
    # Gate guard: fail loudly rather than emit an invalid entry.
    assert 1 <= len(EXCUSE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in EXCUSE and EXCUSE.strip(), "entry must be one real line"
    assert len(EXCUSE.encode("utf-8")) <= 200, "entry must fit 200 bytes"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
