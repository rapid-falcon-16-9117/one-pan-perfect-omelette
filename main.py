#!/usr/bin/env python3
"""Write the omelette recipe entry to entry.txt."""
import os

ENTRY = """THE BROWN-BUTTER MUSHROOM OMELETTE
Ingredients: 3 large eggs, 1 tbsp butter, 1 tbsp cream, 1/4 tsp salt, pinch pepper, 60g sliced mushrooms, 1 garlic clove, 30g feta, 15g spinach, 1/2 tsp thyme.
1. Whisk eggs, cream, salt and pepper 20 seconds.
2. Melt butter in a 20cm pan over medium heat, 90 seconds, until nutty and golden.
3. Add mushrooms and garlic; cook 3 minutes on medium-high, then spinach 20 seconds until wilted.
4. Pour in eggs; stir gently 20 seconds, then leave 40 seconds to set.
5. Scatter feta and thyme on one half; fold, slide onto a warm plate, rest 30 seconds.
Variations: Spanish — swap mushrooms for 40g diced chorizo + a pinch of smoked paprika. Green goddess — swap feta for 30g goat cheese + 1 tsp pesto.
Tips: (1) Pull the pan off the heat while the centre still looks wet — it sets as it rests. (2) Brown butter gives a nutty depth plain butter cannot. (3) Never use high heat on eggs; gentle heat keeps them soft, never rubbery."""

def main():
    # Gate self-check: entry must be 1-1000 chars of non-whitespace text.
    n = len(ENTRY)
    assert 1 <= n <= 1000 and ENTRY.strip(), f"entry length {n} out of gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
