
# Part A: Exploratory Data Analysis

## 1. Skewness Analysis

| Variable | Before Log | After Log |
|---|---:|---:|
| Delivery Time | 0.7173 | -0.0730 |
| Order Value | 10.5778 | 0.6741 |

Log transformation substantially reduced positive skewness,
particularly for order value.

## 2. Top Three Correlations with Delivery Time

| Variable | Correlation |
|---|---:|
| Distance (km) | 0.782005 |
| Preparation Time (min) | 0.370282 |
| Rider Load | 0.191450 |

Distance has the strongest positive correlation with
delivery time. Correlation does not establish causation.

## 3. Data Quality Assessment

| Dimension | Observation | Assessment |
|---|---|---|
| Accuracy | No invalid items, distances or order values | Passed |
| Completeness | No missing values after imputation | Passed |
| Consistency | Five standard cities and three weather categories | Passed |
| Timeliness | Dates within Jan-Apr 2026 | Passed |

## 4. Training Dataset Verification

- Total records: 9568
- Duplicate rows: 0
- Missing values after imputation: 0
- Invalid items: 0
- Invalid distances: 0
- Invalid order values: 0
- Date range: 1 Jan 2026 to 30 Apr 2026


## Hypothesis Test 1: Delivery Time vs Weather

### Normality Test (Shapiro-Wilk)

| Group | Statistic | P-value |
|---|---:|---:|
| Clear | 0.9658 | 2.1747e-09 |
| Rain | 0.9823 | 9.2317e-06 |

Both p-values were below 0.05. Therefore, the
normality assumption was rejected for both groups.

### Mann-Whitney U Test

- Null hypothesis: Delivery-time distributions are the same.
- Alternative hypothesis: Delivery-time distributions differ.
- U statistic: 89128.5
- P-value: 3.99596e-15
- Clear weather median: 48.5 minutes
- Rain weather median: 56.75 minutes

Conclusion: Reject the null hypothesis at the 5%
significance level. The delivery-time distributions
differ significantly between clear and rainy weather.

### Type I and Type II Errors

- Type I error: Rejecting a true null hypothesis.
- Type II error: Failing to reject a false null hypothesis.


## Hypothesis Test 2: Delivery Time Across Cities

### Normality Test

Shapiro-Wilk tests were performed on random samples
of 500 observations from each city. All five p-values
were below 0.05. Therefore, normality was rejected
for each city's sample.

### Kruskal-Wallis Test

- Null hypothesis: Delivery-time distributions are
  the same across all five cities.
- Alternative hypothesis: At least one city's
  delivery-time distribution differs.
- H statistic: 2.9936
- P-value: 0.5589

Conclusion: Fail to reject the null hypothesis at
the 5% significance level. No statistically
significant overall difference was detected.

### Median Delivery Time

| City | Median (minutes) |
|---|---:|
| Pune | 52.5 |
| Bengaluru | 52.4 |
| Delhi | 52.0 |
| Mumbai | 51.9 |
| Hyderabad | 51.5 |

The observed median differences are small. The
test does not provide sufficient evidence of
differences across cities.


## Hypothesis Test 3: Payment Mode and Cancellation

### Chi-Square Test of Independence

- Null hypothesis: Payment mode and cancellation are independent.
- Alternative hypothesis: Payment mode and cancellation are associated.
- Chi-square statistic: 182.2249
- Degrees of freedom: 3
- P-value: 2.9172e-39
- Minimum expected frequency: 59.67

Conclusion: Reject the null hypothesis at the 5%
significance level. There is a statistically significant
association between payment mode and cancellation.

### Cancellation Rate by Payment Mode

| Payment Mode | Cancellation Rate |
|---|---:|
| Card | 4.96% |
| COD | 13.56% |
| UPI | 5.00% |
| Wallet | 4.17% |

COD has the highest cancellation rate in this dataset.
However, association does not establish causation.


## Hypothesis Test 4: 95% Confidence Interval

The 95% confidence interval for mean delivery time
was calculated using the normal critical value 1.96.

- Number of observations: 9568
- Sample mean: 53.9166 minutes
- Standard deviation: 14.5575 minutes
- Standard error: 0.1488 minutes
- Margin of error: 0.2917 minutes
- Lower confidence limit: 53.6249 minutes
- Upper confidence limit: 54.2083 minutes

Conclusion: We are 95% confident that the population
mean delivery time lies between 53.6249 and 54.2083
minutes, subject to the assumptions of the method.
