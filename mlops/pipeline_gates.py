
from pathlib import Path
import json
import sys
import numpy as np
import pandas as pd
import joblib

# Make the project root available to Python
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

# Load the custom feature-engineering module before loading pipelines
import src.features

from sklearn.metrics import mean_squared_error, average_precision_score


# --------------------------------------------------
# 1. SETTINGS
# --------------------------------------------------

EXPECTED_ETA_FEATURES = 34
EXPECTED_CANCEL_FEATURES = 16
MINORITY_CLASS_LIMIT = 0.05
MIN_ETA_IMPROVEMENT = 0.30


# --------------------------------------------------
# 2. LOAD DATA AND MODELS
# --------------------------------------------------

train = pd.read_csv(ROOT / "data/train.csv")
test = pd.read_csv(ROOT / "data/test.csv")

eta_pipeline = joblib.load(ROOT / "models/eta_pipeline.joblib")
cancel_pipeline = joblib.load(ROOT / "models/cancel_pipeline.joblib")

with open(ROOT / "models/cancel_threshold.json") as f:
    threshold = json.load(f)["threshold"]


# --------------------------------------------------
# 3. RELEASE GATE REPORTING
# --------------------------------------------------

results = []

def check(name, condition, detail):
    status = bool(condition)
    results.append(status)

    label = "PASS" if status else "FAIL"
    print(f"{label} | {name}: {detail}")


print("=" * 65)
print("MODEL RELEASE GATE REPORT")
print("=" * 65)


# --------------------------------------------------
# 4. DATA QUALITY CHECKS
# --------------------------------------------------

check(
    "Training data available",
    len(train) > 0,
    f"{len(train)} training rows"
)

check(
    "Testing data available",
    len(test) > 0,
    f"{len(test)} testing rows"
)


# --------------------------------------------------
# 5. TARGET QUALITY
# --------------------------------------------------

y_cancel_train = train["cancelled"]

binary_target = set(y_cancel_train.dropna().unique()).issubset({0, 1})

check(
    "Binary cancellation target",
    binary_target,
    f"Values found: {sorted(y_cancel_train.dropna().unique())}"
)

minority_share = y_cancel_train.value_counts(normalize=True).min()

check(
    "Minimum minority class share",
    minority_share >= MINORITY_CLASS_LIMIT,
    f"{minority_share:.2%}; minimum required {MINORITY_CLASS_LIMIT:.0%}"
)


# --------------------------------------------------
# 6. FEATURE QUALITY AFTER PREPROCESSING
# --------------------------------------------------

eta_columns = list(eta_pipeline.feature_names_in_)
cancel_columns = list(cancel_pipeline.feature_names_in_)

X_eta_train = train[eta_columns]
X_eta_test = test[eta_columns]

X_cancel_train = train[cancel_columns]
X_cancel_test = test[cancel_columns]

# Run feature engineering and preprocessing.
eta_transformed = eta_pipeline[:-1].transform(X_eta_train)
cancel_transformed = cancel_pipeline[:-1].transform(X_cancel_train)

eta_array = np.asarray(eta_transformed, dtype=float)
cancel_array = np.asarray(cancel_transformed, dtype=float)

check(
    "ETA missing values after preprocessing",
    np.isfinite(eta_array).all(),
    "All ETA transformed values are finite"
)

check(
    "Cancellation missing values after preprocessing",
    np.isfinite(cancel_array).all(),
    "All cancellation transformed values are finite"
)

check(
    "ETA expected feature count",
    eta_array.shape[1] == EXPECTED_ETA_FEATURES,
    f"Found {eta_array.shape[1]}; expected {EXPECTED_ETA_FEATURES}"
)

check(
    "Cancellation expected feature count",
    cancel_array.shape[1] == EXPECTED_CANCEL_FEATURES,
    f"Found {cancel_array.shape[1]}; expected {EXPECTED_CANCEL_FEATURES}"
)

eta_constant_count = int((np.var(eta_array, axis=0) == 0).sum())
cancel_constant_count = int((np.var(cancel_array, axis=0) == 0).sum())

check(
    "ETA no constant features",
    eta_constant_count == 0,
    f"Constant features: {eta_constant_count}"
)

check(
    "Cancellation no constant features",
    cancel_constant_count == 0,
    f"Constant features: {cancel_constant_count}"
)


# --------------------------------------------------
# 7. ETA MODEL QUALITY
# --------------------------------------------------

y_eta_train = train["delivery_time_min"]
y_eta_test = test["delivery_time_min"]

eta_predictions = eta_pipeline.predict(X_eta_test)

eta_rmse = np.sqrt(
    mean_squared_error(y_eta_test, eta_predictions)
)

baseline_prediction = np.full(
    len(y_eta_test),
    y_eta_train.mean()
)

baseline_rmse = np.sqrt(
    mean_squared_error(y_eta_test, baseline_prediction)
)

eta_improvement = 1 - (eta_rmse / baseline_rmse)

check(
    "ETA RMSE improvement",
    eta_improvement >= MIN_ETA_IMPROVEMENT,
    f"Improvement {eta_improvement:.2%}; required {MIN_ETA_IMPROVEMENT:.0%}"
)

check(
    "ETA predictions positive",
    np.isfinite(eta_predictions).all() and (eta_predictions > 0).all(),
    f"Minimum predicted ETA: {eta_predictions.min():.2f}"
)


# --------------------------------------------------
# 8. CANCELLATION MODEL QUALITY
# --------------------------------------------------

y_cancel_test = test["cancelled"]

cancel_probabilities = cancel_pipeline.predict_proba(
    X_cancel_test
)[:, 1]

cancel_pr_auc = average_precision_score(
    y_cancel_test,
    cancel_probabilities
)

test_positive_rate = y_cancel_test.mean()

check(
    "Cancellation PR-AUC",
    cancel_pr_auc >= 2 * test_positive_rate,
    f"PR-AUC {cancel_pr_auc:.4f}; required {2 * test_positive_rate:.4f}"
)

check(
    "Cancellation probabilities valid",
    np.isfinite(cancel_probabilities).all()
    and (cancel_probabilities >= 0).all()
    and (cancel_probabilities <= 1).all(),
    "All probabilities are between 0 and 1"
)

cancel_labels = (cancel_probabilities >= threshold).astype(int)

check(
    "Cancellation labels binary",
    set(np.unique(cancel_labels)).issubset({0, 1}),
    f"Labels found: {sorted(np.unique(cancel_labels))}"
)


# --------------------------------------------------
# 9. FINAL RESULT
# --------------------------------------------------

print("\n" + "=" * 65)

passed = sum(results)
total = len(results)

print(f"RELEASE GATES PASSED: {passed}/{total}")

if all(results):
    print("FINAL STATUS: ALL RELEASE GATES PASSED")
    print("Models are eligible for the next release review.")
else:
    print("FINAL STATUS: RELEASE BLOCKED")
    print("Please investigate the failed checks.")

print("=" * 65)

if not all(results):
    raise SystemExit(1)
