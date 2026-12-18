import os
from pathlib import Path

CARD = """MIDNIGHT CHILLI-GARLIC SPAGHETTI — 1 person, 12 min
Silky fiery strands, crisp crumbs, staples only.

INGREDIENTS
120g spaghetti · 3 tbsp olive oil, divided · 1 tbsp salt
3 garlic cloves, sliced 1mm · 1/2 tsp chilli flakes
30g breadcrumbs · 1 tsp lemon juice or vinegar · black pepper

METHOD
1. Boil 1.5L water + salt; cook pasta 1 min under packet time.
2. Meanwhile, toast crumbs in 1 tbsp oil over medium heat, 2 min, to gold; plate them.
3. Same pan on low: 2 tbsp oil + garlic, 2-3 min to pale gold, never brown. Chilli in, 20 sec.
4. Reserve 120ml pasta water; drain. Add pasta + 80ml water to the pan.
5. Toss over medium heat 60-90 sec until glossy and just tender; loosen with 15ml splashes if dry.
6. Off heat: lemon, 10 grinds pepper, half the crumbs. Toss, plate, crown with the rest. Eat at once.

PRO TIP
Sauce split and oily? Off the heat, add 1 tsp cold water and toss hard 15 sec — pasta starch re-emulsifies it into a gloss.
"""

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CARD, encoding="utf-8")

if __name__ == "__main__":
    main()
