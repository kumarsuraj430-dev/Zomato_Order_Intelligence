# Part E — Human Oversight Policy

## Objective

Convert cancellation-risk predictions into practical actions
while retaining human control over consequential decisions.

## Risk bands

| Risk band | Probability | Action | Orders | Orders per 1,000 |
|---|---|---|---:|---:|
| Low | < 0.09 | No special action | 1901 | 794.73 |
| Medium | 0.09 to < 0.50 | Proactive confirmation | 477 | 199.41 |
| High | >= 0.50 | Human review / call | 14 | 5.85 |

## Observed test results

- Total test orders: 2392
- Low-risk orders: 1901
- Medium-risk orders: 477
- High-risk orders: 14
- Orders requiring intervention: 491
- Selected cancellation threshold: 0.09

## Operational policy

### Low risk

No special intervention. Normal order monitoring continues.
A low-risk prediction does not guarantee that an order will not cancel.

### Medium risk

Send a proactive confirmation or reminder to the customer.
The customer must retain control over whether to continue the order.

### High risk

Refer the order to a trained support employee for review or a
customer call. The prediction must not automatically cancel the order.

## Business cost assumptions

- False negative cost: INR 120.
- False positive cost: INR 15.
- Selected training out-of-fold threshold: 0.09.

The 0.50 high-risk boundary is a provisional human-escalation
boundary, not an independently cost-optimised threshold.

## Human oversight safeguards

1. No automatic order cancellation based only on model output.
2. Employees may override model recommendations.
3. Record the reason for consequential human decisions.
4. Monitor false alarms and missed cancellations.
5. Review risk-band workloads periodically.
6. Reassess thresholds if operational costs or data patterns change.

## Limitations

- Estimates are based on one held-out synthetic test dataset.
- Production workloads may differ.
- Risk probabilities are model estimates, not certainties.
- A low-risk order can still cancel.
- Human review capacity must be considered before deployment.

## Conclusion

The proposed risk bands provide a structured way to allocate
customer-support attention. They preserve human oversight and
avoid treating model predictions as automatic decisions.
