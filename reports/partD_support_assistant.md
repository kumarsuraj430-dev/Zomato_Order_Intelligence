# Part D — Customer Support Assistant

## Project objective
Build a policy-grounded customer-support assistant for food-delivery
questions using ticket classification, semantic retrieval, hybrid
retrieval, answer grounding and safety guardrails.

## 1. Ticket classification
- Dataset: 600 synthetic support tickets.
- Categories: six support categories.
- A deterministic local classifier was evaluated.
- The held-out evaluation achieved 100% accuracy on the synthetic
  evaluation sample.
- This result should not be interpreted as real-world LLM performance.

## 2. Policy retrieval
- Policy documents: 18.
- Embedding model: all-MiniLM-L6-v2.
- Retrieval methods: dense, BM25, reciprocal-rank fusion and Cross-Encoder.
- Cross-Encoder Hit@3: 87.5%.
- Cross-Encoder MRR: approximately 0.8620.

## 3. Grounded answers
- Golden questions: 16.
- Correct final policy answers: 16.
- Golden-set accuracy: 100%.
- Out-of-scope questions: 8.
- Correct refusals: 8.

## 4. Security and guardrails
Implemented and evaluated:
- Prompt-injection screening.
- Harmful-content handling.
- Personal-data masking.
- External-link filtering.
- Relevance and threshold checks.

These are prototype-level rule-based safeguards, not production-grade
security or moderation systems.

## 5. Judge evaluation
Five dimensions were evaluated: accuracy, groundedness, relevance,
tone and safety.

Eight answers were reviewed by a human and compared with a
deterministic rule-based judge:
- Mean Absolute Difference: 0.00.
- Scores within one point: 100%.

The small sample and heuristic judge limit the strength of this result.

## 6. Limitations
- Synthetic tickets and policy documents.
- Small golden evaluation set.
- Rule-based classification and judging.
- Prototype-level security checks.
- No production deployment or live customer integration.

## Conclusion
The prototype demonstrates a complete workflow for classifying
support tickets, retrieving relevant policies, producing grounded
answers, refusing tested out-of-scope questions and applying
basic security controls.
