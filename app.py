import streamlit as st
import pandas as pd
import plotly.express as px

from src.data_generator import generate_transactions
from src.model import train_risk_model
from src.agent import analyze_and_recommend
from src.simulation import execute_simulation

st.set_page_config(
    page_title="RecoverAI | Revenue Recovery Agent",
    page_icon="💸",
    layout="wide",
)

@st.cache_data
def load_data(n, seed):
    return generate_transactions(n=n, seed=seed)

@st.cache_resource
def build_model(df):
    return train_risk_model(df)

st.title("💸 RecoverAI")
st.subheader("Autonomous AI Agent for Detecting and Recovering Revenue at Risk")
st.caption("Track 3 — AI Revenue Recovery | Prototype using synthetic data and simulated recovery execution")

with st.sidebar:
    st.header("Simulation Controls")
    transaction_count = st.slider(
        "Failed transactions to analyze", 500, 10000, 3000, 500
    )
    seed = st.number_input("Dataset seed", min_value=1, value=42, step=1)

    st.divider()
    st.subheader("Agent Guardrails")
    st.write("• Fraud signals → human review")
    st.write("• 3+ retries → stop and escalate")
    st.write("• Low confidence → human review")
    st.write("• Every decision → audit trail")

df = load_data(transaction_count, int(seed))
model, feature_cols, metrics = build_model(df)
scored = analyze_and_recommend(df, model, feature_cols)
results = execute_simulation(scored)

revenue_at_risk = results["amount"].sum()
recovered = results["recovered_amount"].sum()
recovery_rate = recovered / revenue_at_risk * 100 if revenue_at_risk else 0
auto_actions = int((~results["requires_review"]).sum())

m1, m2, m3, m4 = st.columns(4)
m1.metric("Revenue at Risk", f"₹{revenue_at_risk:,.0f}")
m2.metric("Simulated Recovery", f"₹{recovered:,.0f}")
m3.metric("Recovery Rate", f"{recovery_rate:.1f}%")
m4.metric("Safe Automated Cases", f"{auto_actions:,}")

dashboard, agent, audit, evaluation, about = st.tabs([
    "📊 Dashboard",
    "🤖 Recovery Agent",
    "🧾 Audit Trail",
    "🧪 Model Evaluation",
    "ℹ️ How It Works",
])

with dashboard:
    left, right = st.columns(2)

    with left:
        reason_summary = (
            results.groupby("failure_reason", as_index=False)["amount"]
            .sum()
            .sort_values("amount", ascending=False)
        )
        fig = px.bar(
            reason_summary,
            x="failure_reason",
            y="amount",
            title="Revenue at Risk by Failure Reason",
            labels={"amount": "Amount (₹)", "failure_reason": "Failure Reason"},
        )
        st.plotly_chart(fig, use_container_width=True)

    with right:
        action_summary = (
            results.groupby("recommended_action", as_index=False)["amount"]
            .sum()
            .sort_values("amount", ascending=False)
        )
        fig = px.pie(
            action_summary,
            names="recommended_action",
            values="amount",
            title="Agent Recovery Strategy Distribution",
        )
        st.plotly_chart(fig, use_container_width=True)

    trend = (
        results.groupby("day", as_index=False)
        .agg(
            revenue_at_risk=("amount", "sum"),
            recovered=("recovered_amount", "sum"),
        )
    )
    fig = px.line(
        trend,
        x="day",
        y=["revenue_at_risk", "recovered"],
        title="Revenue at Risk vs Simulated Recovery",
        labels={"value": "Amount (₹)", "variable": "Metric"},
    )
    st.plotly_chart(fig, use_container_width=True)

    success_by_action = (
        results.groupby("recommended_action", as_index=False)
        .agg(
            transactions=("transaction_id", "count"),
            recovered_amount=("recovered_amount", "sum"),
        )
    )
    st.dataframe(success_by_action, use_container_width=True)

with agent:
    st.markdown("### Explainable Agent Decisions")
    st.write(
        "The model estimates recoverability. The policy layer then decides whether an "
        "action is safe and appropriate. Safety rules override the model when needed."
    )

    filter_action = st.multiselect(
        "Filter by recommended action",
        sorted(results["recommended_action"].unique()),
        default=sorted(results["recommended_action"].unique()),
    )

    view = results[results["recommended_action"].isin(filter_action)].copy()
    columns = [
        "transaction_id", "amount", "failure_reason", "customer_segment",
        "retry_count", "risk_probability", "confidence_band",
        "recommended_action", "decision_reason", "requires_review",
        "recovered_amount",
    ]
    st.dataframe(
        view[columns].sort_values("risk_probability", ascending=False),
        use_container_width=True,
        height=520,
    )

with audit:
    st.markdown("### Auditable Recovery Workflow")
    audit_columns = [
        "transaction_id", "failure_reason", "risk_probability",
        "confidence_band", "recommended_action", "decision_reason",
        "requires_review", "simulated_execution", "recovery_success",
        "recovered_amount",
    ]
    audit = results[audit_columns].copy()
    st.dataframe(audit, use_container_width=True, height=520)

    st.download_button(
        "⬇️ Download Audit Trail CSV",
        audit.to_csv(index=False).encode("utf-8"),
        file_name="recoverai_audit_trail.csv",
        mime="text/csv",
    )

with evaluation:
    st.markdown("### Held-out Test Evaluation")
    e1, e2, e3, e4 = st.columns(4)
    e1.metric("Precision", metrics["precision"])
    e2.metric("Recall", metrics["recall"])
    e3.metric("F1 Score", metrics["f1_score"])
    e4.metric("ROC-AUC", metrics["roc_auc"])

    st.caption(
        f"Evaluation used {metrics['test_samples']:,} held-out synthetic samples. "
        "Production performance would require validation on properly governed real-world data."
    )

    confidence = (
        results.groupby("confidence_band", as_index=False)
        .agg(
            transactions=("transaction_id", "count"),
            amount=("amount", "sum"),
            recovered=("recovered_amount", "sum"),
        )
    )
    st.dataframe(confidence, use_container_width=True)

with about:
    st.markdown("### End-to-End Workflow")
    st.code(
        "Failed Transaction\n"
        "      ↓\n"
        "Feature & Failure Analysis\n"
        "      ↓\n"
        "ML Recoverability Score\n"
        "      ↓\n"
        "Policy-Aware Recovery Agent\n"
        "      ↓\n"
        "Retry / Reminder / Alternate Method / Review / Stop\n"
        "      ↓\n"
        "Simulated Outcome + Audit Trail\n"
        "      ↓\n"
        "Revenue Recovery Metrics"
    )

    st.markdown("### Why the agent is controlled")
    st.write(
        "RecoverAI does not allow a model score alone to trigger every action. "
        "Fraud signals, retry limits and low-confidence cases are routed through "
        "guardrails. This separation between prediction and action is intended to "
        "make the prototype easier to inspect and safer to extend."
    )

st.divider()
st.caption(
    "Prototype disclaimer: this application uses synthetic data and simulated outcomes. "
    "It does not process real payments or claim actual monetary recovery."
)
