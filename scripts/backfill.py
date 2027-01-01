"""Load the full ferry history into Postgres: python -m scripts.backfill"""
from src.extract import fetch_all_records
from src.load import TABLE_NAME, load_records


def main() -> None:
    records = fetch_all_records()
    print(f"Downloaded {len(records)} records.")
    written = load_records(records)
    print(f"Loaded {written} rows into {TABLE_NAME}.")


if __name__ == "__main__":
    main()
