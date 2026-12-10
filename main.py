"""Emit the donut entry.

Design: weights first, visible proof cues, one frying window, and a
glaze mixed while the crumb is still warm enough to set it glossy.
"""
import os
from pathlib import Path

RECIPE = """Brown-Butter Vanilla Donuts with Nutmeg Sugar (12)
You need: 480g strong flour, 55g caster sugar, 7g instant yeast, 8g salt, 230ml milk at 38C, 2 eggs, 2 tsp vanilla, 75g brown butter, cooled.
Method:
1. Stir flour, sugar, yeast and salt. Pour in milk, eggs and vanilla; knead 5 minutes. Work in the brown butter a spoonful at a time; knead 5 more minutes to a smooth, elastic dough.
2. Rise, covered, 60-75 minutes until doubled. Roll to 1.5cm, cut twelve 8cm rings, proof 30-40 minutes until a fingertip dent springs back halfway.
3. Fry in 175C oil, 3 at a time, 50 seconds a side, to deep gold. Drain on a rack 2 minutes.
Finish: toss warm rings in 100g sugar mixed with 1 tsp nutmeg, or dip in 200g icing sugar loosened with 45ml warm milk and 1 tsp vanilla. Rest 10 minutes. Best within 4 hours."""
assert len(RECIPE) <= 1000

target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
target.mkdir(parents=True, exist_ok=True)
(target / "entry.txt").write_text(RECIPE, encoding="utf-8")
