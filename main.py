"""Write one short DIY perfume recipe to /output/entry.txt.

Deterministic: the same recipe text is written on every run.
"""

import os

RECIPE = """Libre-Inspired Kitchen Perfume - one 10 ml bottle (10.00 g total).

Top: lavender 0.20 g, mandarin 0.15 g, blackcurrant 0.12 g, petitgrain 0.13 g.
Heart: lavender 0.15 g, orange blossom 0.20 g, jasmine 0.15 g.
Base: musk 0.15 g, vanilla 0.20 g, cedar 0.15 g, ambergris 0.10 g.
Carrier: perfumer's alcohol 8.30 g.

1. Weigh the base oils into a clean 10 ml glass bottle, then the heart, then the top.
2. Pour in the alcohol, cap tightly, and shake gently for 30 seconds.
3. Macerate in a cool, dark cupboard for 2 weeks, shaking every few days.
4. Strain if cloudy, then label with the date.

Patch test: dab one drop on your inner wrist and wait 24 hours; stop using it if redness or itching appears.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
