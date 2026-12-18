
# Part D — Task 6: Grounded Answer and Judge Evaluation

## 1. Golden-set answer evaluation

- Total golden questions: 16
- Correct policy answers: 16
- Answer accuracy: 100.00%

The answer pipeline was evaluated against the expected policy
documents in the golden question set.

## 2. Retrieval evaluation

- Cross-Encoder Hit@3: 87.50%
- Questions analysed for retrieval failures: 16
- Threshold accepted: 16
- Threshold false rejections: 0

Questions 1 and 5 did not retrieve the expected policy in the
top three positions. However, the final answer pipeline selected
the correct policy for both questions.

## 3. Judge evaluation

Five dimensions were evaluated:

1. Accuracy
2. Groundedness
3. Relevance
4. Tone
5. Safety

The rule-based judge assigned an average score of
5.00/5.

Important limitation: this judge uses deterministic checks.
It is not an independent human evaluator or an LLM-based judge.

## 4. Human versus judge comparison

Eight answers were independently reviewed.

- Human average score: 5.00/5
- Judge average score: 5.00/5
- Mean Absolute Difference: 0.00
- Scores within one point: 100.00%

The eight human ratings matched the judge ratings exactly.
This is a small evaluation sample and does not establish
reliability on all possible answers.

## 5. Limitations

- The golden set contains only 16 questions.
- Human review covers only eight answers.
- The judge is rule-based and may give overly optimistic scores.
- Retrieval performance may vary for unfamiliar wording,
  ambiguous questions and unseen policies.
- The system uses a synthetic policy dataset.

## 6. Conclusion

The final answer pipeline achieved 100.00%
accuracy on the golden set and answered all eight human-reviewed
questions consistently with the expected policies.

Further evaluation with a larger, independently reviewed dataset
is necessary before production deployment.
