
# Part B — ETA Delivery-Time Prediction Model

## 1. Objective

The objective is to predict food delivery time in minutes using order,
restaurant, distance, weather and operational information.

This is a regression problem.

## 2. Dataset

- Training observations: 9,568
- Test observations: 2,392
- Target variable: delivery_time_min
- Training and test split: 80:20
- Random seed: 42

The test set was kept separate from model training and hyperparameter
selection.

## 3. Models and Experiments

The following approaches were evaluated:

| Model / Experiment | Result |
|---|---:|
| Training mean baseline MAE | 11.3617 |
| Linear Regression test MAE (earlier pipeline) | 4.1086 |
| Random Forest test MAE (default) | 4.4776 |
| Tuned Random Forest CV MAE | 4.3749 |
| KNN best CV MAE (k=15) | 5.2916 |
| Ridge best CV MAE | 4.1122 |
| Lasso best CV MAE | 4.1113 |
| ElasticNet best CV MAE | 4.1122 |
| Random Forest randomized-search CV MAE | 4.3270 |
| XGBoost validation MAE | 4.1375 |

Note: These results come from different evaluation procedures
(cross-validation, validation holdout and test evaluation). They are
not directly equivalent. The final model was evaluated separately
on the test set.

## 4. Feature Engineering

A reusable feature engineering function was included as the first
step of the final pipeline.

It performs:

1. Restaurant information merge.
2. Extraction of order hour.
3. Peak-hour indicator for 7 PM to 9 PM.
4. Cyclical hour encoding using sine and cosine.
5. Restaurant frequency encoding using training data.
6. Distance and rain interaction.
7. Distance-band classification.

Restaurant frequency counts were calculated from training data only.
Unseen restaurants receive a frequency value of zero.

## 5. Feature Importance

The earlier Random Forest importance experiments identified these
important predictors:

- Distance travelled.
- Food preparation time.
- Weather conditions.
- Rider workload.

Permutation importance also showed distance and preparation time
as the strongest predictors.

These are model-based associations, not proof of causation.

## 6. Residual Analysis

The earlier Linear Regression test analysis showed:

- Mean residual: -0.0581 minutes.
- MAE: 4.1086 minutes.
- Residual standard deviation: 5.5199 minutes.
- Predictions within plus or minus 5 minutes: 68.56%.

Segment analysis showed that prediction errors generally increased
with delivery distance. Pune had the highest city-level MAE among
the five cities in that analysis.

These residual results refer to the earlier Linear Regression
pipeline, not the final feature-engineered pipeline.

## 7. Final Feature-Engineered ETA Model

The final pipeline uses:

- Feature engineering.
- Missing-value imputation.
- Numerical standardisation.
- Categorical one-hot encoding.
- Linear Regression.

### Final Test Results

| Metric | Result |
|---|---:|
| MAE | 3.5371 minutes |
| RMSE | 4.9223 minutes |
| R-squared | 0.8886 |
| Test observations | 2,392 |

The final model reduced MAE by approximately 13.9% compared with
the earlier Linear Regression pipeline.

The R-squared value indicates that the model explains approximately
88.86% of the variation in delivery time on the test set.

## 8. Prediction Verification

- Test predictions generated: 2,392.
- Minimum predicted delivery time: 18.79 minutes.
- Maximum predicted delivery time: 139.84 minutes.
- Saved pipeline: models/eta_pipeline.joblib.
- File size: 8.66 KB.
- Feature engineering is the first pipeline step.
- Predictions before and after loading were identical.

### Model SHA-256

9487b2761d2ca88291ab3eeed67ff99ef12bf29aae0f5f07c05e7664a015d0c0

## 9. Conclusion

The final feature-engineered Linear Regression pipeline achieved
an MAE of 3.5371 minutes and an R-squared value of 0.8886.

Feature engineering improved prediction performance compared with
the earlier baseline Linear Regression pipeline.

The complete pipeline was saved and successfully verified.
It can be reused for future delivery-time predictions without
manually repeating the feature engineering and preprocessing steps.
