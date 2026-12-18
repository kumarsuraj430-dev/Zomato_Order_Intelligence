# Zomato Order Intelligence Platform

An end-to-end food-delivery analytics and machine-learning
prototype for delivery-time prediction, cancellation-risk
estimation and customer-support assistance.

## 1. Project overview

This project combines data science, machine learning,
customer intelligence, a support-assistant prototype,
API development, monitoring and responsible-AI practices.

The project uses a synthetic food-delivery dataset.
Its results demonstrate a working prototype and are not
evidence of production performance on real Zomato data.

## 2. Main capabilities

### Part A — Data preparation and analysis
- Data quality checks and cleaning.
- Exploratory data analysis.
- Statistical hypothesis testing.
- Train/test data preparation.

### Part B — Predictive modelling
- Delivery-time prediction.
- Cancellation-risk classification.
- Model comparison and threshold selection.
- Neural-network challenger.
- Model explainability analysis.

### Part C — Customer intelligence
- Customer segmentation using K-means.
- PCA-based analysis.
- Anomaly detection.
- Restaurant recommendation prototype.

### Part D — Customer-support assistant
- Support-ticket classification.
- Policy document retrieval and evaluation.
- Input, content and output guardrails.
- Out-of-scope question handling.
- Security and grounded-answer tests.

The current API support runtime uses explicit keyword/intent
routing to policy documents. It is a lightweight prototype,
not a production LLM-powered assistant.

### Part E — Deployment and responsible AI
- FastAPI prediction endpoints.
- API input validation and automated tests.
- Prediction logging.
- Drift monitoring using KS and PSI.
- City-level fairness assessment.
- Privacy audit.
- Human-oversight risk bands.
- Model cards and MLOps release gates.

## 3. Key model results

### Delivery-time model

Final model: Linear Regression pipeline.

| Metric | Held-out test result |
|---|---:|
| MAE | 3.5371 minutes |
| RMSE | 4.9223 minutes |
| R-squared | 0.8886 |

### Cancellation-risk model

Final model: Logistic Regression pipeline.

Selected threshold: 0.09, selected using training
out-of-fold predictions.

| Metric | Held-out test result |
|---|---:|
| Precision | 0.1996 |
| Recall | 0.6242 |
| PR-AUC | 0.3134 |
| Estimated cost per 1,000 orders | INR 5,424.33 |

The estimated business costs assume INR 120 per false negative
and INR 15 per false positive.

These results are from synthetic data and should not be
generalised to real customer populations.

## 4. Human-oversight policy

| Risk band | Probability | Suggested action |
|---|---|---|
| Low | Below 0.09 | No special action |
| Medium | 0.09 to below 0.50 | Proactive confirmation |
| High | 0.50 or above | Human review or call |

Model predictions are recommendations only.
The system must not automatically cancel an order based
solely on predicted cancellation risk.

## 5. API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API welcome |
| GET | `/health` | Health check |
| GET | `/info` | Model information |
| POST | `/predict/eta` | Delivery-time estimate |
| POST | `/predict/cancel-risk` | Cancellation probability |
| POST | `/support/ask` | Support-policy assistance |

## 6. Run locally

Use Python 3.11 in a suitable environment.

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the API from the project root:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Open the interactive API documentation at:

```text
http://127.0.0.1:8000/docs
```

The saved model artifacts and project data must be present.

## 7. Run automated API checks

From the project root:

```bash
python tests/api_checks.py
```

The completed Colab test run passed 12 checks, including
API endpoints, validation, support-assistant checks and
offline-versus-API prediction compatibility.

## 8. MLOps release gates

Run:

```bash
python mlops/pipeline_gates.py
```

The completed release-gate evaluation passed 15 checks.
A deliberate failure demonstration also confirmed that
an incorrect feature-count expectation blocks release.

## 9. Project structure

```text
Zomato_Order_Intelligence/
├── app/
├── data/
├── docs/
├── guardrails/
├── mlops/
├── models/
├── prompts/
├── reports/
├── scripts/
├── src/
├── tests/
├── logs/
├── Dockerfile
├── requirements.txt
└── README.md
```

## 10. Important documentation

- `docs/model_card_eta.md`
- `docs/model_card_cancellation.md`
- `docs/decisions.md`
- `docs/risk_register.md`
- `reports/partE_drift_monitoring.md`
- `reports/partE_responsible_ai.md`
- `reports/partE_privacy_audit.md`
- `reports/partE_human_oversight.md`

## 11. Limitations and responsible use

- The dataset is synthetic.
- Real-world validation is required before deployment.
- The support assistant is a rules/keyword-based prototype.
- Fairness measurements are limited by the available test sample.
- Drift indicators do not independently establish model failure.
- Docker image build has not yet been verified in the Colab environment.
- No production security or regulatory compliance certification is claimed.
- Human review must remain available for consequential decisions.

## 12. Reproducibility

Dependencies are pinned in `requirements.txt`.
The project includes saved model pipelines, test scripts,
release gates, evaluation reports and decision records.

Git history records the actual development commits.
