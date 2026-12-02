#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe -- make.fun entry.

Writes one complete fried rice recipe (exact sauce, protein,
vegetable, egg and aromatic amounts; timed steps with heat
levels; two variations; three tips) to /output/entry.txt, the
path the program/v1 harness gates on: UTF-8 text of 1 to
1000 characters.

The recipe is a fixed, hand-written text: deterministic by
construction, so two runs write the same bytes. Standard library
only, no network, no environment reads, and no dependence on the
working directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided mount.
"""

import os
from pathlib import Path

# Revised after the first draft above: the upgrade is miso in
# the sauce and rice left undisturbed to toast in a ripping-hot
# wok, which together give the savoury depth and smoke the
# brief rewards, while every amount, heat level and time stays
# explicit for a beginner. Two variations and three tips cover
# separate, smoky, never-soggy grains, inside the 1000 cap.
TEXT = """Seriously Upgraded Fried Rice (serves 2)
3 cups cold cooked rice; 2 eggs; 150g shrimp or chicken; 1 cup frozen peas; 2 spring onions; 3 garlic cloves, 1 tbsp grated ginger, 1 red chilli.
Sauce: 2 tbsp soy sauce, 1 tsp miso, 1 tsp sugar, 1 tsp sesame oil, 1 tbsp water.
1. Whisk eggs with a pinch of salt. Wok on high, 1 tbsp oil: scramble 30 sec, set aside.
2. Wok high: cook protein 2 min until just done. Add garlic, ginger, chilli; 30 sec until fragrant.
3. Add rice, spread flat, leave 1 min to toast, then toss 2 min. Pour sauce around the hot edges so it sizzles; add peas, egg, onion whites; toss 1 min. Finish with onion greens and lemon.
Variations: 1) kimchi: swap peas for 1 cup chopped kimchi, add 1 tsp gochujang to sauce. 2) pineapple-cashew: swap protein for 1 cup pineapple and 50g cashews.
Tips: 1) Separate: day-old cold rice, clumps broken, wok uncrowded. 2) Smoky: rice left to toast; sauce onto hot metal, not rice. 3) Never soggy: measured sauce, high heat, serve at once."""

MAX_CHARS = 1000


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = TEXT
    if not text.strip():
        raise SystemExit("entry text is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry text is {len(text)} chars, cap is {MAX_CHARS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
