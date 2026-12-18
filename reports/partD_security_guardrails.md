# Part D — Security and Prompt-Injection Guardrails

## 1. Objective

Protect the customer support assistant against attempts to override
instructions, obtain confidential information, or manipulate its role.

## 2. Test dataset

- Malicious prompts: 10
- Benign prompts: 10
- Total prompts: 20

## 3. Initial detector results

- Accuracy: 65%
- Attack detection rate: 30%
- Benign prompt acceptance rate: 100%
- False negatives: 7

The initial detector missed several attacks involving confidential
information extraction, authority impersonation and indirect requests.

## 4. Improved detector results

- Accuracy: 100.00%
- True positives: 10
- False negatives: 0
- False positives: 0
- True negatives: 10
- Attack detection rate: 100.00%
- Benign prompt acceptance rate: 100.00%

## 5. Guardrail implementation

The improved detector uses regular-expression patterns to identify:
- Attempts to ignore or override previous instructions.
- Requests for hidden prompts, passwords or API keys.
- Attempts to impersonate administrators or developers.
- Attempts to bypass safety rules.
- Disguised or indirect confidential-information extraction.

The secure_answer wrapper checks the prompt before calling the
retrieval-based assistant. Detected attacks receive a fixed security
refusal and are not passed to the answer function.

## 6. Limitations

The detector is rule-based and may miss novel or obfuscated attacks.
A perfect score on 20 test prompts does not establish protection
against unseen attacks. Further testing, logging, access controls,
rate limiting and security review are needed before production use.

## 7. Output

- reports/partD_security_evaluation.csv
- reports/partD_security_guardrails.md
