"""Donut Duel: The 1 kg High-Protein Recipe — one complete donut recipe.

Writes exactly one recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output).
The gate allows 1-1000 UTF-8 characters, so the recipe is asserted in range
before anything is written: a recipe that ever drifts over the cap fails
loudly here instead of silently failing the gate. Strong flour gets an
autolyse (flour + milk rest 20 min) plus a full knead to windowpane.
"""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS — 30 pillowy rings, soft inside, crisp outside.

DOUGH: 1 kg high-protein flour, 10 g instant yeast, 100 g sugar, 18 g salt, 4 eggs (200 g), 450 ml milk, 35 C, 100 g soft butter.
1. Mix flour and milk; rest 20 min so the strong flour hydrates. Add yeast, sugar, salt, eggs; knead 10 min at 26 C until smooth.
2. Work in butter bit by bit; knead 10 min more until the dough passes the windowpane test.
3. Cover; rise 1-1.5 h at 26-28 C until doubled.
4. Roll 1.5 cm thick; cut 8 cm rings. Rest 30-45 min at 26-28 C until puffy.
5. Fry at 170-175 C, 60-90 s a side, until deep gold. Drain on a rack.

GLAZES: (a) Vanilla: 150 g icing sugar + 3 tbsp milk + 1 tsp vanilla. (b) Cinnamon sugar: 100 g sugar + 2 tsp cinnamon; toss while warm.

TIPS: 1. Keep oil 170-175 C; a cool fryer soaks up oil, so fry 3-4 at a time. 2. Proof fully: a gentle poke should spring back slowly, or the rings stay flat. 3. Cool on a rack, not paper, and glaze within 10 min to keep it soft."""

assert 1 <= len(RECIPE.encode("utf-8")) <= 1000, f"recipe is {len(RECIPE.encode('utf-8'))} bytes, gate allows 1-1000"
assert RECIPE.strip() != "", "recipe must not be only whitespace"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(RECIPE)
