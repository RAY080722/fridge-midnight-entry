from pathlib import Path

LINE = (
    "At midnight I opened the fridge for water and somehow left with cold noodles, "
    "three pickles, and a full performance review from the leftover cake."
)


def main() -> None:
    if "\n" in LINE or not 1 <= len(LINE) <= 280:
        raise ValueError("entry must be one line of 1-280 characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
