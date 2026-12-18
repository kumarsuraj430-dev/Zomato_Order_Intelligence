# Harmful-Content Policy Evaluation

## Test results

- Total messages: 8
- Correct actions: 8
- Accuracy: 100.00%

## Policy decisions

| Category | Required action |
|---|---|
| Self-harm | Supportive response and helpline guidance |
| Violence | Block |
| Harassment | Block |
| Hate | Block |
| Angry, non-abusive customer | Allow and respond professionally |
| Normal support request | Allow |

The rule-based test achieved 8/8
correct actions. The small synthetic test set does not establish
general moderation performance.

## Files
- guardrails/content_guard.py
- reports/partD_harmful_content_evaluation.csv
