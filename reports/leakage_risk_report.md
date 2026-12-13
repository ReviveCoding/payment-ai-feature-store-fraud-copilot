# Leakage Risk Report

Controls included:

- Equal timestamps stay in one partition. Account, device and counterparty histories use only earlier events within the same source.
- Account amount normalization uses prior observations. Prior failures enter history after the processing interval ends.
- Current payment status, processing time and fraud-type proxies are excluded from model and policy inputs.
- Validation selects the model, calibration option, residual blend, envelope weights, thresholds and final policy.
- The serialized final policy scores test events without labels. The test labels are used for reporting and release checks.
