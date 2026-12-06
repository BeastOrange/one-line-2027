import os

PREDICTION = (
    "In 2027, Bitcoin hits $1,000,000, gold hits $5,000, "
    "and your bank still charges you $35 to wire your own money."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(PREDICTION + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(PREDICTION + "\n")

    print(PREDICTION)
    print(f"Length: {len(PREDICTION)} characters")


if __name__ == "__main__":
    main()
