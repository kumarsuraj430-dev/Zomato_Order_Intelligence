
# Part A — Data Cleaning Audit

| Stage | Rows | Missing cells in four columns |
|---|---:|---:|
| Raw data | 12400 | 1245 |
| Step 1: Remove exact duplicates | 12000 | 1200 |
| Step 2: Standardise text values | 12000 | 1440 |
| Step 3: Convert data types | 12000 | 1440 |
| Step 4: Remove invalid orders | 11960 | 1437 |

## Cleaning steps

1. Removed exact duplicate rows, keeping the first occurrence.
2. Standardised city and weather values, including mapping Bangalore to Bengaluru and converting the text NA to missing.
3. Converted order values to numeric format and parsed mixed timestamp formats.
4. Removed zero-item orders and orders with negative distances. Rows with missing distances were preserved.

## Final validation

- Final cleaned rows: 11,960
- Duplicate rows: 0
- Zero-item orders: 0
- Negative distances: 0
- Missing values in the four specified columns: 1,437
- All timestamps successfully parsed.
