# Project Risk Register

| ID | Risk | Likelihood | Impact | Mitigation | Monitoring |
|---|---|---|---|---|---|
| R1 | Synthetic data does not represent real operations | High | High | Validate using representative real data before deployment | Compare real-world MAE, PR-AUC and cancellation rates |
| R2 | ETA predictions become inaccurate due to changing conditions | Medium | High | Monitor drift and evaluate on recent labelled data | MAE, RMSE, PSI and KS |
| R3 | Cancellation model generates false alarms | High | Medium | Use risk bands and human review; tune thresholds using training validation | Precision, false-positive rate and workload |
| R4 | Some cancellations are missed | Medium | High | Monitor recall and investigate false negatives | Recall and cancellation outcomes |
| R5 | City-level prediction disparities | Medium | High | Review city-level error and selection rates; investigate causes | Selection rate, TPR and FPR by city |
| R6 | Automatic action harms customers | Low | High | Prohibit automatic cancellation based only on model predictions | Human override and complaint review |
| R7 | Sensitive information enters logs | Medium | High | Avoid logging raw request bodies, customer questions and personal identifiers | Periodic log inspection |
| R8 | API receives invalid or unexpected inputs | Medium | Medium | Apply Pydantic validation and automated API tests | HTTP errors and validation test results |
| R9 | Model or dependency files are missing or incompatible | Medium | High | Pin dependencies and run release gates | Startup checks and release-gate results |
| R10 | Support assistant provides unsupported answers | Medium | High | Restrict answers to available policy information and refuse out-of-scope questions | Grounded-answer and refusal tests |

## Risk governance

- High-impact risks must be reviewed before deployment.
- Human review must remain available for consequential decisions.
- Significant drift requires investigation, not automatic retraining.
- Security, privacy and model performance must be reassessed periodically.
- This register describes prototype risks and does not constitute
  a formal production security or compliance certification.
