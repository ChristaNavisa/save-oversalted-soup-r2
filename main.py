import os

PLAN = """1. Ladle 6 cups soup into a container; freeze it later as seasoning stock.
2. Add 5 cups hot water, 1 cup small pasta, and 2 grated carrots; simmer 8 minutes.
3. Stir in 1 cup frozen peas; simmer 2 minutes and taste. Still harsh? Swap 2 cups soup for 2 cups hot water.
4. Off heat, add 1 tablespoon lemon juice, 1 tablespoon olive oil, and 1/2 teaspoon black pepper.
Why: half the salty broth leaves the pot, while unsalted pasta and vegetables restore body.
"""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(PLAN)


if __name__ == "__main__":
    main()
