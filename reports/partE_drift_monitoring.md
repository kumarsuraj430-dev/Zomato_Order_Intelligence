# Part E — Data Drift Monitoring

## Objective

Monitor whether incoming data distributions differ from the
training reference data.

Training data is the reference population. We compare it with
the original test data and a deliberately shifted test dataset.

## Controlled drift experiment

Two changes were introduced into a copy of the test dataset:

1. Increase non-missing distance values by 4 km.
2. Increase heavy_rain records to 25% of the dataset.

Original test rows: 2,392  
Shifted test rows: 2,392  
Original heavy_rain records: 184  
Shifted heavy_rain records: 598  
Shifted heavy_rain share: 25.00%

The original test dataset was not modified.

## Methodology

- KS two-sample test was applied to non-missing numeric observations.
- PSI used training-data quantile bins.
- Duplicate quantile edges were removed.
- Actual bin counts were recorded.
- Empty-bin smoothing used 0.0001.
- Missing numeric observations were excluded from KS and PSI;
  missing rates were reported separately.
- Weather PSI used four categories: clear, rain, heavy_rain,
  and missing.
- promo_used was treated as one bin, so its PSI is zero by design.

## PSI interpretation

- PSI below 0.10: No material drift.
- PSI from 0.10 to 0.20: Monitor.
- PSI above 0.20: Significant drift.

## Results

### Original test

| Feature | KS statistic | KS p-value | PSI | Bins | Status |
|---|---:|---:|---:|---:|---|
| items | 0.00805 | 0.99962 | 0.00074 | 6 | No material drift |
| order_value_inr | 0.01327 | 0.886114 | 0.00168 | 10 | No material drift |
| distance_km | 0.01418 | 0.847073 | 0.00309 | 10 | No material drift |
| prep_time_min | 0.01436 | 0.832381 | 0.00297 | 10 | No material drift |
| rider_load | 0.00477 | 1 | 0.00090 | 5 | No material drift |
| promo_used | 0.00805 | 0.99962 | 0.00000 | 1 | No material drift |
| weather | N/A | N/A | 0.00068 | 4 | No material drift |

### Shifted test

| Feature | KS statistic | KS p-value | PSI | Bins | Status |
|---|---:|---:|---:|---:|---|
| items | 0.00805 | 0.99962 | 0.00074 | 6 | No material drift |
| order_value_inr | 0.01327 | 0.886114 | 0.00168 | 10 | No material drift |
| distance_km | 0.61784 | 3.40905e-321 | 9.53658 | 10 | Significant drift |
| prep_time_min | 0.01436 | 0.832381 | 0.00297 | 10 | No material drift |
| rider_load | 0.00477 | 1 | 0.00090 | 5 | No material drift |
| promo_used | 0.00805 | 0.99962 | 0.00000 | 1 | No material drift |
| weather | N/A | N/A | 0.23256 | 4 | Significant drift |

## Findings

The original test dataset showed no material drift across the
monitored features.

The shifted test dataset showed:

- Significant distance drift, with PSI approximately 9.54.
- Significant weather drift, with PSI approximately 0.233.
- No material drift in the other monitored features.

The distance KS statistic was approximately 0.618, indicating
a substantial difference between the reference and shifted
distance distributions.

## Proposed monitoring and retraining policy

1. Calculate PSI regularly using a fixed training reference.
2. PSI below 0.10: Continue routine monitoring.
3. PSI from 0.10 to 0.20: Investigate and monitor more frequently.
4. PSI above 0.20: Trigger an investigation and assess model
   performance on recent labelled data.
5. Consider retraining only after persistent drift is confirmed
   and the candidate model passes validation, leakage checks,
   and release gates.
6. Do not retrain solely because a single PSI value is high.

## Limitations

- The shifted dataset is an artificial stress test, not real
  production traffic.
- KS p-values depend on sample size and do not establish
  operational impact.
- Drift does not automatically mean model performance has
  deteriorated.
- promo_used PSI is not informative because it was deliberately
  treated as a single bin.
- Missing numeric values were monitored separately through
  missing-rate percentages.

## Conclusion

The monitoring method detected both deliberately introduced
distribution shifts while showing very low PSI for the original
test data. This demonstrates that the drift-monitoring process
can identify substantial changes in selected input features.
