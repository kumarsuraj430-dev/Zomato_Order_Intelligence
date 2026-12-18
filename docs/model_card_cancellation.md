# Model Card — Cancellation Risk Prediction

## 1. Model identity

- Model name: Zomato Cancellation Risk Model
- Model type: Logistic Regression
- Artifact: `models/cancel_pipeline.joblib`
- Threshold artifact: `models/cancel_threshold.json`
- Selected threshold: 0.09

## 2. Intended use

Estimate the probability that an order will be cancelled.

Suitable for:
- Prioritising proactive customer confirmation.
- Identifying orders that may need support attention.
- Operational monitoring and workload planning.

Not suitable for:
- Automatically cancelling orders.
- Denying service to customers.
- Penalising customers or delivery staff.
- Making consequential decisions without human review.

## 3. Training data

- Training records: 9,568.
- Held-out test records: 2,392.
- Training cancellation prevalence: approximately 6.54%.
- Dataset: Synthetic food-delivery order data.
- Data split: Stratified 80:20.

## 4. Model performance

Held-out test results at threshold 0.09:

- Precision: 0.1996.
- Recall: 0.6242.
- PR-AUC: 0.3134.
- True positives: 98.
- False positives: 393.
- False negatives: 59.
- True negatives: 1,842.
- Estimated cost: INR 5,424.33 per 1,000 orders.

Business cost assumptions:
- False negative: INR 120.
- False positive: INR 15.

## 5. Features

The model uses order and operational information including
distance, preparation time, rider load, order value, items,
city, weather, payment mode, promotional usage and an
outlier indicator.

Outcome fields such as cancellation result and delivery time
are not used as predictive features.

## 6. Limitations

- Data is synthetic and may not reflect real customer behaviour.
- Cancellation is a relatively rare outcome.
- The selected threshold generates false alarms.
- Predicted probabilities are not certainties.
- Performance may vary across cities and operating conditions.
- City-level fairness estimates have limited positive sample sizes.

## 7. Fairness assessment

Five-city test evaluation:

- Demographic parity difference: 0.0841.
- Equal opportunity difference: 0.1641.
- Selection ratio: 0.6704.

These differences require monitoring and investigation.
They do not independently establish discrimination.

## 8. Human oversight

- Below 0.09: No special action.
- 0.09 to below 0.50: Proactive customer confirmation.
- 0.50 and above: Human review or call.

Model predictions must not automatically cancel an order.
Employees should retain authority to review and override
recommendations.

## 9. Monitoring

Monitor:
- Precision, recall and PR-AUC.
- False positives and false negatives.
- PSI and input missingness.
- City-level selection and error rates.
- Human intervention workload.

Retraining requires fresh labelled data and successful
validation and release gates.
