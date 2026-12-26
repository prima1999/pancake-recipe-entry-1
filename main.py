import os

LINES = [
    "Whisk 1 cup flour, 2 tsp baking powder,",
    "½ tsp salt; fold in ¾ cup buttermilk, 1 egg,",
    "2 tbsp melted butter till lumpy, rest 10 min, fry medium-low till bubbles pop, flip once; trick: soda water last.",
]


def main():
    text = " ".join(LINES)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
