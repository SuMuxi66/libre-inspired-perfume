"""Emit an original Libre-inspired perfume recipe."""

from pathlib import Path

TEXT = """Lavender Hour — original Libre-inspired bottle, 30g
Top: lavender oil 0.60g, mandarin 0.35g, blackcurrant accord 0.15g, petitgrain 0.20g.
Heart: lavender absolute 0.30g, orange blossom 0.45g, jasmine 0.25g.
Base: white musk 0.50g, vanilla 0.30g, cedarwood 0.25g, ambergris accord 0.15g.
Carrier: perfumer's alcohol 26.50g.
1. Weigh base, then heart, then top into a glass bottle on a 0.01g scale; swirl, add alcohol.
2. Seal, shake daily, macerate 3 weeks in the dark; chill 24h and coffee-filter if cloudy.
3. Rest 3 more days before wearing. Cool lavender first, white flowers, then warm musk.
Safety: patch-test one spray inside the elbow and wait 24h; skip if it stings."""


def main() -> None:
    assert 1 <= len(TEXT) <= 800
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TEXT + "\n", encoding="utf-8")
    destination.chmod(0o644)


if __name__ == "__main__":
    main()
