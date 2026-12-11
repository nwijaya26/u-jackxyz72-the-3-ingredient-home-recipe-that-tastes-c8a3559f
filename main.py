import os

# Trick: lift each mussel as it pops (never overcooked), reduce the briny
# liquor, then mount the remaining butter into it for a glossy broth.
LINE = (
    "1kg mussels, 60g salted butter, 4 garlic cloves: sizzle garlic in half "
    "the butter, steam 3 min, lift as they pop; reduce liquor, mount "
    "rest\u2014glossy bistro broth."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
