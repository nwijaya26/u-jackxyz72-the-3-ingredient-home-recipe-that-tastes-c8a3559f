import os

LINE = (
    "Spaghetti, canned tomatoes, anchovies: melt 6 anchovies till they vanish, "
    "simmer tomatoes 12 min, finish pasta in sauce with its water\u2014glossy, briny, deep."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
