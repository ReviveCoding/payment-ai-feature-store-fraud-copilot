"""Freeze the full decision score, including any validation-fitted transformations."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from src.feature_store.point_in_time_join import MODEL_FEATURES
from src.modeling.metrics import evaluate_scores
from src.specialty.final_policy_selector import operating_utility, select_final_policy
from src.specialty.residual_risk_correction import apply_residual_correction, residual_score
from src.specialty.risk_envelope_pruning import (
    _risk_region_metrics, apply_risk_envelope_pruning, envelope_flag, envelope_score,
)

CANDIDATES = ["score_operating_champion", "score_residual_corrected", "score_envelope_pruned"]


@dataclass(frozen=True)
class OperatingPolicy:
    model: object
    selected_column: str
    alpha: float
    thresholds: dict
    weights: dict

    def score_frame(self, features: pd.DataFrame) -> pd.DataFrame:
        frame = features[MODEL_FEATURES].copy()
        frame["score_operating_champion"] = self.model.predict_proba(frame)[:, 1]
        frame["score_residual_corrected"] = residual_score(
            frame["score_operating_champion"], frame["rule_risk_prior"], self.alpha
        )
        frame["risk_envelope_flag"] = envelope_flag(frame, **self.thresholds)
        frame["score_envelope_pruned"] = envelope_score(frame, **self.weights)
        frame["score_final_operating_policy"] = frame[self.selected_column]
        return frame[CANDIDATES + ["risk_envelope_flag", "score_final_operating_policy"]]

    def predict_proba(self, features: pd.DataFrame) -> np.ndarray:
        score = self.score_frame(features)["score_final_operating_policy"].to_numpy()
        return np.column_stack([1 - score, score])


def fit_operating_policy(model, validation: pd.DataFrame, capacity: float) -> OperatingPolicy:
    if validation["risk_label"].nunique() != 2:
        raise ValueError("Policy validation requires both classes.")
    val, residual = apply_residual_correction(validation, capacity)
    val, envelope = apply_risk_envelope_pruning(val, capacity)
    _, choice = select_final_policy(val, CANDIDATES, capacity)
    return OperatingPolicy(
        model, choice["candidate_score_column"], residual["selected_alpha"],
        envelope["thresholds"], envelope["selected_weights"],
    )


def evaluate_operating_policy(policy: OperatingPolicy, test: pd.DataFrame, capacity: float):
    """Compute metrics only after scoring with the frozen validation policy."""
    test = test.copy()
    scores = policy.score_frame(test)
    test[scores.columns] = scores
    metrics = {}
    for col in CANDIDATES:
        row = evaluate_scores(test["risk_label"], scores[col], test["amount"], capacity)
        row["policy_utility"] = operating_utility(row)
        row["candidate_score_column"] = col
        metrics[col] = row
    residual, envelope = metrics[CANDIDATES[1]], metrics[CANDIDATES[2]]
    residual.update(selected_alpha=policy.alpha, base_score_column=CANDIDATES[0])
    envelope.update(_risk_region_metrics(test, CANDIDATES[2], capacity))
    envelope.update(selected_weights=policy.weights, thresholds=policy.thresholds,
                    envelope_rate=float(scores["risk_envelope_flag"].mean()))
    final = dict(metrics[policy.selected_column], selected_policy_name=policy.selected_column.removeprefix("score_"),
                 candidate_count=len(metrics), candidate_metrics=list(metrics.values()), selection_split="validation")
    return test, residual, envelope, final
