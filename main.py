import os

ENTRY = (
    "Mix 1c flour to ¾c buttermilk (4:3), 1t baking powder, ¼t soda, "
    "1T sugar, ¼t salt, 1 yolk, 2T brown butter lumpily; rest 10min, "
    "fold stiff-whipped white, fry ¼c cakes med-low, flip as bubbles pop."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
