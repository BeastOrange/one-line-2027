import os

MAX_CHARS = 200

PREDICTION = (
    "In 2027, Bitcoin hits $1,000,000, gold hits $5,000, "
    "and your bank still charges you $35 to wire your own money."
)


def validate_prediction(prediction: str) -> None:
    """Validate that the prediction is non-blank and within MAX_CHARS."""
    if not prediction or not prediction.strip():
        raise ValueError("Prediction must not be empty or whitespace-only.")
    if len(prediction) > MAX_CHARS:
        raise ValueError(
            f"Prediction exceeds {MAX_CHARS} characters (got {len(prediction)})."
        )


def _write_entry(directory: str, prediction: str) -> str:
    os.makedirs(directory, exist_ok=True)
    out_path = os.path.join(directory, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(prediction + "\n")
    return out_path


def main() -> None:
    validate_prediction(PREDICTION)

    try:
        _write_entry("/output", PREDICTION)
    except OSError:
        _write_entry("output", PREDICTION)

    print(PREDICTION)
    print(f"Length: {len(PREDICTION)} characters")


if __name__ == "__main__":
    main()
