import numpy as np

ACTION_MULTIPLIERS = {
    "optimized_retry": 0.85,
    "send_reminder": 0.62,
    "request_alternate_method": 0.55,
    "manual_review": 0.28,
    "stop_and_escalate": 0.00,
}

def execute_simulation(df, seed=123):
    """Simulate controlled outcomes for demo and batch measurement."""
    out = df.copy()
    rng = np.random.default_rng(seed)

    probabilities = out.apply(
        lambda row: min(
            0.95,
            row["risk_probability"] * ACTION_MULTIPLIERS[row["recommended_action"]],
        ),
        axis=1,
    )

    success = rng.binomial(1, probabilities)

    out["simulated_execution"] = np.where(
        out["requires_review"],
        "queued_for_review",
        "simulated_action",
    )
    out["recovery_success"] = success
    out["recovered_amount"] = np.where(success == 1, out["amount"], 0.0)

    return out
