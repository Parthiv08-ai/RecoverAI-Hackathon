import numpy as np
import pandas as pd

FAILURE_REASONS = [
    "bank_timeout",
    "insufficient_funds",
    "user_abandoned",
    "network_error",
    "expired_card",
    "fraud_review",
]

def generate_transactions(n=3000, seed=42):
    """Create a reproducible synthetic failed-payment dataset."""
    rng = np.random.default_rng(seed)

    reason = rng.choice(
        FAILURE_REASONS, n,
        p=[0.18, 0.22, 0.28, 0.15, 0.10, 0.07]
    )
    segment = rng.choice(
        ["new", "regular", "high_value"], n,
        p=[0.35, 0.50, 0.15]
    )

    amount = np.round(rng.lognormal(mean=7.1, sigma=0.65, size=n), 2)
    retry_count = rng.integers(0, 5, n)
    days_since_failure = rng.integers(0, 8, n)
    hour = rng.integers(0, 24, n)
    prior_success_rate = rng.uniform(0.25, 0.99, n)

    # Synthetic latent recoverability process.
    base = np.where(np.isin(reason, ["bank_timeout", "network_error"]), 0.62, 0.35)
    base += np.where(segment == "high_value", 0.12, 0.0)
    base += np.where(prior_success_rate > 0.75, 0.10, 0.0)
    base -= retry_count * 0.07
    base -= np.where(reason == "fraud_review", 0.35, 0.0)
    base -= np.where(days_since_failure > 5, 0.08, 0.0)

    recoverability = np.clip(base + rng.normal(0, 0.08, n), 0.02, 0.95)
    recoverable = rng.binomial(1, recoverability)

    return pd.DataFrame({
        "transaction_id": [f"TXN-{100000 + i}" for i in range(n)],
        "amount": amount,
        "failure_reason": reason,
        "customer_segment": segment,
        "retry_count": retry_count,
        "days_since_failure": days_since_failure,
        "hour": hour,
        "prior_success_rate": prior_success_rate.round(3),
        "recoverable": recoverable,
        "day": pd.Timestamp("2026-01-01") +
               pd.to_timedelta(rng.integers(0, 30, n), unit="D"),
    })
