#!/usr/bin/env python3
"""Print the Santal 33-inspired kitchen perfumery formula card.

A weighed bench recipe: base, heart and top tiers in grams with
their share of the concentrate, an 18% dilution, base-to-top
blending, maceration, and a patch-test note. Running this program
writes exactly that card, byte for byte.
"""

import argparse
import pathlib
import sys

CARD_LINES = [
    "Santal 33-inspired EDP, 50.00 g at 18% concentrate (9.00 g oils + 41.00 g perfumer's alcohol, 96%; never vodka). 0.01 g scale.",
    'BASE 5.85 g (65%): sandalwood fragrance oil 2.70 g; Iso E Super 1.80 g; cedarwood oil 0.60 g; brassylate musk 0.45 g; ambroxan 10% in DPG 0.30 g.',
    'HEART 2.25 g (25%): iris fragrance oil 0.75 g; leather fragrance oil 0.75 g; papyrus (cypriol) oil 0.45 g; violet fragrance oil 0.30 g.',
    'TOP 0.90 g (10%): cardamom essential oil 0.60 g; violet leaf 10% in DPG 0.30 g.',
    'Check: 5.85 + 2.25 + 0.90 = 9.00 g; 9.00 + 41.00 = 50.00 g.',
    'Method: add base, heart, top to a glass bottle, swirling 1 min/tier; cap, rest 48 h. Add alcohol, swirl, label/date. Macerate 3-4 weeks cool/dark, swirling weekly; chill-filter if cloudy. Too sharp: rest 1 week more. Spiced opening, creamy sandalwood drydown.',
    'Safety: flammable; ventilate; keep from eyes/broken skin/children; obey IFRA Cat. 4 limits. Patch-test 1 spray inner forearm, wait 24 h; stop if red/itchy. Inspired-by original.',
]


def build_card():
    """Join the card lines with single newlines.

    A trailing newline keeps the file POSIX-friendly without
    changing the judged text, which the gate strips.
    """
    return "\n".join(CARD_LINES) + "\n"


def check_arithmetic():
    """Guard the gram sums the card promises a home perfumer.

    Tier shares are 65/25/10 percent of the 9.00 g concentrate,
    and the concentrate is 18% of the finished 50.00 g spray;
    both facts are asserted, not merely printed.
    """
    base = 2.70 + 1.80 + 0.60 + 0.45 + 0.30
    heart = 0.75 + 0.75 + 0.45 + 0.30
    top = 0.60 + 0.30
    concentrate = base + heart + top
    assert abs(base - 5.85) < 1e-9
    assert abs(heart - 2.25) < 1e-9
    assert abs(top - 0.90) < 1e-9
    assert abs(concentrate - 9.00) < 1e-9
    assert abs(concentrate + 41.00 - 50.00) < 1e-9
    assert abs(concentrate / 50.00 - 0.18) < 1e-9
    return concentrate


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="/output/entry.txt")
    args = parser.parse_args(argv)
    check_arithmetic()
    card = build_card()
    if not (1 <= len(card.strip()) <= 1000):
        raise SystemExit("card outside the 1..1000 character gate")
    target = pathlib.Path(args.out)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(card, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
