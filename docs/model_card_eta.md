# Model Card — Delivery Time Prediction

## 1. Model identity

- Model name: Zomato ETA Prediction Model
- Model type: Linear Regression
- Artifact: `models/eta_pipeline.joblib`
- Project: Zomato Order Intelligence Platform

## 2. Intended use

Estimate delivery time in minutes using order, restaurant,
distance, preparation, weather and operational information.

Suitable for:
- Delivery-time estimates.
- Operational planning.
- Identifying orders that may need delivery monitoring.

Not suitable for:
- Guaranteeing an exact delivery time.
- Automatic customer compensation decisions.
- Employee performance evaluation without independent evidence.

## 3. Training data

- Training records: 9,568.
- Held-out test records: 2,392.
- Dataset: Synthetic food-delivery order data.
- Data split: 80:20.
- Random state: 42.

## 4. Model performance

Held-out test results:

- MAE: 3.5371 minutes.
- RMSE: 4.9223 minutes.
- R-squared: 0.8886.
- Baseline mean-prediction MAE: 11.3617 minutes.

The model substantially improves on the baseline in this
synthetic evaluation.

## 5. Features

The pipeline uses engineered features including:
- Distance and preparation time.
- Rider load and order characteristics.
- Weather and city.
- Restaurant frequency.
- Peak-hour and cyclical time features.
- Distance-weather interaction.

## 6. Limitations

- Training and test data are synthetic.
- Real-world traffic, road closures and rider availability
  may not be represented adequately.
- Performance may change across cities, seasons and restaurants.
- Predictions should not be interpreted as guarantees.
- Data drift monitoring is required.

## 7. Responsible use

- Display ETA as an estimate or range where appropriate.
- Communicate delays transparently.
- Do not penalise delivery staff solely on model predictions.
- Monitor errors across cities and operating conditions.
- Retain human review for exceptional delivery situations.

## 8. Monitoring

Use `reports/partE_drift_monitoring.md` to monitor input drift.
Re-evaluate MAE and RMSE using newly labelled data before
considering retraining.
