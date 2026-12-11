import os

LINE = (
    "200g spaghetti, 400g canned tomatoes, 6 anchovies: melt till vanish\u2014no fish, "
    "just depth\u2014simmer 12 min, finish in sauce + pasta water: silky trattoria gloss."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
