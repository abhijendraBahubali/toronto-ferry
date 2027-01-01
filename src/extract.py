import io
import json
from pathlib import Path

import pandas as pd
import requests

import src.config as cfg

# Toronto Open Data is stored in a CKAN instance. Its APIs are documented here:
# https://docs.ckan.org/en/latest/api/

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# Seconds to wait for the server to connect or send data before giving up.
REQUEST_TIMEOUT = 60


def _get(path: str, params: dict | None = None) -> requests.Response:
    """GET a path on the CKAN server, raising an error on a bad response."""
    response = requests.get(cfg.BASE_URL + path, params=params, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response


def get_resource_id() -> str:
    """Return the id of the resource that can be queried through the datastore.

    Datasets are called "packages", and each package can contain many
    "resources". The ferry package has one datastore resource; the others are
    CSV, XML and JSON file copies of the same data.
    """
    package = _get("/api/3/action/package_show", params={"id": cfg.PACKAGE_ID}).json()
    for resource in package["result"]["resources"]:
        if resource["datastore_active"]:
            return resource["id"]
    raise RuntimeError(f"No active datastore resource found for {cfg.PACKAGE_ID}")


def _save_files(raw_csv: bytes, df: pd.DataFrame, records: list[dict]) -> None:
    """Save the raw download, plus Parquet and JSON copies, under data/."""
    raw_dir = DATA_DIR / "raw"
    transformed_dir = DATA_DIR / "transformed"
    raw_dir.mkdir(parents=True, exist_ok=True)
    transformed_dir.mkdir(parents=True, exist_ok=True)

    (raw_dir / "ferry.csv").write_bytes(raw_csv)
    df.to_parquet(transformed_dir / "data_parquet.parquet", index=False)
    with open(transformed_dir / "ferry.json", "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)


def fetch_all_records() -> list[dict]:
    """Download the full dataset, save copies under data/, and return the records."""
    raw_csv = _get("/datastore/dump/" + get_resource_id()).content
    df = pd.read_csv(io.BytesIO(raw_csv))
    records = df.to_dict(orient="records")
    _save_files(raw_csv, df, records)
    return records


