from __future__ import annotations

import numpy as np
import pandas as pd

from src.modeling.metrics import evaluate_scores
from src.specialty.final_policy_selector import operating_utility


def residual_score(model, prior, alpha: float):
    return np.clip(alpha * model + (1 - alpha) * np.clip(prior, 0, 1), 0, 1)


def apply_residual_correction(preds: pd.DataFrame, capacity_fraction: float = 0.05) -> tuple[pd.DataFrame, dict]:
    """Fit residual correction on validation predictions only.

    Blends the selected operating champion with an interpretable rule-risk prior.
    Alpha is selected by operational utility rather than PR-AUC alone.
    """
    df = preds.copy()
    y = df["risk_label"].astype(int).values
    model_col = "score_operating_champion" if "score_operating_champion" in df.columns else "score_calibrated"
    model = df[model_col].values
    prior = df["rule_risk_prior"].clip(0, 1).values
    best = {"alpha": 1.0, "utility": -1.0, "metrics": None}
    for alpha in np.linspace(0.40, 0.98, 15):
        score = residual_score(model, prior, alpha)
        metrics = evaluate_scores(y, score, df["amount"].values, capacity_fraction)
        util = operating_utility(metrics)
        if util > best["utility"]:
            best = {"alpha": float(alpha), "utility": float(util), "metrics": metrics}
    df["score_residual_corrected"] = residual_score(model, prior, best["alpha"])
    metrics = best["metrics"] or evaluate_scores(
        y, df["score_residual_corrected"].values, df["amount"].values, capacity_fraction
    )
    metrics["selected_alpha"] = best["alpha"]
    metrics["base_score_column"] = model_col
    metrics["policy_utility"] = operating_utility(metrics)
    return df, metrics
