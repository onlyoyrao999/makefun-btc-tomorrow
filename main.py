import os

LINE = (
    "BTC closes Sunday, Dec 13 at $94,250, squeezed through $92,800 "
    "when CME futures reopen at 18:00 ET and weekend shorts cover "
    "into the UTC close."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
