from dataclasses import replace
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import pytest
import yaml

from scripts.run_operational_benchmark import add_operational_features, temporal_split
from src.batch_scoring.score_batch import build_batch_scoring_sample
from src.data_generation.generate_sample_data import generate_public_style_fraud_sample
from src.feature_store.point_in_time_join import MODEL_FEATURES, build_training_set, validate_point_in_time
from src.modeling.train_models import train_vanilla_models
from src.monitoring.release_gate import evaluate_release_gates
from src.spark_jobs.build_payment_features import build_features
from src.specialty.operating_policy import CANDIDATES, evaluate_operating_policy, fit_operating_policy

ROOT = Path(__file__).resolve().parents[1]


def test_history_uses_strictly_earlier_events_across_accounts_and_timestamp_ties():
    raw = generate_public_style_fraud_sample(n=5).assign(
        event_time=pd.to_datetime([0, 1, 1, 2, 3], unit="s"),
        dataset_source="one", account_id_hash=["z", "a", "z", "z", "z"],
        device_id_hash="device", counterparty_id_hash="recipient",
        payment_status=["RJCT", "ACSP", "ACSP", "ACSP", "ACSP"],
        processing_time_secs=[2, 0, 0, 0, 0], amount=[1, 50, 3, 4, 100000],
    )
    features = build_features(raw.sample(frac=1, random_state=0))
    assert validate_point_in_time(features)["point_in_time_valid"]
    for column in ["device_seen_count_prior", "counterparty_seen_count_prior"]:
        assert features[column].tolist() == [0, 1, 1, 3, 4]
    assert features["failed_txn_count_prior"].tolist() == [0, 0, 0, 0, 1]
    assert features["amount_zscore_account"].iloc[3] == pytest.approx(2)
    earlier = build_features(raw.iloc[:-1])
    pd.testing.assert_frame_equal(features.iloc[:-1][MODEL_FEATURES], earlier[MODEL_FEATURES])
    features.loc[0, "device_seen_count_prior"] = 1
    assert not validate_point_in_time(features)["point_in_time_valid"]


def test_microsecond_event_times_and_fractional_processing_durations():
    raw = generate_public_style_fraud_sample(n=3).assign(
        event_time=np.array([0, 1, 2], dtype="datetime64[us]"),
        dataset_source="one", account_id_hash="same",
        payment_status=["RJCT", "ACSP", "ACSP"], processing_time_secs=[0.0000015, 0.0, 0.0],
    )
    assert build_features(raw)["failed_txn_count_prior"].tolist() == [0, 0, 1]


def test_decision_inputs_exclude_outcomes_and_iso_status_labels(tmp_path):
    raw = generate_public_style_fraud_sample(n=6)
    before = build_training_set(build_features(raw))
    raw.loc[raw.index[-1], ["payment_status", "processing_time_secs", "fraud_type_proxy"]] = ["RJCT", 999, "leak"]
    after = build_training_set(build_features(raw))
    pd.testing.assert_frame_equal(before, after)
    assert not {"rejected_flag", "processing_time_secs", "fraud_type_proxy"}.intersection(after)
    raw.loc[0, "dataset_source"] = "synthetic_iso20022_local"
    assert len(build_training_set(build_features(raw))) == 5
    batch = tmp_path / "batch.csv"
    build_batch_scoring_sample(after.assign(score_final_operating_policy=0.5, fraud_type_proxy="leak"), batch)
    assert not {"risk_label", "fraud_type_proxy"}.intersection(pd.read_csv(batch).columns)
    config = yaml.safe_load((ROOT / "configs/feature_groups.yaml").read_text())
    assert config["feature_groups"]["model_inputs"]["features"] == MODEL_FEATURES


def test_external_benchmark_prefix_invariance_and_strict_time_split():
    raw = pd.DataFrame(dict(event_time=[1, 2, 2, 3, 3, 4], amount=[10, 3, 20, 55, 99, 1e6],
                            account_id="A", counterparty_id="C"))
    full = add_operational_features(raw)
    pd.testing.assert_frame_equal(full.iloc[:-1], add_operational_features(raw.iloc[:-1]))
    assert full["account_txn_count_prior"].tolist() == [0, 1, 1, 3, 3, 5]
    train, val, test = temporal_split(full)
    assert train.event_time.max() < val.event_time.min() <= val.event_time.max() < test.event_time.min()
    with pytest.raises(ValueError):
        temporal_split(full.iloc[:3])


def test_label_permutation_cannot_change_test_scores_or_policy_and_roundtrip(tmp_path):
    df = build_training_set(build_features(generate_public_style_fraud_sample(n=600)))
    first = train_vanilla_models(df, tmp_path / "original")
    test = pd.read_csv(first["test_predictions_path"], float_precision="round_trip")
    mask = df.event_id.isin(test.event_id)
    df.loc[mask, "risk_label"] = 1 - df.loc[mask, "risk_label"]
    second = train_vanilla_models(df, tmp_path / "permuted")
    assert first["validation_metrics"] == second["validation_metrics"]
    assert first["best_model_name"] == second["best_model_name"]
    assert first["splits"]["train"]["end"] < first["splits"]["validation"]["start"]
    assert first["splits"]["validation"]["end"] < first["splits"]["test"]["start"]
    policies = [fit_operating_policy(joblib.load(r["model_path"]),
                                    pd.read_csv(r["validation_predictions_path"], float_precision="round_trip"),
                                    0.05) for r in (first, second)]
    assert policies[0].selected_column == policies[1].selected_column
    assert policies[0].thresholds == policies[1].thresholds
    assert policies[0].weights == policies[1].weights
    assert policies[0].alpha == policies[1].alpha
    other = pd.read_csv(second["test_predictions_path"], float_precision="round_trip")
    orig = evaluate_operating_policy(policies[0], test, 0.05)[0]
    perm = evaluate_operating_policy(policies[1], other, 0.05)[0]
    np.testing.assert_allclose(orig["score_final_operating_policy"], perm["score_final_operating_policy"])
    for column in CANDIDATES:
        package = tmp_path / "policy.joblib"
        joblib.dump(replace(policies[0], selected_column=column), package)
        policy = joblib.load(package)
        np.testing.assert_allclose(policy.predict_proba(test[MODEL_FEATURES])[:, 1], orig[column])
        # A single request must use frozen thresholds, even without other rows.
        np.testing.assert_allclose(policy.predict_proba(test[MODEL_FEATURES].iloc[:1])[:, 1], orig[column].iloc[:1])


def test_gate_requires_measured_evidence_and_enforces_all_configured_limits():
    gates = yaml.safe_load((ROOT / "configs/release_gates.yaml").read_text())
    baseline = dict(pr_auc=0.4, precision_at_capacity=0.4, fraud_loss_capture_rate=0.4, ece=0.05)
    final = dict(pr_auc=0.5, precision_at_capacity=0.5, fraud_loss_capture_rate=0.5, ece=0.05,
                 p95_latency_ms=10, feature_null_rate=0.1, unsupported_claim_rate=0.0)
    assert evaluate_release_gates(final, baseline, gates)["decision"] == "PASS"
    for field in final:
        missing = final.copy()
        del missing[field]
        assert evaluate_release_gates(missing, baseline, gates)["decision"] == "BLOCK"
        assert evaluate_release_gates({**final, field: np.nan}, baseline, gates)["decision"] == "BLOCK"
    for field in ["feature_null_rate", "unsupported_claim_rate"]:
        assert evaluate_release_gates({**final, field: 0.3}, baseline, gates)["decision"] == "BLOCK"


def test_source_scoping_and_parity_include_missing_accounts(tmp_path):
    import sqlite3

    from src.feature_store.online_lookup import build_online_store, lookup_account
    from src.feature_store.parity_checks import offline_online_parity

    raw = generate_public_style_fraud_sample(n=2).assign(
        dataset_source=["a", "b"], account_id_hash="same", device_id_hash="device"
    )
    features = build_features(raw)
    assert features["txn_count_prior"].tolist() == [0, 0]
    assert features["device_seen_count_prior"].tolist() == [0, 0]
    db = tmp_path / "lookup.sqlite"
    build_online_store(features, db)
    with pytest.raises(ValueError):
        lookup_account(db, "same")
    assert lookup_account(db, "same", "b")["event_id"] == raw["event_id"].iloc[1]
    assert offline_online_parity(features, str(db))["parity_pass"]
    with sqlite3.connect(db) as conn:
        conn.execute("delete from latest_account_features where dataset_source = 'b'")
    assert not offline_online_parity(features, str(db))["parity_pass"]
