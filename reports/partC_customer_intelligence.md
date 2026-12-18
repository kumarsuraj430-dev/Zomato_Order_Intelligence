# Part C — Customer Intelligence

## 1. Customer Segmentation

### Methodology

The customer dataset contains 1,800 customers.
Four numerical features were standardised:

- monthly_orders
- avg_order_value_inr
- promo_share
- late_night_share

K-Means clustering was performed for K=2 to K=7
using 10 initialisations and random_state=42.

### K-Means evaluation

| K | WCSS | Dunn Index |
|---|---:|---:|
| 2 | 3587.0425 | 0.1740 |
| 3 | 900.6426 | 0.3342 |
| 4 | 811.7905 | 0.0108 |
| 5 | 741.7513 | 0.0138 |
| 6 | 702.1487 | 0.0282 |
| 7 | 667.2131 | 0.0282 |

### Selection of K

K=3 was selected.

The largest reduction in WCSS occurs between K=2 and K=3.
After K=3, the reduction in WCSS becomes considerably smaller.
K=3 also achieves the highest Dunn Index of 0.3342,
indicating better separation relative to within-cluster spread.

## 2. Segment Profiles and Business Actions

The following means are on the original, unstandardised scale.

| Segment | Customers | Monthly Orders | Average Order Value (₹) | Promo Share | Late-night Share | Business Name |
|---|---:|---:|---:|---:|---:|---|
| 0 | 338 | 5.076 | 647.268 | 0.150 | 0.402 | Late-night premium customers |
| 1 | 842 | 3.063 | 280.618 | 0.101 | 0.054 | Occasional low-spend customers |
| 2 | 620 | 9.008 | 421.314 | 0.451 | 0.097 | Frequent promotion-responsive customers |

### Recommended actions

- Segment 0: Promote late-night meal combinations and ensure restaurant and rider availability during late hours.
- Segment 1: Send personalised re-engagement messages and affordable meal recommendations.
- Segment 2: Offer targeted loyalty rewards and carefully controlled promotions to encourage repeat orders while protecting margins.

## 3. Principal Component Analysis

PCA was performed on the four standardised customer features.

| Component | Explained Variance Ratio | Cumulative Variance |
|---|---:|---:|
| PC1 | 0.534105 | 0.534105 |
| PC2 | 0.404573 | 0.938679 |
| PC3 | 0.033699 | 0.972378 |
| PC4 | 0.027622 | 1.000000 |

Three components are required to explain at least 95% of the total variance.

### Segment centroids in two-dimensional PCA space

| Segment | PC1 | PC2 |
|---|---:|---:|
| 0 | 1.4340 | 2.2305 |
| 1 | -1.5106 | 0.0398 |
| 2 | 1.2697 | -1.2700 |

### PCA limitations

PCA creates new linear combinations of the original features, which can be less directly interpretable.
PCA maximises overall variance rather than cluster separation, so information relevant to segmentation may be lost.

## 4. Anomaly Detection

### Methodology

The cleaned training and test orders were combined, giving 11,960 orders.
Missing numerical values were imputed using the median.

Three anomaly detection methods were compared against anomaly_truth.csv:

1. Z-score: absolute Z-score greater than 3 on order_value_inr.
2. IQR: 1.5 × IQR fences on order_value_inr.
3. Isolation Forest: contamination=0.01 and random_state=42,
   using items, order_value_inr, distance_km, prep_time_min and rider_load.

### Three-method comparison

| Method | Flagged Count | True Positives | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|
| Z-score | 120 | 120 | 1.0000 | 1.0000 | 1.0000 |
| IQR | 156 | 120 | 0.7692 | 1.0000 | 0.8696 |
| Isolation Forest | 120 | 117 | 0.9750 | 0.9750 | 0.9750 |

### Isolation Forest sensitivity analysis

| Contamination | Flagged Count | True Positives | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|
| 0.005 | 60 | 60 | 1.0000 | 0.5000 | 0.6667 |
| 0.010 | 120 | 117 | 0.9750 | 0.9750 | 0.9750 |
| 0.020 | 240 | 120 | 0.5000 | 1.0000 | 0.6667 |

### Deployment assessment

Z-score gives the best measured result on the supplied labelled dataset, with precision and recall of 1.00. Isolation Forest at contamination 0.01 is a strong multivariate alternative, with an F1 score of 0.975. IQR detects all known anomalies but produces more false positives. Z-score can fail when distributions are strongly skewed or when many extreme values distort the mean and standard deviation. This concern is relevant because Part A found order-value skewness of 10.5778. These results should be validated on new operational data before deployment.

## 5. Item-Based Collaborative Filtering

### Dataset and sparsity

The interaction dataset contains:

- Total ratings: 19,694
- Unique users: 2,996
- Unique restaurants: 80
- Possible user-restaurant combinations: 239,680
- Observed interactions: 19,694
- Matrix sparsity: 91.78%

### Methodology

The ratings were randomly divided into 80% training and 20% testing,
using random_state=42.

The training set contains 15,755 ratings.
The testing set contains 3,939 ratings.

A user-restaurant rating matrix was constructed using training ratings.
Each user's ratings were mean-centred using that user's training mean.
Missing centred ratings were filled with zero.

Item-item cosine similarity was calculated between restaurant columns.

For each prediction, only positively similar restaurants already rated by the user in training were considered. The ten highest-similarity neighbours were retained, with ties resolved by smaller restaurant ID.

The predicted rating was calculated as the user's mean plus the similarity-weighted average of the neighbours' centred ratings. If no positive neighbour existed, the user's mean was used. If the user had no training ratings, the global training mean was used.

### Model evaluation

| Method | Test RMSE |
|---|---:|
| Global Mean Baseline | 1.1751 |
| Item-Based Collaborative Filtering | 1.0055 |

The item-based model reduced RMSE by 14.44% compared with the global mean baseline.

### Final Top-5 recommendations

The final model was refitted using all 19,694 interactions after evaluation.
Restaurants already rated by each user were excluded from recommendations.

| User ID | Rank | Restaurant ID | Predicted Rating |
|---:|---:|---:|---:|
| 1 | 1 | 71 | 2.469076 |
| 1 | 2 | 58 | 2.343936 |
| 1 | 3 | 56 | 2.288605 |
| 1 | 4 | 46 | 2.282392 |
| 1 | 5 | 6 | 2.278685 |
| 2 | 1 | 42 | 4.781524 |
| 2 | 2 | 68 | 4.723649 |
| 2 | 3 | 10 | 4.698831 |
| 2 | 4 | 8 | 4.680101 |
| 2 | 5 | 59 | 4.644614 |
| 3 | 1 | 1 | 4.000000 |
| 3 | 2 | 11 | 4.000000 |
| 3 | 3 | 12 | 4.000000 |
| 3 | 4 | 13 | 4.000000 |
| 3 | 5 | 14 | 4.000000 |

### Conclusion

The customer intelligence analysis identified three actionable customer
segments, compared three anomaly detection methods, and developed an
item-based restaurant recommender.

The recommender achieved a test RMSE of 1.0055, improving upon the
global mean baseline by 14.44%.
