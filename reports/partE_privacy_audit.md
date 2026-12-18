# Part E — Privacy and Data Protection Audit

## Scope

This audit covers all CSV and JSON files found in the project's
data/ directory. Each column or JSON key is classified separately
for every file in which it appears.

## Classification principles

- Pseudonymous identifiers: Can link records, even without names.
- Quasi-identifiers: May contribute to re-identification when combined.
- Free text: May contain personal or sensitive details.
- Operational attributes: Needed for approved analytics and modelling.
- Non-identifying metadata: Describes categories or business entities.

## Privacy classification summary

| Classification | Number of fields |
|---|---:|
| Operational / non-identifying attribute | 58 |
| Quasi-identifier | 13 |
| Operational categorical attribute | 12 |
| Pseudonymous transaction identifier | 8 |
| Pseudonymous personal identifier | 8 |
| Business identifier | 8 |
| Non-identifying business attribute | 4 |
| Free text — potentially sensitive | 4 |
| Document identifier | 2 |
| Behavioural attribute | 2 |
| Non-identifying metadata | 2 |
| Quasi-identifier / financial behaviour | 1 |
| Quasi-identifier / behavioural attribute | 1 |
| Non-identifying operational attribute | 1 |

## Field-level audit

The complete file-by-file classification is available in
`partE_privacy_audit.csv`.

## Recommended protection measures

1. Restrict access to customer, user, order and ticket identifiers.
2. Remove or replace identifiers before external analytics sharing.
3. Review free-text questions and support tickets for personal details.
4. Share aggregated customer statistics wherever individual-level
   records are not required.
5. Limit access to financial and behavioural customer attributes.
6. Avoid publishing precise timestamps together with linkable IDs.
7. Retain only fields required for the stated project purpose.
8. Review data retention and deletion requirements periodically.

## Important limitations

- Pseudonymous identifiers are not fully anonymous.
- This is a field-level classification, not a legal compliance certification.
- The files are synthetic project datasets; classifications describe
  the potential risk if equivalent real-world data were used.
- Free-text content requires separate content inspection before sharing.
- Access restrictions and deletion controls must be implemented
  in the actual storage and deployment environment.

## Conclusion

The audit identifies linkable identifiers, quasi-identifiers,
behavioural attributes and free-text fields that require additional
protection. Data minimisation, restricted access and aggregation
should be applied before external sharing or production use.
