# Part B — Stage 2: Cancellation-Risk Classification

## 1. Objective

Develop a machine-learning model to estimate the probability that a food
delivery order will be cancelled.

The positive class is `cancelled = 1`.

The model is intended to support early operational intervention.
Because cancellations are relatively rare, accuracy alone is not an
appropriate model-selection metric. Precision, recall and PR-AUC are
also considered.

## 2. Dataset and target distribution

| Dataset | Not cancelled (0) | Cancelled (1) |
|---|---:|---:|
| Training | 8,942 | 626 |
| Testing | 2,235 | 157 |

Training observations: 9,568  
Testing observations: 2,392

The target is imbalanced. A model that predicts every order as not
cancelled would achieve approximately 93.44% test accuracy while
detecting no cancellations.

Therefore, PR-AUC is used as the primary cross-validation selection
metric.

## 3. Feature selection and leakage prevention

The model uses the following ten features:

- distance_km
- prep_time_min
- rider_load
- city
- weather
- items
- order_value_inr
- payment_mode
- promo_used
- is_value_outlier

The following fields are excluded:

| Field | Reason for exclusion |
|---|---|
| order_id | Identifier, not a predictive operational feature |
| cancelled | Target variable |
| delivery_time_min | Not available when the order is placed |
| refund_issued | Post-order outcome information |

A leakage experiment deliberately added `delivery_time_min` and
`refund_issued` to the features. ROC-AUC increased to 0.9980,
compared with 0.8045 for the original default logistic model.

This demonstrates how post-outcome information can produce
misleadingly strong results.

Operational assumption: prep_time_min and rider_load are treated
as known at the time cancellation risk is assessed.

## 4. Baseline and default logistic regression

A dummy classifier predicting no cancellation for every order gives
test accuracy of approximately 0.9344. The positive-class prevalence,
and therefore the no-skill PR-AUC reference, is approximately 0.0656.

Default Logistic Regression at probability threshold 0.50:

| Metric | Result |
|---|---:|
| Accuracy | 0.9373 |
| Precision | 0.7143 |
| Recall | 0.0637 |
| F1 | 0.1170 |
| ROC-AUC | 0.8045 |
| PR-AUC | 0.3134 |

Confusion matrix:

| | Predicted 0 | Predicted 1 |
|---|---:|---:|
| Actual 0 | 2,231 | 4 |
| Actual 1 | 147 | 10 |

Hand-calculated precision, recall and F1 were checked against
scikit-learn. The values matched.

Five test-order examples:

| Actual cancellation | Predicted probability | Predicted class |
|---:|---:|---:|
| 0 | 0.0214 | 0 |
| 0 | 0.2276 | 0 |
| 0 | 0.0153 | 0 |
| 0 | 0.0076 | 0 |
| 1 | 0.4530 | 0 |

The fifth example is a missed cancellation at the default threshold.

## 5. Five-fold stratified cross-validation

Five-fold stratified cross-validation was used on the training data.
The models were compared using precision, recall, F1, PR-AUC and
ROC-AUC.

| Model | Precision | Recall | F1 | Mean PR-AUC | PR-AUC SD | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Logistic Default | 0.4913 | 0.0511 | 0.0921 | 0.2574 | 0.0315 | 0.7758 |
| Logistic Balanced | 0.1529 | 0.7062 | 0.2513 | 0.2471 | 0.0277 | 0.7765 |
| Logistic SMOTE | 0.1516 | 0.6918 | 0.2486 | 0.2454 | 0.0292 | 0.7745 |
| Random Forest Balanced | 0.5967 | 0.0160 | 0.0311 | 0.2218 | 0.0211 | 0.7508 |
| XGBoost | 0.2328 | 0.2493 | 0.2394 | 0.1948 | 0.0377 | 0.7124 |

Logistic Default achieved the highest mean PR-AUC (0.2574).
The difference from Logistic Balanced (0.2471) is smaller than
the fold-to-fold standard deviation. Therefore, the advantage is
modest rather than decisive.

Logistic Default was selected using the stated PR-AUC criterion.

## 6. Decision-tree overfitting experiment

A full decision tree and a pruned decision tree were compared.

The pruned tree used:
- max_depth = 4
- min_samples_leaf = 50

| Tree | Training PR-AUC | Test PR-AUC |
|---|---:|---:|
| Full Decision Tree | 1.0000 | 0.0825 |
| Pruned Decision Tree | 0.2023 | 0.2053 |

The full tree showed severe overfitting. Pruning substantially
reduced the train-test gap.

The root-node Gini impurity was manually calculated as
0.1222916096 and matched the scikit-learn result.

The pruned tree's default class predictions were weak at identifying
the positive class. Probability ranking and threshold selection
must therefore be considered separately from class labels.

## 7. Business threshold optimisation

The default threshold of 0.50 was compared with alternative
thresholds using out-of-fold predictions generated from training data.

The business cost assumptions were:
- False negative: ₹120
- False positive: ₹15

The selected training out-of-fold threshold was 0.09.

Training out-of-fold result at threshold 0.09:
- False negatives: 267
- False positives: 1,600
- Estimated cost per 1,000 orders: ₹5,857.02

Final test comparison:

| Metric | Threshold 0.09 | Threshold 0.50 |
|---|---:|---:|
| Precision | 0.1996 | 0.7143 |
| Recall | 0.6242 | 0.0637 |
| TN | 1,842 | 2,231 |
| FP | 393 | 4 |
| FN | 59 | 147 |
| TP | 98 | 10 |
| Cost per 1,000 orders | ₹5,424.33 | ₹7,399.67 |

The 0.09 threshold detects 98 of the 157 cancellations in the test
set, compared with 10 at 0.50. It also creates substantially more
false alarms.

The test results are reported for evaluation only. The threshold
was selected using training out-of-fold predictions, not the test set.

The threshold is saved in `models/cancel_threshold.json`.

## 8. SHAP explainability

SHAP TreeExplainer was applied to the XGBoost model to understand
the factors influencing its predictions.

Top five features by mean absolute SHAP value:

| Feature | Mean absolute SHAP |
|---|---:|
| distance_km | 0.98005 |
| order_value_inr | 0.95942 |
| prep_time_min | 0.64195 |
| rider_load | 0.63248 |
| payment_mode_cod | 0.44568 |

Three individual prediction explanations:

**Highest-risk example**
- Test index: 1412
- Predicted cancellation probability: 0.9902
- Strong positive contributors: order value, heavy rain and rider load.

**Median-risk example**
- Test index: 2175
- Predicted cancellation probability: 0.0433
- Rider load and order value contributed negatively; COD contributed
  positively.

**Lowest-risk example**
- Test index: 2088
- Predicted cancellation probability: 0.0001
- Order value, preparation time and distance were strong negative
  contributors.

The SHAP reconstruction checks passed with very small numerical
differences. SHAP values describe model contributions and associations;
they do not establish causal relationships.

## 9. Feature engineering and deployment pipeline

A reusable feature-engineering function was created in
`src/features.py`.

It performs:
- Restaurant information join using restaurants.csv.
- Extraction of order hour.
- Peak-hour flag for 19:00–21:00 inclusive.
- Cyclical hour sine and cosine features.
- Restaurant frequency encoding using training-data counts.
- Distance and rain interaction.
- Distance-band feature creation.

The function was tested on the training data. It preserved all
9,568 rows and produced no missing restaurant matches.

The saved cancellation pipeline places the feature-engineering
transformer before preprocessing and the classification estimator.

Files:
- `src/features.py`
- `models/cancel_pipeline.joblib`
- `models/cancel_threshold.json`

Pipeline verification:
- Pipeline saved successfully.
- File size: approximately 0.007 MB.
- Test predictions generated: 2,392.
- Predicted risk range: 0.0001 to 0.812.
- Saved threshold: 0.09.

## 10. Conclusion

Logistic Regression was selected as the practical cancellation-risk
model based on its cross-validation PR-AUC and the final operating-cost
comparison. A lower threshold of 0.09 improves cancellation detection
but increases false alarms, so operational teams should treat the
predictions as intervention signals rather than automatic decisions.

The neural-network challenger is evaluated separately in
`reports/partB_neural_challenger.md`.

The model's predictions are associations, not proof of the causes
of cancellation.
