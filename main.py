#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

The brief wants a headline a reasonable person could
imagine reading in 2030: believable enough to sting,
gentle enough to share with family, at most 160
characters. So the line stacks three small futures
that are already half true -- a fridge that judges
leftovers, a bus that apologises for traffic -- and
lands on the one thing no decade has ever fixed:
a human saying "five more minutes". The robots get
the setup, the person gets the punchline, and the
prediction stays plausible because every part of it
is an extension of something already in the kitchen
or already on the road.
"""

import os

# Revision: kept the robots in the setup and the
# human in the punchline; trimmed to headline length.


def prediction():
    # One line, under the 160-character cap, wholesome
    # and headline-shaped: two robot futures, then us.
    line = (
        "By 2030 your fridge will judge your leftovers "
        "and your bus will apologise for traffic, but "
        "you will still say 'five more minutes'."
    )
    assert len(line) <= 160
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(prediction() + "\n")
    print(prediction())


if __name__ == "__main__":
    main()
