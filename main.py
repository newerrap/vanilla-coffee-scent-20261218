import os
from pathlib import Path

RECIPE = """Luxury Vanilla-Coffee Room Scent (stovetop simmer)

In a small saucepan, combine 500 ml water, 1 1/2 tbsp coarsely ground medium-roast coffee, 1/2 vanilla bean pod (split, seeds scraped), 1 cinnamon stick, 3 whole cloves, 2 thin pith-free orange-peel strips, and 1 tbsp brown sugar.

Bring to 90°C over medium heat (small bubbles at the edges, no rolling boil), then reduce to low. Simmer uncovered 25 minutes; stir in 2 tsp unsweetened cocoa powder and a pinch of salt during the last 5 minutes to round the coffee's bitterness. Never let it boil dry; keep the pot attended.

Scent: warm vanilla and roasted coffee in balance, lifted by orange and baking spice. Lasts 3-4 hours at low heat. Refresh with 150 ml hot water every hour; replace ingredients after 2 days. For room scent only."""

assert 1 <= len(RECIPE) <= 800, f"Recipe length {len(RECIPE)} out of range"


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
