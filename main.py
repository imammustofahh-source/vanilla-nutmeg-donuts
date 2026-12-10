"""Write the donut recipe to entry.txt.

Craft note: exact weights, two proof cues a beginner can see, a frying
temperature with a time window, and a warm-dip glaze that sets glossy.
"""
import os
from pathlib import Path

ENTRY = """Vanilla-Nutmeg Brioche Donuts (12)
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 8g fine salt, 1 tsp nutmeg, 240ml warm milk (38C), 2 eggs, 1 tsp vanilla, 70g soft butter.
1. Whisk dry ingredients; add milk, eggs and vanilla; knead 6 minutes. Add butter in 3 additions; knead 6 more minutes until smooth and stretchy.
2. Cover; rise 60-75 minutes, until doubled. Roll on floured paper to 1.5cm thick; cut twelve 8cm rounds and 3cm holes. Cover; proof 30-40 minutes, until puffy and a fingertip dent springs back slowly.
3. Heat 1 litre neutral oil to 175C. Fry 3 at a time, 45-60 seconds per side, until deep golden. Drain 2 minutes on a rack.
Glaze: whisk 250g icing sugar, 60ml warm milk, 1 tsp vanilla and a pinch of salt until pourable. Dip warm donuts once, let excess drip 10 seconds, rest 15 minutes until set. Eat within 4 hours."""
assert len(ENTRY) <= 1000

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
# Revision: fingertip proof cue kept for bakers without a thermometer.
