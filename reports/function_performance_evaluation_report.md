# Function and Performance Evaluation Report

## Summary

- Status: **PASS**
- core_reports_present: 10/10
- model_registry_present: True
- release_decision_detected: True
- ablation_metrics_detected: True
- feature_store_validation_detected: True
- data_quality_checks_detected: True

## Core Report Availability

- feature_store_validation_report.md: PASS
- baseline_vs_specialty_ablation_report.md: PASS
- model_selection_report.md: PASS
- kpi_policy_readout.md: PASS
- release_decision.md: PASS
- data_quality_and_backfill_report.md: PASS
- model_monitoring_baseline_report.md: PASS
- drift_monitoring_report.md: PASS
- explainability_report.md: PASS
- batch_scoring_contract_report.md: PASS

## Performance Evidence Extracts


### baseline_vs_specialty_ablation_report.md

- These are test metrics. Model selection, calibration choice, blend weights, envelope thresholds and policy selection are frozen before test evaluation. Only the final serialized policy has measured single-row p95 latency in milliseconds.
- | model                         |   pr_auc |   roc_auc |   precision_at_capacity |   recall_at_capacity |   fraud_loss_capture_rate |   brier |    ece |   p95_latency_ms |   risk_region_f1_amount |
- | calibrated_operating_champion |   0.4683 |    0.7275 |                  0.6562 |               0.3962 |                    0.8210 |  0.0589 | 0.0329 |                  |                         |
- | residual_corrected            |   0.4843 |    0.7533 |                  0.6875 |               0.4151 |                    0.8410 |  0.0695 | 0.1147 |                  |                         |
- | envelope_pruned               |   0.4832 |    0.7528 |                  0.6875 |               0.4151 |                    0.8410 |  0.0696 | 0.1152 |                  |                  0.8372 |
- The project treats improvements broadly: PR-AUC, Precision@review capacity, fraud-loss capture, calibration, and review-burden tradeoffs are all decision-relevant. The release gates evaluate the frozen policy and its supporting evidence.

### model_selection_report.md

- "selected_policy": "score_residual_corrected",
- "residual_alpha": 0.5657142857142857,
- "envelope_thresholds": {
- "envelope_weights": {
- "pr_auc": 0.280853547192544,
- "precision_at_capacity": 0.4,
- "recall_at_capacity": 0.22727272727272727,
- "review_burden": 0.05,
- "fraud_loss_captured": 94080.01999999999,
- "total_fraud_loss": 148070.03,
- "fraud_loss_capture_rate": 0.6353751667369825,
- "pr_auc": 0.30151894494495113,
- "precision_at_capacity": 0.4,
- "recall_at_capacity": 0.22727272727272727,
- "review_burden": 0.05,
- "fraud_loss_captured": 90866.09,
- "total_fraud_loss": 148070.03,
- "fraud_loss_capture_rate": 0.6136696939954696,
- "pr_auc": 0.2849474317298273,
- "precision_at_capacity": 0.44,
- "recall_at_capacity": 0.25,
- "review_burden": 0.05,
- "fraud_loss_captured": 97267.67,
- "total_fraud_loss": 148070.03,
- "fraud_loss_capture_rate": 0.6569031558918439,
- "calibrated_operating_champion": {
- "pr_auc": 0.3252182082896822,
- "precision_at_capacity": 0.4,
- "recall_at_capacity": 0.22727272727272727,
- "review_burden": 0.05,

### kpi_policy_readout.md

- Policy scenarios compare fraud capture, review capacity, calibration, and decision score.
- |   pr_auc |   roc_auc |   precision_at_capacity |   recall_at_capacity |   review_burden |   fraud_loss_captured |   total_fraud_loss |   fraud_loss_capture_rate |   false_negative_loss |   brier |    ece | scenario               |   decision_score |
- |   0.4843 |    0.7533 |                  0.6875 |               0.4151 |          0.0512 |           267346.3900 |        317892.1600 |                    0.8410 |            50545.7700 |  0.0695 | 0.1147 | residual_corrected     |           0.5773 |
- |   0.4832 |    0.7528 |                  0.6875 |               0.4151 |          0.0512 |           267346.3900 |        317892.1600 |                    0.8410 |            50545.7700 |  0.0696 | 0.1152 | envelope_pruned        |           0.5772 |
- |   0.4683 |    0.7275 |                  0.6562 |               0.3962 |          0.0512 |           260991.7700 |        317892.1600 |                    0.8210 |            56900.3900 |  0.0589 | 0.0329 | calibrated             |           0.5659 |

### release_decision.md

- Decision: **BLOCK**
- "decision": "BLOCK",
- "pr_auc_lift": 0.01596376355827589,
- "precision_at_5pct_lift": 0.03125,
- "loss_capture_lift": 0.019989860712513297,
- "p95_latency_ms": 4.475903800175729,
- "pr_auc_lift": true,
- "precision_at_5pct_lift": true,
- "loss_capture_lift": true,
- "p95_latency_ms": true,
- The unsupported-claim gate counts investigations flagged for insufficient evidence, including abstentions. The demo checks five cases. This decision applies only to the local reference framework.

### drift_monitoring_report.md

- Interpretation guide: PSI below 0.10 is usually treated as low shift, 0.10-0.25 as moderate review, and above 0.25 as high shift requiring investigation. These thresholds are heuristic and should be replaced by organization-specific standards in production.

### model_monitoring_baseline_report.md

- "status": "PASS",
- "baseline_type": "local_model_monitor_style_baseline",
- "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
- "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
- "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
- "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
- "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
- "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
- "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
- "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
- "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
- "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
- "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
- "claim_boundary": "Local monitoring baseline only. Not an active SageMaker Model Monitor schedule unless deployed on AWS."
- This local artifact mirrors a production monitoring baseline: feature distribution statistics, constraints, and score distribution summaries. It is not an active SageMaker Model Monitor schedule unless deployed on AWS.

### explainability_report.md

- "status": "PASS",
- "method": "permutation_importance_average_precision",
- | feature                 |   importance_mean_pr_auc_drop |   importance_std |
- This report provides local permutation-importance diagnostics for the operating champion. It is intended for model-review discussion, not as a substitute for enterprise-approved explainability tooling.

### batch_scoring_contract_report.md

- "status": "PASS",
- "decision_counts": {
- "human_review": 24
- "claim_boundary": "Offline batch scoring sample only. Not a production decision service."
- The generated batch scoring sample documents the score column, decision mapping, decision counts, and human-review routing output. It is an offline contract artifact, not a production decision service.

## Verdict

- Core functional and performance evidence is present.
