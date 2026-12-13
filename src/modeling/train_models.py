from __future__ import annotations

import time
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from src.feature_store.point_in_time_join import MODEL_FEATURES
from src.feature_store.temporal import split_by_time
from src.modeling.metrics import evaluate_scores
from src.specialty.final_policy_selector import operating_utility


def temporal_split(df: pd.DataFrame, test_fraction: float = 0.25, validation_fraction: float = 0.20):
    return split_by_time(df, validation_fraction, test_fraction)


def train_vanilla_models(
    training_set: pd.DataFrame, model_dir: str | Path, test_fraction: float = 0.25,
    capacity_fraction: float = 0.05, validation_fraction: float = 0.20,
) -> dict:
    model_dir = Path(model_dir)
    model_dir.mkdir(parents=True, exist_ok=True)
    train, validation, test = temporal_split(training_set, test_fraction, validation_fraction)
    X_train, y_train = train[MODEL_FEATURES], train["risk_label"].astype(int)
    if y_train.nunique() != 2 or validation["risk_label"].nunique() != 2:
        raise ValueError("Training and policy validation each require both classes.")

    candidates = {
        "logistic_regression": Pipeline(
            [("scaler", StandardScaler()), ("clf", LogisticRegression(max_iter=500, class_weight="balanced"))]
        ),
        "random_forest": RandomForestClassifier(
            n_estimators=120, random_state=42, class_weight="balanced_subsample", min_samples_leaf=3
        ),
        "gradient_boosting": GradientBoostingClassifier(random_state=42),
    }
    # Optional strong tabular fraud baseline. LightGBM is fast on tabular fraud-style
    # data when installed. The demo remains deterministic when it is absent.
    try:
        from lightgbm import LGBMClassifier

        candidates["lightgbm_optional"] = LGBMClassifier(
            n_estimators=80,
            learning_rate=0.06,
            num_leaves=31,
            subsample=0.9,
            colsample_bytree=0.9,
            class_weight="balanced",
            random_state=42,
            verbose=-1,
            n_jobs=2,
        )
    except Exception:
        pass

    fitted_models = {}
    validation_scores = {}
    validation_metrics = {}
    timings = {}

    def fit_and_validate(name, model):
        started = time.perf_counter()
        model.fit(X_train, y_train)
        timings[name] = time.perf_counter() - started
        score = model.predict_proba(validation[MODEL_FEATURES])[:, 1]
        metrics = evaluate_scores(validation["risk_label"], score, validation["amount"], capacity_fraction)
        metrics["policy_utility"] = operating_utility(metrics)
        fitted_models[name] = model
        validation_scores[name] = score
        validation_metrics[name] = metrics

    for name, model in candidates.items():
        fit_and_validate(name, model)
    best_pr_name = max(candidates, key=lambda name: validation_metrics[name]["pr_auc"])
    policy_model_name = max(candidates, key=lambda name: validation_metrics[name]["policy_utility"])

    # Calibrate on the last part of training only. Keep event-time ties together.
    cal_name = "calibrated_operating_champion"
    split = train["event_time"].searchsorted(train["event_time"].iloc[int(len(train) * 0.8)])
    if y_train.iloc[:split].nunique() == 2 and y_train.iloc[split:].nunique() == 2:
        folds = [(np.arange(split), np.arange(split, len(train)))]
        calibrated = CalibratedClassifierCV(candidates[policy_model_name], cv=folds, ensemble=True, method="sigmoid")
        fit_and_validate(cal_name, calibrated)
        validation_metrics[cal_name]["base_model"] = policy_model_name
    downstream_name = max(fitted_models, key=lambda name: validation_metrics[name]["policy_utility"])
    joblib.dump(fitted_models[downstream_name], model_dir / "operating_champion.joblib")

    def predictions(frame, scores):
        output = frame.copy()
        for name, score in scores.items():
            output[f"score_{name}"] = score
        output["score_pr_auc_best"] = scores[best_pr_name]
        output["score_policy_best"] = scores[policy_model_name]
        if cal_name in scores:
            output["score_calibrated"] = scores[cal_name]
        output["score_operating_champion"] = scores[downstream_name]
        return output

    predictions(validation, validation_scores).to_csv(model_dir / "validation_predictions.csv", index=False)
    results, test_scores = {}, {}
    for name, model in fitted_models.items():
        score = model.predict_proba(test[MODEL_FEATURES])[:, 1]
        test_scores[name] = score
        metrics = evaluate_scores(test["risk_label"], score, test["amount"], capacity_fraction)
        metrics["policy_utility"] = operating_utility(metrics)
        metrics["train_time_sec"] = timings[name]
        results[name] = metrics
    results["selected_operating_champion"] = dict(results[downstream_name], champion_score_column="score_operating_champion")
    predictions(test, test_scores).to_csv(model_dir / "test_predictions.csv", index=False)
    splits = {}
    for name, frame in [("train", train), ("validation", validation), ("test", test)]:
        frame.to_csv(model_dir / f"{name}_split.csv", index=False)
        splits[name] = {"rows": len(frame), "start": str(frame.event_time.min()), "end": str(frame.event_time.max())}

    return {
        "results": results,
        "validation_metrics": validation_metrics,
        "splits": splits,
        "best_model_name": downstream_name,
        "best_pr_auc_model_name": best_pr_name,
        "policy_model_name": policy_model_name,
        "model_path": str(model_dir / "operating_champion.joblib"),
        "validation_predictions_path": str(model_dir / "validation_predictions.csv"),
        "test_predictions_path": str(model_dir / "test_predictions.csv"),
        "train_split_path": str(model_dir / "train_split.csv"),
        "test_split_path": str(model_dir / "test_split.csv"),
        "feature_names": MODEL_FEATURES,
    }
