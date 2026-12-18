
from contextlib import asynccontextmanager
from pathlib import Path
import json
import joblib
import pandas as pd

from fastapi import FastAPI, Request
from pydantic import BaseModel, Field
from typing import Literal
from datetime import datetime, timezone
import time

from app.support_assistant import process_message
from app.rag_runtime import answer_question


BASE_DIR = Path(__file__).resolve().parent.parent


# -----------------------------
# API input validation
# -----------------------------

class OrderInput(BaseModel):

    restaurant_id: int
    order_ts: datetime

    distance_km: float = Field(ge=0)
    prep_time_min: float = Field(ge=0)
    rider_load: int = Field(ge=0)

    city: str
    weather: Literal["clear", "rain", "heavy_rain"]

    items: int = Field(ge=1)
    order_value_inr: float = Field(gt=0)

    payment_mode: str
    promo_used: int = Field(ge=0, le=1)


class SupportInput(BaseModel):
    question: str = Field(min_length=3, max_length=1000)


# -----------------------------
# Load models at startup
# -----------------------------

@asynccontextmanager
async def lifespan(app: FastAPI):

    app.state.eta_pipeline = joblib.load(
        BASE_DIR / "models" / "eta_pipeline.joblib"
    )

    app.state.cancel_pipeline = joblib.load(
        BASE_DIR / "models" / "cancel_pipeline.joblib"
    )

    with open(
        BASE_DIR / "models" / "cancel_threshold.json",
        "r"
    ) as f:
        threshold_data = json.load(f)

    app.state.cancel_threshold = float(
        threshold_data["threshold"]
    )

    yield


app = FastAPI(
    title="Zomato Order Intelligence API",
    version="1.0.0",
    lifespan=lifespan
)


# -----------------------------
# Privacy-safe prediction logging
# -----------------------------

def write_prediction_log(
    endpoint,
    prediction,
    confidence,
    start_time,
    model_version="1.0",
    extra=None
):
    log_dir = BASE_DIR / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)

    latency_ms = (time.perf_counter() - start_time) * 1000

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "endpoint": endpoint,
        "model_version": model_version,
        "prediction": prediction,
        "confidence": confidence,
        "latency_ms": round(latency_ms, 3)
    }

    if extra:
        record.update(extra)

    log_path = log_dir / "predictions.jsonl"

    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")



# -----------------------------
# Prepare model inputs
# -----------------------------

def prepare_inputs(order: OrderInput):

    data = order.model_dump()

    data["is_value_outlier"] = int(
        data["order_value_inr"] > 2059
    )

    eta_columns = [
        "restaurant_id", "order_ts", "distance_km",
        "prep_time_min", "rider_load", "city",
        "weather", "items", "order_value_inr",
        "payment_mode", "promo_used",
        "is_value_outlier"
    ]

    eta_data = pd.DataFrame([data])[eta_columns]

    cancel_data = data.copy()

    cancel_data.update({
        "order_id": "API_PLACEHOLDER",
        "customer_id": "API_PLACEHOLDER",
        "delivery_time_min": 0,
        "cancelled": 0,
        "refund_issued": 0
    })

    cancel_columns = [
        "order_id", "customer_id", "restaurant_id",
        "order_ts", "city", "items", "order_value_inr",
        "distance_km", "prep_time_min", "rider_load",
        "weather", "payment_mode", "promo_used",
        "delivery_time_min", "cancelled",
        "refund_issued", "is_value_outlier"
    ]

    cancel_data = pd.DataFrame([cancel_data])[cancel_columns]

    return eta_data, cancel_data


# -----------------------------
# Basic endpoints
# -----------------------------

@app.get("/")
def home():
    return {
        "message": "Welcome to Zomato Order Intelligence API",
        "version": "1.0.0"
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/info")
def info(request: Request):

    return {
        "eta_model": {
            "name": type(
                request.app.state.eta_pipeline.named_steps["model"]
            ).__name__,
            "version": "1.0",
            "input_features": request.app.state.eta_pipeline.feature_names_in_.tolist()
        },
        "cancellation_model": {
            "name": type(
                request.app.state.cancel_pipeline.named_steps["model"]
            ).__name__,
            "version": "1.0",
            "input_features": request.app.state.cancel_pipeline.feature_names_in_.tolist()
        }
    }


# -----------------------------
# ETA prediction
# -----------------------------

@app.post("/predict/eta")
def predict_eta(order: OrderInput, request: Request):

    start_time = time.perf_counter()

    eta_data, _ = prepare_inputs(order)

    prediction = request.app.state.eta_pipeline.predict(
        eta_data
    )[0]

    write_prediction_log(
        endpoint="/predict/eta",
        prediction=float(prediction),
        confidence=None,
        start_time=start_time
    )

    return {
        "eta_minutes": float(prediction),
        "model_version": "1.0"
    }


# -----------------------------
# Cancellation-risk prediction
# -----------------------------

@app.post("/predict/cancel-risk")
def predict_cancel_risk(order: OrderInput, request: Request):

    start_time = time.perf_counter()

    _, cancel_data = prepare_inputs(order)

    probability = request.app.state.cancel_pipeline.predict_proba(
        cancel_data
    )[0, 1]

    threshold = request.app.state.cancel_threshold

    write_prediction_log(
        endpoint="/predict/cancel-risk",
        prediction=float(probability),
        confidence=float(probability),
        start_time=start_time,
        extra={"cancel_flag": int(probability >= threshold)}
    )

    return {
        "cancel_probability": float(probability),
        "cancel_flag": int(probability >= threshold),
        "threshold": threshold,
        "model_version": "1.0"
    }


# -----------------------------
# Customer-support assistant
# -----------------------------

@app.post("/support/ask")
def support_ask(data: SupportInput):

    start_time = time.perf_counter()

    retrieval_result = {}

    def grounded_answer(question):

        result = answer_question(question)
        retrieval_result.update(result)

        return result["answer"]

    result = process_message(
        data.question,
        grounded_answer
    )

    status = result["status"]

    refused = status in [
        "blocked", "refused", "block", "support", "error"
    ]

    sources = retrieval_result.get("sources", [])

    if refused:
        sources = []

    write_prediction_log(
        endpoint="/support/ask",
        prediction=result["category"],
        confidence=None,
        start_time=start_time,
        model_version="support-rules-1.0",
        extra={"refused": refused}
    )

    return {
        "answer": result["response"],
        "refused": refused,
        "sources": sources,
        "category": result["category"],
        "guardrail_decisions": {
            "input_security": (
                "blocked" if status == "blocked" else "passed"
            ),
            "content_moderation": status,
            "output_privacy": (
                "not_applied"
                if status == "error"
                else "applied"
            )
        }
    }
