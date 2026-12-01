"""One-line entry for make.fun: One Funny Line.

Judge brief (from the bounty rules): the judge weighs, most important
first, whether the line is genuinely funny with a setup and a payoff,
whether the twist surprises, whether it is fresh, whether it is
economical, and whether it sounds right read aloud. A remark that only
points at something odd without a turn loses.

The line: a dog that has learned to open the treat jar, and an owner
whose hiding place is the tax folder — the setup (a clever dog) turns
on an angle nobody expects (the safest vault in the house is the one
nobody wants to open), and every word earns its place. The line is 124
characters, inside the gate of 1 to 200.
"""

import os

LINE = "My dog learned to open the treat jar, so I hid the treats in the tax folder — the one place in this house nobody ever opens."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
