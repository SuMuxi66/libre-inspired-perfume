import os

ENTRY = """Lavender, Unbuttoned - an original inspired-by blend, one 30 g bottle
Perfumer's alcohol 24.0 g
Top: mandarin oil 0.9 g, petitgrain 0.5 g, blackcurrant bud absolute 0.1 g, lavender oil 0.8 g
Heart: lavender absolute 0.6 g, orange blossom absolute 0.5 g, jasmine absolute 0.3 g
Base: cedarwood 0.7 g, vanilla absolute 0.6 g, white musk accord 0.8 g, ambroxan (ambergris-style) 0.2 g
1. Weigh base first into dark glass, then heart, then top; swirl gently.
2. Add alcohol, cap, shake 20 seconds.
3. Macerate cool and dark 3 weeks, shaking every few days; chill 24 h, filter through coffee paper, rest 48 h more.
Character: mandarin over tailored lavender, white flowers, warm cedar-vanilla musk.
Safety: patch-test on the inner elbow and wait 24 h before wearing; stop if it itches."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
