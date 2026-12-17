"""Midnight Pantry Rescue Recipe Cards (make.fun entry).

Writes one recipe card to /output/entry.txt: sardine puttanesca with
toasted crumbs, built only from pantry staples, exact ratios, timed
steps, one pro tip. 948 chars (target 600-950, cap 1000).
"""

from pathlib import Path

ENTRY = """MIDNIGHT SARDINE PUTTANESCA — serves 1, 12 min, 1 pan + pot
NEED: 90g spaghetti; 100g tin sardines in oil; 200g canned tomatoes; 2 sliced garlic cloves; 1/2 tsp chilli flakes; 8 halved olives; 1/2 tsp sugar; 1 tsp vinegar or lemon; 2 tbsp stale breadcrumbs; salt, pepper.
1. Pasta in water salted 1 tsp/litre, 1 min shy of packet. Save 120ml water; drain.
2. Medium pan: toast crumbs in 1 tsp sardine oil, 2 min, golden; plate.
3. Same pan, rest of oil: garlic + chilli 45 sec (pale gold), then tomatoes, olives, sugar. Simmer 5 min till a spoon leaves a trail.
4. Fold sardines in chunks, warm 1 min — don't mash. Add pasta + 60ml water; toss high heat 60-90 sec till glossy, splash more if tight.
5. Off heat: vinegar, lots of pepper, taste before salt (tin+olives salty). Bowl, crumbs on top.
SWAP: same weight tuna in oil, plus 1/4 tsp extra chilli.
PRO TIP: crumbs + vinegar last, off heat, keeps crunch crisp and acid bright, not cooked dull."""

assert 600 <= len(ENTRY) <= 1000, f"entry must be 600-1000 chars, got {len(ENTRY)}"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
print(f"wrote {len(ENTRY)} characters to {out}")
