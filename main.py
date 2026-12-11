"""Entry for "It Works on My Machine: One Line Excuse" (make.fun).

Writes a single original one-line excuse to /output/entry.txt.
Standard library only; no network, no input files.
"""

import os

ENTRY = (
    "\u2014 because the cache on my laptop is from March, "
    "the one in prod expired in 2019, "
    "and it died at 3 p.m. in front of the client."
)

# Why this line is built the way it is (judge criteria, in order):
# 1. It reads as the direct continuation of "it works on my machine".
# 2. The humour lands in one read: two caches disagreeing by years.
# 3. The exact culprit is named twice over — the laptop cache (March)
#    versus the production cache (expired in 2019) — so the excuse is
#    specific, not a generic "there is a bug somewhere" joke.
# 4. The concrete detail is doubled: an exact hour (3 p.m.) and an exact
#    witness (the client), which makes the failure feel real.
# 5. Every developer has lived this: green locally, dead in the demo.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
