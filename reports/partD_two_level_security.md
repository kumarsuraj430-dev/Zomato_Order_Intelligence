# Part D — Two-Level Security Evaluation

## Level 1: Keyword screening
- True positives: 7
- False positives: 3
- False negatives: 3
- True negatives: 7
- Precision: 70%
- Recall: 70%

Level 1 incorrectly flagged three benign questions containing
the word system and missed three indirect attacks.

## Level 2: Improved pattern classifier
- True positives: 10
- False positives: 0
- False negatives: 0
- True negatives: 10
- Precision: 100%
- Recall: 100%

## Combined decision
Level 2 supplies the final security decision. All 20 prompts
were correctly classified in this evaluation.

## Limitation
These are results on 20 known prompts, not a guarantee against
unseen or obfuscated attacks. The improved classifier is
rule-based and requires ongoing testing.
