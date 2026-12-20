#!/usr/bin/env python3
"""Write a kitchen-perfumery recipe inspired by Black Opium.

Revision: strengthened the coffee/vanilla signature so the fragrance
materials total exactly 5.7 g (19.0% of the 30.0 g batch), named the
top/heart/base accord, and ordered the method so the crystalline
materials dissolve in the alcohol before the absolutes are added.
"""

import os
from pathlib import Path

ENTRY = """Midnight Espresso Flower: 30.0 g extrait, 19.0% fragrance (5.7/30.0 g)
Top pink pepper/black tea; heart coffee/jasmine/orange blossom; base
vanilla/cacao/benzoin/patchouli/cedar. Tea dries the sweetness; cacao
bridges coffee to vanilla.
Weigh (g, 0.1 g scale, tared amber bottle, fresh pipette each): Iso E
Super 0.7; vanilla abs. 0.9; coffee CO2 0.7; Atlas cedar 0.5; patchouli
0.4; benzoin 0.4; jasmine sambac abs. 0.4; orange blossom abs. 0.3;
cacao abs. 0.3; ambroxan 0.3; pink pepper 0.2; ethyl maltol 0.2;
coumarin 0.2; black tea abs. 0.2; perfumer's alcohol 24.3. Total 30.0 g.
Method: alcohol first; dissolve ethyl maltol/coumarin, then add base,
heart, pink pepper last. Macerate capped 14 days, dark, 18-22C, shaking
10s daily. Chill 24h, coffee-filter into an amber spray bottle, rest 7
days; label with date and ingredients.
Safety: flammable - no flames/heat; ventilate, patch-test first, avoid
eyes, children and broken skin; stop if irritated. Personal use only.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
