## Retrieval Failure Analysis

### Case 1: Delivery Partner Not Answering Calls

Question: The delivery partner is not picking up calls.

Expected policy: ZPOL-DL-02.

Policy wording: If the rider cannot be reached for 10 minutes,
support re-assigns the order to a new rider and informs the customer.

Observed ranks:
- Dense: 5
- BM25: Not in top 10
- Hybrid RRF: 10
- Cross-Encoder: 6

Likely cause:
Vocabulary mismatch. The question uses "delivery partner" and
"not picking up calls", while the policy uses "rider" and
"cannot be reached".

Proposed improvement:
Add a domain synonym dictionary:
delivery partner = rider;
not answering = unreachable;
not picking up calls = cannot be contacted.

### Case 2: Spoiled Food Complaint Deadline

Question: The dal was spoiled, until when can I complain?

Expected policy: ZPOL-QL-01.

Policy wording: Food quality complaints must be raised within
2 hours of delivery with a written description of the problem.

Observed ranks:
- Dense: 1
- BM25: Not in top 10
- Hybrid RRF: 8
- Cross-Encoder: 1

Likely cause:
Keyword mismatch. The question uses "spoiled" and "complain",
while the policy uses "food quality complaints" and "problem".

Proposed improvement:
Add aliases:
spoiled = food quality issue;
complain = raise a complaint.

### Overall Finding

Dense retrieval and cross-encoder reranking handle semantic
similarity better in these examples. BM25 is useful for exact
keywords and policy identifiers. Hybrid retrieval combines
both methods but does not guarantee improvement for every query.

A query-rewriting or domain-synonym layer could improve retrieval.
