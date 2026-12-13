# Model Selection Report

This project separates statistical ranking performance from operating-policy usefulness.

```json
{
  "splits": {
    "train": {
      "rows": 1375,
      "start": "2025-01-01 00:44:00",
      "end": "2025-02-02 12:35:00"
    },
    "validation": {
      "rows": 500,
      "start": "2025-02-02 12:49:00",
      "end": "2025-02-14 23:10:00"
    },
    "test": {
      "rows": 625,
      "start": "2025-02-14 23:27:00",
      "end": "2025-03-01 23:10:00"
    }
  },
  "selection_split": "validation",
  "selected_policy": "score_residual_corrected",
  "residual_alpha": 0.5657142857142857,
  "envelope_thresholds": {
    "model_thr": 0.2706838884034785,
    "prior_thr": 0.44523204416262596
  },
  "envelope_weights": {
    "env_boost": 0.15,
    "prior_weight": 0.0
  },
  "validation_metrics": {
    "logistic_regression": {
      "pr_auc": 0.280853547192544,
      "roc_auc": 0.712719298245614,
      "precision_at_capacity": 0.4,
      "recall_at_capacity": 0.22727272727272727,
      "review_burden": 0.05,
      "fraud_loss_captured": 94080.01999999999,
      "total_fraud_loss": 148070.03,
      "fraud_loss_capture_rate": 0.6353751667369825,
      "false_negative_loss": 53990.01000000001,
      "brier": 0.16913289122885417,
      "ece": 0.2905299785576643,
      "policy_utility": 0.3312891173952083
    },
    "random_forest": {
      "pr_auc": 0.30151894494495113,
      "roc_auc": 0.6047149122807017,
      "precision_at_capacity": 0.4,
      "recall_at_capacity": 0.22727272727272727,
      "review_burden": 0.05,
      "fraud_loss_captured": 90866.09,
      "total_fraud_loss": 148070.03,
      "fraud_loss_capture_rate": 0.6136696939954696,
      "false_negative_loss": 57203.94,
      "brier": 0.09150259762879188,
      "ece": 0.11194087820804349,
      "policy_utility": 0.3577654599509197
    },
    "gradient_boosting": {
      "pr_auc": 0.2849474317298273,
      "roc_auc": 0.6766846092503987,
      "precision_at_capacity": 0.44,
      "recall_at_capacity": 0.25,
      "review_burden": 0.05,
      "fraud_loss_captured": 97267.67,
      "total_fraud_loss": 148070.03,
      "fraud_loss_capture_rate": 0.6569031558918439,
      "false_negative_loss": 50802.36,
      "brier": 0.07973608164615244,
      "ece": 0.05399729782833939,
      "policy_utility": 0.3844555816122504
    },
    "calibrated_operating_champion": {
      "pr_auc": 0.3252182082896822,
      "roc_auc": 0.7192982456140351,
      "precision_at_capacity": 0.4,
      "recall_at_capacity": 0.22727272727272727,
      "review_burden": 0.05,
      "fraud_loss_captured": 94812.49,
      "total_fraud_loss": 148070.03,
      "fraud_loss_capture_rate": 0.6403219476621974,
      "false_negative_loss": 53257.53999999999,
      "brier": 0.07036306569471273,
      "ece": 0.012459634045038663,
      "policy_utility": 0.3877931016788081,
      "base_model": "gradient_boosting"
    }
  },
  "best_pr_auc_model_name": "random_forest",
  "policy_model_name": "gradient_boosting",
  "selected_operating_champion": "calibrated_operating_champion"
}
```

- `best_pr_auc_model_name` is the model with the strongest validation PR-AUC.
- `policy_model_name` is selected using a fraud-operations utility that balances PR-AUC, Precision@review capacity, fraud-loss capture, and calibration.
- `selected_operating_champion` is the score source used by downstream residual correction and risk-envelope pruning.
