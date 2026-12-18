# Output Privacy Guard Evaluation

## Implementation

Module: `guardrails/output_guard.py`

The guard performs three operations:
1. Masks email addresses.
2. Masks ten-digit mobile numbers.
3. Masks sixteen-digit card-like numbers.
4. Removes links outside the configured allow-list.

## Test results

- Responses tested: 8
- Email masking: PASS
- Mobile number masking: PASS
- Card-like number masking: PASS
- Unapproved link removal: PASS
- Approved Zomato links retained: PASS

All privacy guard assertions passed.

## Limitation

This is a regex-based demonstration. It may miss unusual personal-data formats
and should not be considered a complete production data-loss-prevention system.
