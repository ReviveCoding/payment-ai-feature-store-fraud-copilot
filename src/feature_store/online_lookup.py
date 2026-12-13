from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd

from src.feature_store.point_in_time_join import MODEL_FEATURES

KEYS = ["dataset_source", "account_id_hash"]
ONLINE_COLUMNS = KEYS + ["event_id", "event_time"] + MODEL_FEATURES


def latest_accounts(features: pd.DataFrame) -> pd.DataFrame:
    return features.sort_values(["event_time", "event_id"]).drop_duplicates(KEYS, keep="last")


def build_online_store(features: pd.DataFrame, sqlite_path: str | Path) -> dict:
    sqlite_path = Path(sqlite_path)
    sqlite_path.parent.mkdir(parents=True, exist_ok=True)
    latest = latest_accounts(features)
    conn = sqlite3.connect(sqlite_path)
    try:
        latest[ONLINE_COLUMNS].to_sql("latest_account_features", conn, if_exists="replace", index=False)
    finally:
        conn.close()
    return {"sqlite_path": str(sqlite_path), "rows": int(len(latest)), "table": "latest_account_features"}


def lookup_account(sqlite_path: str | Path, account_id_hash: str, dataset_source: str | None = None) -> dict | None:
    conn = sqlite3.connect(sqlite_path)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(
            "select * from latest_account_features where account_id_hash = ? and (? is null or dataset_source = ?)",
            (account_id_hash, dataset_source, dataset_source),
        ).fetchmany(2)
        if len(rows) > 1:
            raise ValueError("Provide dataset_source for an account present in multiple sources.")
        return dict(rows[0]) if rows else None
    finally:
        conn.close()
