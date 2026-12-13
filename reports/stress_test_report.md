# Small-Data Stress Test Report

These checks validate score behavior on local/synthetic data before any full public benchmark or cloud run.

```json
{
  "base": {
    "pr_auc": 0.48429592048040054,
    "roc_auc": 0.7532656023222062,
    "precision_at_capacity": 0.6875,
    "recall_at_capacity": 0.41509433962264153,
    "review_burden": 0.0512,
    "fraud_loss_captured": 267346.39,
    "total_fraud_loss": 317892.16000000003,
    "fraud_loss_capture_rate": 0.8409971167580854,
    "false_negative_loss": 50545.77000000002,
    "brier": 0.06946613496555967,
    "ece": 0.11470205227727501
  },
  "amount_shock": {
    "pr_auc": 0.48429592048040054,
    "roc_auc": 0.7532656023222062,
    "precision_at_capacity": 0.6875,
    "recall_at_capacity": 0.41509433962264153,
    "review_burden": 0.0512,
    "fraud_loss_captured": 401019.58499999996,
    "total_fraud_loss": 454581.805,
    "fraud_loss_capture_rate": 0.8821725387799012,
    "false_negative_loss": 53562.22000000003,
    "brier": 0.06946613496555967,
    "ece": 0.11470205227727501
  },
  "score_compression_drift": {
    "pr_auc": 0.48429592048040054,
    "roc_auc": 0.7532656023222062,
    "precision_at_capacity": 0.6875,
    "recall_at_capacity": 0.41509433962264153,
    "review_burden": 0.0512,
    "fraud_loss_captured": 267346.39,
    "total_fraud_loss": 317892.16000000003,
    "fraud_loss_capture_rate": 0.8409971167580854,
    "false_negative_loss": 50545.77000000002,
    "brier": 0.08260085112451265,
    "ece": 0.16269865792103452
  },
  "without_envelope_pruning": {
    "pr_auc": 0.48429592048040054,
    "roc_auc": 0.7532656023222062,
    "precision_at_capacity": 0.6875,
    "recall_at_capacity": 0.41509433962264153,
    "review_burden": 0.0512,
    "fraud_loss_captured": 267346.39,
    "total_fraud_loss": 317892.16000000003,
    "fraud_loss_capture_rate": 0.8409971167580854,
    "false_negative_loss": 50545.77000000002,
    "brier": 0.06946613496555967,
    "ece": 0.11470205227727501
  },
  "notes": [
    "Small-data stress tests are sanity checks, not production validation.",
    "Amount-shock evaluates sensitivity of fraud-loss capture.",
    "Score-compression drift evaluates whether ranking metrics are stable under mild calibration drift."
  ]
}
```

The stress tests are not production validation. They are intended to show that the framework includes robustness checks for payment amount shocks, score compression drift, and envelope-pruning contribution.
