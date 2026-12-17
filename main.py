#!/usr/bin/env python3
"""Write one midnight pantry rescue recipe card to /output/entry.txt."""

import os
import sys

CARD = """8-Minute Crispy Rice, Egg & Pea Skillet, Chilli-Crisp Crunch - serves 1
Ingredients: 250g cold cooked rice (or microwave pouch), 80g frozen peas, 2 eggs (100g), 15ml oil, 15g chilli crisp, 15ml soy sauce, 5ml rice vinegar, 2g sugar, 3ml sesame oil, 15g spring onion, sliced.
1. 0:00 Heat 28cm nonstick pan, medium-high, 60 sec; oil in, swirl.
2. 1:00 Rice in; spread 1cm thick, press flat, leave untouched 3 min. Stillness = crust.
3. 4:00 Peas over the rice, lid on 60 sec to steam-thaw.
4. 5:00 Rice pushed aside; eggs in, scramble 60 sec to soft curds, fold through in shards.
5. 6:30 Chilli crisp, soy, sugar, sesame oil; toss 30 sec on high heat.
6. 7:00 Checkpoint - taste a shard. Flat: add vinegar. Salty: add 2g sugar + 15ml water, toss 20 sec.
7. 7:30 Off heat, spring onion on top. Eat from the pan.
Pro tip: Cold rice crisps, warm rice steams - fresh rice on a plate 5 min first; dry surfaces fry, wet grains clump.
"""


def main() -> None:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
