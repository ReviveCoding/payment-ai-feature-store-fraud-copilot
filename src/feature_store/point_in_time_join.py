from __future__ import annotations

import pandas as pd

MODEL_FEATURES = [
    "amount",
    "amount_log",
    "cross_border_flag",
    "rule_risk_prior",
    "txn_count_prior",
    "amount_sum_prior",
    "failed_txn_rate_prior",
    "amount_zscore_account",
    "new_device_flag",
    "new_beneficiary_flag",
    "high_risk_corridor_flag",
]


def build_training_set(features: pd.DataFrame) -> pd.DataFrame:
    # ISO status proxies are useful for workflow diagnostics but are not fraud labels.
    features = features.loc[features["dataset_source"] != "synthetic_iso20022_local"]
    keep = ["event_id", "event_time", "dataset_source", "risk_label"] + MODEL_FEATURES
    df = features[keep].copy().sort_values(["event_time", "event_id"]).reset_index(drop=True)
    for col in MODEL_FEATURES:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
    return df


def validate_point_in_time(features: pd.DataFrame) -> dict:
    temp = features.sort_values(["event_time", "event_id"])
    checks = {}
    for entity, column in [
        ("account_id_hash", "txn_count_prior"),
        ("device_id_hash", "device_seen_count_prior"),
        ("counterparty_id_hash", "counterparty_seen_count_prior"),
    ]:
        expected = temp.groupby(["dataset_source", entity], dropna=False)["event_time"].rank(method="min") - 1
        checks[column] = bool(temp[column].eq(expected).all())
    return {
        "point_in_time_valid": bool(len(temp) and all(checks.values())),
        "checked_rows": int(len(temp)),
        "checks": checks,
        "rule": "Entity counts include strictly earlier events from the same source.",
    }
