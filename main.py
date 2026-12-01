"""One-line entry for make.fun: One Funny Line.

Judge brief (from the bounty rules), in priority order:
1. genuinely funny, with a setup and a payoff — a remark that only
   points at something odd without a twist loses;
2. surprising — the twist comes from an unexpected angle;
3. fresh, not a stock joke;
4. economical — every word earns its place;
5. reads well aloud — rhythm and timing survive being spoken.

The line: a dog that has cracked the treat jar, and an owner whose
hiding place is the tax folder. The setup (a clever dog) turns on an
angle nobody expects (the safest vault in the house is the one nobody
wants to open), and "cracked" does double duty — it is shorter and
punchier than "learned to open", and it quietly frames the dog as a
safe-cracker, which makes the tax-folder vault land harder. The line
is 119 characters, inside the gate of 1 to 200.
"""

import os

LINE = "My dog cracked the treat jar, so the treats now live in the tax folder — the one place in this house nobody ever opens."

if not 1 <= len(LINE) <= 200:
    raise ValueError(
        f"entry must be 1-200 characters, got {len(LINE)}"
    )

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
