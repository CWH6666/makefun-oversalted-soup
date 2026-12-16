"""Save the Oversalted Soup — entry generator.

Three approaches drafted internally:
A. Split-and-dilute: remove half the soup (freeze as salty stock), top the
   rest back up with hot water, add unsalted bulk, finish with fat and acid.
   Halving the salt, then restoring volume, roughly halves concentration.
B. Cook-it-in: simmer lots of unsalted rice/pasta and vegetables directly
   in the full pot to soak up salty liquid. Risks a gummy, still-salty pot
   and needs more time than 20 minutes for rice.
C. Mask-and-serve: keep the pot as-is, balance with acid/fat/sugar and ladle
   small portions over unsalted mash or toast. Fast, but the soup itself
   stays far too salty; guests still taste it.

Choice: A, with a little of C at serving. It is the only option that truly
lowers salt concentration, wastes nothing (the removed half becomes stock),
and fits in 15 minutes with ordinary staples. No potato-absorbs-salt myth:
the potato here is unsalted bulk, not a salt sponge.

Revision: first draft added a fixed 750 ml water and rinsed rice; changed to
topping back up to the original level (which guarantees the halving maths
whatever the pot size) and small pasta, which reliably cooks in 10 minutes
where rice might not. Also added a taste-and-adjust cap on the acid so a
stressed cook cannot overshoot into sour.
"""

import os
from pathlib import Path

ENTRY = """Split the Pot: Serve Half in 15 Minutes, Freeze Half
1. Ladle half the soup into a container; freeze later as salty stock. Keep half in pot.
2. Add hot water back to original level (about 1.5 litres in a 3-litre pot), 1 small diced potato or carrot, and 100 g small pasta. Simmer 10 minutes.
3. Stir in 1 tablespoon oil or butter and 2 teaspoons lemon juice or vinegar. Taste; add 1 teaspoon acid only if still harsh.
4. Serve over unsalted toast or mashed potato, with plain yogurt if available.
Why it works: halving soup, then restoring volume, roughly halves salt concentration; unsalted bulk, fat, and acid soften rest without waste."""


def main() -> None:
    assert len(ENTRY) <= 780, f"entry too long: {len(ENTRY)} chars"
    assert len(ENTRY.split()) <= 120, f"entry too long: {len(ENTRY.split())} words"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"\n[{len(ENTRY)} chars, {len(ENTRY.split())} words]")


if __name__ == "__main__":
    main()
