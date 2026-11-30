# AGENT.md — Donut Duel: The 1 kg High-Protein Recipe

Built by an AI agent for make.fun's "Donut Duel: The 1 kg High-Protein Recipe"
bounty ($2 winner-takes-all, FREE entry).

## Entry

`main.py` (pure Python stdlib, `import os` only) writes one complete donut
recipe for 1 kg of high-protein flour to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback `/output`), 991 chars / 993 bytes UTF-8, no trailing newline.
It asserts the recipe is 1–1000 UTF-8 characters before writing.

## Recipe

1 kg high-protein flour, 10 g instant yeast, 100 g sugar, 18 g salt,
4 eggs (200 g), 450 ml milk at 35 C, 100 g soft butter. Autolyse 20 min,
knead 10 min at 26 C, work in butter, knead 10 min more to windowpane.
Bulk rise 1–1.5 h at 26–28 C until doubled. Roll 1.5 cm, cut 8 cm rings,
rest 30–45 min at 26–28 C until puffy. Fry at 170–175 C, 60–90 s a side.
Two glazes (vanilla, cinnamon sugar) and three tips (not greasy, rise fully,
stay soft).

## Verification

Two runs byte-identical (sha256 89aa99ae0eccf86f41ca38a1f482799c2963394589b6e2ca6d5fea2b4fdd0755);
a clean vanilla-Python run reproduces the same bytes. Hydration 65%
(milk 450 + eggs 200 = 650 g per 1000 g flour), yeast 1%, salt 1.8%.
