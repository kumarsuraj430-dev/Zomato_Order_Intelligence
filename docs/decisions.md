# Project Decision Log

This document records important technical and operational decisions.

## Decision 1 — Use Linear Regression for ETA

**Context:** Several regression models were evaluated for delivery-time prediction.

**Decision:** Select the Linear Regression pipeline for the final ETA model.

**Evidence:** Held-out test MAE was 3.5371 minutes, RMSE was
4.9223 minutes and R-squared was 0.8886.

**Consequence:** The final model is relatively simple and provides
strong performance on the synthetic test dataset. Real-world
validation remains necessary.

## Decision 2 — Use Logistic Regression for Cancellation Risk

**Context:** Logistic Regression, Random Forest, XGBoost and a
neural-network challenger were evaluated.

**Decision:** Retain Logistic Regression as the final cancellation model.

**Evidence:** At threshold 0.09, test precision was 0.1996,
recall was 0.6242 and estimated cost was INR 5,424.33 per
1,000 orders. The neural network had substantially higher
estimated cost at the same threshold.

**Consequence:** The project prioritises cost-sensitive
performance and interpretability over model complexity.

## Decision 3 — Select Cancellation Threshold Using Training OOF Data

**Context:** Cancellation is a minority-class outcome and the
default threshold of 0.50 misses many cancellations.

**Decision:** Select threshold 0.09 using training out-of-fold
predictions and the stated false-negative and false-positive costs.

**Consequence:** The held-out test set remains separate from
threshold selection. At this threshold, test recall was 0.6242.
False alarms remain an operational limitation.

## Decision 4 — Preserve Human Oversight

**Context:** Cancellation predictions can affect customer
experience and operational decisions.

**Decision:** Use three risk bands: Low, Medium and High.
Medium orders receive proactive confirmation; High orders
are referred for human review.

**Consequence:** The model recommends actions but does not
automatically cancel orders or deny service.

## Decision 5 — Keep the API Compatible With Offline Pipelines

**Context:** Predictions from the API must match the saved
machine-learning pipelines.

**Decision:** Use the same feature preparation and saved
pipeline artifacts in API inference.

**Evidence:** Five test rows produced matching offline and API
ETA and cancellation predictions.

**Consequence:** API compatibility is verified for the tested
examples. Broader production testing is still required.

## Decision 6 — Use Privacy-Conscious Prediction Logs

**Context:** Operational monitoring requires prediction,
latency and model-version information.

**Decision:** Log endpoint, timestamp, model version,
prediction, confidence and limited operational metadata.
Do not log raw customer questions or request bodies.

**Consequence:** Basic monitoring is possible while reducing
unnecessary collection of potentially sensitive information.

## Decision 7 — Monitor Drift Before Retraining

**Context:** Changes in distance and weather distributions
can affect model inputs.

**Decision:** Monitor KS statistics, PSI and missingness.
Investigate persistent significant drift before retraining.

**Consequence:** Retraining is not triggered by a single drift
measurement. New models must pass validation and release gates.

## Decision 8 — Disclose Synthetic Data Limitations

**Context:** The project uses generated food-delivery records.

**Decision:** Clearly identify the dataset and evaluation as synthetic.

**Consequence:** Results demonstrate a working prototype,
not proven performance on a real commercial delivery platform.
