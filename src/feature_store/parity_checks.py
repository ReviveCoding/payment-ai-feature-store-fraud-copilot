from __future__ import annotations

import sqlite3

import numpy as np
import pandas as pd

from src.feature_store.online_lookup import KEYS, latest_accounts
from src.feature_store.point_in_time_join import MODEL_FEATURES


def offline_online_parity(features: pd.DataFrame, sqlite_path: str) -> dict:
    latest_offline = latest_accounts(features)
    conn = sqlite3.connect(sqlite_path)
    try:
        latest_online = pd.read_sql_query("select * from latest_account_features", conn)
    finally:
        conn.close()
    merged = latest_offline.merge(latest_online, on=KEYS, how="outer", suffixes=("_offline", "_online"), indicator=True)
    matched = int((merged["_merge"] == "both").sum())
    event_match = float((merged["event_id_offline"] == merged["event_id_online"]).mean()) if len(merged) else 0
    errors = {
        name: (merged[f"{name}_offline"] - merged[f"{name}_online"]).abs() for name in MODEL_FEATURES
    }
    return {
        "matched_accounts": matched,
        "event_match_rate": event_match,
        "max_rule_prior_diff": float(errors["rule_risk_prior"].max()) if matched else None,
        "parity_pass": bool(
            matched == len(merged) == len(latest_online) == len(latest_offline)
            and event_match == 1.0
            and all(np.all(error.to_numpy() < 1e-9) for error in errors.values())
        ),
    }
