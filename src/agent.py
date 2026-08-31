def analyze_and_recommend(df, model, feature_cols):
    """
    Policy-aware agent.
    ML estimates recoverability; rules determine whether and how an action is allowed.
    """
    out = df.copy()
    out["risk_probability"] = model.predict_proba(out[feature_cols])[:, 1].round(3)

    actions = []
    reasons = []
    requires_review = []
    confidence_band = []

    for _, row in out.iterrows():
        probability = row["risk_probability"]

        if probability >= 0.70:
            confidence_band.append("high")
        elif probability >= 0.50:
            confidence_band.append("medium")
        else:
            confidence_band.append("low")

        # Safety and stopping rules have priority over the ML score.
        if row["failure_reason"] == "fraud_review":
            actions.append("manual_review")
            reasons.append("Fraud or compliance signal detected; human review is mandatory.")
            requires_review.append(True)

        elif row["retry_count"] >= 3:
            actions.append("stop_and_escalate")
            reasons.append("Retry limit reached; automatic retries are stopped to prevent repeated charges.")
            requires_review.append(True)

        elif probability >= 0.70 and row["failure_reason"] in ["bank_timeout", "network_error"]:
            actions.append("optimized_retry")
            reasons.append("High recoverability score and transient technical failure pattern.")
            requires_review.append(False)

        elif probability >= 0.55 and row["failure_reason"] == "user_abandoned":
            actions.append("send_reminder")
            reasons.append("Likely recoverable abandoned checkout; controlled follow-up recommended.")
            requires_review.append(False)

        elif probability >= 0.50 and row["failure_reason"] in ["expired_card", "insufficient_funds"]:
            actions.append("request_alternate_method")
            reasons.append("Customer action may be required; suggest an alternate or updated payment method.")
            requires_review.append(False)

        else:
            actions.append("manual_review")
            reasons.append("Recovery confidence is insufficient for an automated action.")
            requires_review.append(True)

    out["confidence_band"] = confidence_band
    out["recommended_action"] = actions
    out["decision_reason"] = reasons
    out["requires_review"] = requires_review
    out["at_risk"] = 1
    return out
