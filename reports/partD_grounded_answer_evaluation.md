# Part D — Grounded Answers and Guardrail Evaluation

## 1. System design

The support assistant uses:
- Normalised sentence embeddings and dense cosine retrieval.
- Query expansion using customer-language aliases.
- BM25 keyword retrieval.
- Reciprocal Rank Fusion (RRF), with k=60.
- Cross-encoder reranking.
- A deterministic policy relevance safeguard.
- Similarity threshold: 0.3.
- Exact policy-ID lookup.
- Exact refusal: "I don't have information about that."

Answers quote the retrieved policy text rather than generating unsupported policy details. The system does not use a hosted LLM.

## 2. Supported-question evaluation

Golden questions evaluated: 16
Correct policy retrievals: 16
Incorrect results: 0
Accuracy: 100.00%

## 3. Out-of-scope evaluation

Total unsupported questions: 8
Correct refusals: 8
Incorrect answers: 0
Overall refusal rate: 100.00%

Near-domain refusal rate: 100.00% (4/4)
Far-domain refusal rate: 100.00% (4/4)

## 4. Threshold limitation

The dense similarity threshold was selected as 0.30 to retain all 16 golden questions. Earlier threshold-only testing rejected 4 of 8 OOS questions and accepted 4 near-domain OOS questions.

The final answer pipeline adds query expansion, cross-encoder ranking and a policy relevance safeguard. In the final evaluation, all 8 OOS questions were refused.

This result applies to the supplied evaluation set; it does not establish perfect OOS detection for real-world customer queries.

## 5. Grounding and limitations

- Answers reproduce the selected policy text.
- The system refuses when no sufficiently relevant policy is identified.
- Exact policy-ID questions are handled through direct lookup.
- Query aliases and the keyword safeguard are deterministic and require maintenance as customer vocabulary changes.
- The evaluation dataset is small and synthetic. Real customer language may produce different results.
- The allergy policy warning about possible cross-contact is retained in the answer.

## 6. Output files

- `reports/partD_golden_answer_evaluation.csv`
- `reports/partD_oos_evaluation.csv`
- `reports/partD_grounded_answer_evaluation.md`
