#!/usr/bin/env python3
"""Donut Duel entry: writes one complete 1 kg high-protein donut recipe
to /output/entry.txt (program/v1 harness)."""
import os

RECIPE = """1 kg High-Protein Donuts
Mix: 1 kg high-protein flour, 11 g instant yeast, 120 g sugar, 18 g salt, 4 eggs, 480 ml warm milk (40C), 100 g soft butter.
1. Stir flour, yeast, sugar; add eggs whisked into warm milk. Knead 10 min, work in butter, knead 8 min more until smooth and stretchy (windowpane).
2. Rest 15 min so strong gluten relaxes, then proof 60-90 min at 27C until doubled.
3. Roll 1.5 cm thick, cut rings, proof 30-40 min until puffy; a poked dent should spring back slowly.
4. Fry 170-175C, 60-90 seconds a side, until deep golden. Drain on a rack so the base stays crisp.
Toppings: (a) Vanilla glaze: 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm. (b) Cinnamon sugar: 100 g sugar, 2 tsp cinnamon; toss warm donuts.
Tips: keep oil 170-175C: cooler oil soaks in, donuts turn greasy; fry 3-4 at a time. Never over-proof: dough that collapses when poked fries flat. Rest before shaping: strong flour needs the pause, or gluten fights back and the crumb turns tough."""

def main():
    # Gate self-check: entry must be 1-1000 UTF-8 chars, not only whitespace.
    assert 1 <= len(RECIPE) <= 1000 and RECIPE.strip(), "recipe fails gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
