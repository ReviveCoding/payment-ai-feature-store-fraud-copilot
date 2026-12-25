# What a fraud review queue captures and what it can explain

Technical report · payment-ai-feature-store-fraud-copilot

In the generated payment demo, 32 review slots cover 625 test transactions. Capturing a large share of labeled fraud amount is one objective. Producing a supported explanation for an investigation is another. The release decision depends on both.

## Time and information

The 2,500 generated events divide into 1,375 training, 500 validation and 625 test events. Tied timestamps stay together. Entity histories use only earlier events in the same source. The current transaction's processing duration and final status are unavailable at scoring time. ISO status proxies stay outside the fraud cohort.

Choose the policy on validation. For the highest-ranked 32 test cases, divide labeled fraud amount in the queue by all labeled fraud amount in the test set. This amount-weighted ratio differs from the share of fraud cases recovered.

## Test comparison

| Policy | Average precision | Queue precision | Amount captured | ECE |
| --- | ---: | ---: | ---: | ---: |
| Logistic regression | 0.5194 | 0.7188 | 84.43% | 0.3144 |
| Selected operating reference | 0.4683 | 0.6562 | 82.10% | 0.0329 |
| Final residual policy | 0.4843 | 0.6875 | 84.10% | 0.1147 |

Relative to the operating reference, the residual policy recovered one more positive in 32 reviews and about two additional percentage points of amount. Its calibration error increased. Logistic regression reached higher average precision and amount capture but had the largest calibration error.

## Release check

Reconcile the ablation table with the recorded decision. All five sampled investigations abstained for insufficient evidence. The conservative gate counts those flags and blocked release. That rate describes the evidence rule on five examples. It cannot be interpreted as a measured rate of fabricated answers. The larger source-specific benchmark files have different populations and should be evaluated separately.

## Source record

- [Project documentation at aef093c90](https://github.com/ReviveCoding/payment-ai-feature-store-fraud-copilot/blob/aef093c90ff15866c0fc8c9147577d41eb106418/README.md)
- [reports/baseline_vs_specialty_ablation_report.md](https://github.com/ReviveCoding/payment-ai-feature-store-fraud-copilot/blob/aef093c90ff15866c0fc8c9147577d41eb106418/reports/baseline_vs_specialty_ablation_report.md)
- [reports/release_decision.md](https://github.com/ReviveCoding/payment-ai-feature-store-fraud-copilot/blob/aef093c90ff15866c0fc8c9147577d41eb106418/reports/release_decision.md)
- [src/feature_store/point_in_time_join.py](https://github.com/ReviveCoding/payment-ai-feature-store-fraud-copilot/blob/aef093c90ff15866c0fc8c9147577d41eb106418/src/feature_store/point_in_time_join.py)
