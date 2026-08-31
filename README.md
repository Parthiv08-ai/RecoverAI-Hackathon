# RecoverAI — Autonomous AI Revenue Recovery Agent

> **Razorpay AI Builder Internship 2026 | Track 3: AI Revenue Recovery**

RecoverAI is an AI-assisted revenue recovery prototype that detects failed or abandoned transactions, estimates their recoverability, selects a safe recovery strategy, applies stopping rules, simulates controlled execution, and records an audit trail.

## Problem

Merchants can lose revenue because of:
- temporary bank or network failures
- insufficient funds
- abandoned checkouts
- expired payment instruments
- repeated failed subscription or invoice payments

A one-size-fits-all retry strategy can waste money, annoy customers, and create compliance risks. RecoverAI prioritizes cases with higher recovery potential and recommends a controlled next action.

## Solution

```text
Transaction Event
      |
      v
Feature & Failure Analysis
      |
      v
ML Recoverability Score
      |
      v
Policy-Aware Recovery Agent
      |
      +--> Optimized Retry
      +--> Customer Reminder
      +--> Alternate Payment Method
      +--> Human Review
      +--> Stop & Escalate
      |
      v
Simulated Outcome + Audit Trail
      |
      v
Merchant Dashboard & Metrics
```

## Core Features

- Synthetic but realistic transaction and failure-event generation
- Machine-learning recoverability scoring
- Held-out evaluation: Precision, Recall, F1 and ROC-AUC
- Policy-aware decision agent
- Explicit retry stopping rules
- Human review for fraud/compliance signals
- Explainable decision reasons
- Deterministic simulation for reproducible demos
- Recovery amount and recovery-rate metrics
- Audit trail with downloadable CSV
- Interactive Streamlit dashboard

## Architecture

### Layer 1 — Data
Generates transaction records containing amount, failure reason, customer segment, retry count, failure age and historical success behavior.

### Layer 2 — ML
A preprocessing pipeline and Random Forest classifier estimate the probability that a transaction can be recovered.

### Layer 3 — Agent
The recovery agent combines the ML score with business and safety rules. The ML model does **not** directly execute actions.

### Layer 4 — Controls
Examples:
- Fraud-review cases always require human review.
- Retry count >= 3 stops automatic retrying.
- Low-confidence cases are escalated instead of automatically acted upon.
- Every recommendation stores a human-readable reason.

### Layer 5 — Measurement
The simulator records the chosen strategy, simulated outcome and recovered amount so the batch recovery rate can be measured.

## Tech Stack

- Python
- Streamlit
- Pandas / NumPy
- Scikit-learn
- Plotly

## Quick Start

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd RecoverAI-Hackathon-Ready

python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install and run:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Project Structure

```text
RecoverAI-Hackathon-Ready/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── Dockerfile
├── .streamlit/
│   └── config.toml
├── docs/
│   ├── ARCHITECTURE.md
│   ├── PITCH_SCRIPT.md
│   └── SUBMISSION_ANSWERS.md
└── src/
    ├── __init__.py
    ├── data_generator.py
    ├── model.py
    ├── agent.py
    └── simulation.py
```

## Demo Story

1. Generate a batch of failed transactions.
2. Train the recoverability model.
3. Identify revenue at risk.
4. Let the agent choose a recovery strategy.
5. Enforce stopping and escalation rules.
6. Simulate recovery outcomes.
7. Compare revenue at risk with simulated recovered revenue.
8. Inspect the audit trail.

## Optional Payment-Provider Integration

This repository intentionally runs without real payment credentials. For a production integration, recovery execution should be connected to authorized provider APIs, webhooks, retry mechanisms and merchant-approved communication channels. Credentials must be stored in environment variables or a secure secrets manager, never committed to GitHub.

## Limitations

- The dataset is synthetic.
- Recovery outcomes are simulated, not actual money recovered.
- The model is a prototype and must be retrained and validated on properly governed production data before deployment.
- Automated customer/payment actions require consent, compliance and provider-specific controls.

## Suggested Submission Title

**RecoverAI: An Autonomous AI Agent for Detecting and Recovering Revenue at Risk**
