"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes exactly one text to entry.txt under the output directory
(MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
import sys
from pathlib import Path

ENTRY = "Upgraded Instant Noodles (1 pack): Broth — 500ml water, the noodle seasoning, 1 tsp soy sauce, 1 tsp sesame oil, 1/2 tsp chilli crisp, 1 sliced spring onion. Protein — 1 soft-boiled egg (6.5 min), 60g sliced ham or 80g tofu. Veg — 40g mushrooms, 30g spinach. Toppings — sesame seeds, chilli oil. Method: boil 500ml water; cook noodles 3 min on medium-high, add mushrooms at 2 min; stir in seasoning, soy, sesame oil and chilli crisp; wilt spinach 30 sec; top with egg, ham, spring onion and sesame. Variations: (1) Spicy miso — swap soy for 1 tbsp miso and add extra chilli crisp. (2) Creamy — stir in 2 tbsp peanut butter and a squeeze of lime. Tips: (1) Don't overcook the noodles — 3 min keeps them springy. (2) Add the egg last so the yolk stays runny. (3) Taste the broth before adding salt — the packet is already salty."
MAX_CHARS = 1000


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} limit", file=sys.stderr)
        return 1
    path = output_path()
    path.write_text(text, encoding="utf-8")
    path.chmod(0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
