# Baseline vs Specialty Ablation Report

These are test metrics. Model selection, calibration choice, blend weights, envelope thresholds and policy selection are frozen before test evaluation. Only the final serialized policy has measured single-row p95 latency in milliseconds.

| model                         |   pr_auc |   roc_auc |   precision_at_capacity |   recall_at_capacity |   fraud_loss_capture_rate |   brier |    ece |   p95_latency_ms |   risk_region_f1_amount |
|:------------------------------|---------:|----------:|------------------------:|---------------------:|--------------------------:|--------:|-------:|-----------------:|------------------------:|
| logistic_regression           |   0.5194 |    0.7458 |                  0.7188 |               0.4340 |                    0.8443 |  0.1715 | 0.3144 |                  |                         |
| random_forest                 |   0.4794 |    0.7487 |                  0.6562 |               0.3962 |                    0.8216 |  0.0906 | 0.1458 |                  |                         |
| gradient_boosting             |   0.4122 |    0.7292 |                  0.5625 |               0.3396 |                    0.7612 |  0.0757 | 0.0518 |                  |                         |
| calibrated_operating_champion |   0.4683 |    0.7275 |                  0.6562 |               0.3962 |                    0.8210 |  0.0589 | 0.0329 |                  |                         |
| selected_operating_champion   |   0.4683 |    0.7275 |                  0.6562 |               0.3962 |                    0.8210 |  0.0589 | 0.0329 |                  |                         |
| residual_corrected            |   0.4843 |    0.7533 |                  0.6875 |               0.4151 |                    0.8410 |  0.0695 | 0.1147 |                  |                         |
| envelope_pruned               |   0.4832 |    0.7528 |                  0.6875 |               0.4151 |                    0.8410 |  0.0696 | 0.1152 |                  |                  0.8372 |
| final_operating_policy        |   0.4843 |    0.7533 |                  0.6875 |               0.4151 |                    0.8410 |  0.0695 | 0.1147 |           4.4759 |                         |

## Interpretation

The project treats improvements broadly: PR-AUC, Precision@review capacity, fraud-loss capture, calibration, and review-burden tradeoffs are all decision-relevant. The release gates evaluate the frozen policy and its supporting evidence.
