# Part E — Responsible AI: City Fairness

## Objective

Evaluate whether the cancellation-risk model behaves differently
across geographic groups.

The evaluation uses the held-out test dataset and the selected
cancellation threshold of 0.09.

## City-level results

| City | Orders | Actual cancellations | Flagged orders | Selection rate | TPR | FPR | Precision |
|---|---:|---:|---:|---:|---:|---:|---:|
| Bengaluru | 518 | 33 | 113 | 0.2181 | 0.5758 | 0.1938 | 0.1681 |\n| Delhi | 450 | 25 | 77 | 0.1711 | 0.5600 | 0.1482 | 0.1818 |\n| Hyderabad | 426 | 29 | 80 | 0.1878 | 0.7241 | 0.1486 | 0.2625 |\n| Mumbai | 525 | 29 | 134 | 0.2552 | 0.6897 | 0.2298 | 0.1493 |\n| Pune | 473 | 41 | 87 | 0.1839 | 0.5854 | 0.1458 | 0.2759 |\n
## Overall fairness measures

- Demographic parity difference: 0.0841
- Equal opportunity difference: 0.1641
- Selection ratio (minimum / maximum): 0.6704

## Observations

- Mumbai has the highest selection rate (25.52%).
- Delhi has the lowest selection rate (17.11%).
- Hyderabad has the highest true positive rate (72.41%).
- Delhi has the lowest true positive rate (56.00%).
- Mumbai has the highest false positive rate (22.98%).
- Pune has the highest precision (27.59%).

## Responsible AI assessment

The measured differences indicate that model outcomes vary by city.
These differences should be investigated rather than automatically
classified as unfair treatment.

Each city has only 25 to 41 actual cancellations in this test set.
Therefore, city-level recall estimates may be statistically unstable.

City is used here as a geographic evaluation group. These results
do not establish discrimination or identify its cause.

## Human oversight and safeguards

- A high-risk flag should trigger review or proactive confirmation,
  not automatic cancellation or denial of service.
- Human staff should review consequential decisions.
- Monitor selection rate, recall, false positive rate and precision
  across cities over time.
- Investigate persistent differences using larger samples.
- Reassess fairness after model or threshold changes.

## Limitations

- Evaluation uses one held-out synthetic test dataset.
- Small positive cancellation counts limit metric reliability.
- No confidence intervals or statistical significance tests
  have been calculated for group differences.
- Geographic variation may reflect differences in data patterns,
  not necessarily model bias.

## Conclusion

The model's cancellation-risk predictions show measurable
variation across cities. Human review and continued fairness
monitoring are recommended before operational deployment.
