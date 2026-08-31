# Submission Form Answers

## Selected Track
Track 3: AI Revenue Recovery

## Project Name / Title
RecoverAI: An Autonomous AI Agent for Detecting and Recovering Revenue at Risk

## Project Objectives
RecoverAI helps merchants identify revenue at risk from failed payments and abandoned transactions, estimate which cases are most likely to be recovered, and select a controlled next action. The system combines machine-learning-based recoverability scoring with policy-aware agent rules to recommend optimized retries, customer reminders, alternate payment methods, manual review or stopping and escalation. The objective is to improve recovery prioritization while avoiding unnecessary repeated retries and maintaining an auditable record of every decision.

## GitHub Repository URL
Paste your actual public repository URL here after uploading:
https://github.com/YOUR-USERNAME/RecoverAI-Hackathon-Ready

## 5-Minute Pitch Video Link
Paste your actual uploaded video URL here.

## Build Challenges & Technical Obstacles
One challenge was that real merchant payment data is sensitive and was not available for a prototype, so I created a reproducible synthetic transaction generator with different failure patterns, customer segments and recovery behaviors. Another challenge was ensuring that the AI system did not treat every high model score as permission to act. I separated ML prediction from action selection and added policy guardrails, including retry limits, mandatory review for fraud-related cases and escalation for low-confidence decisions. Finally, measuring recovery required a consistent evaluation workflow, so I added held-out model metrics, batch-level recovery calculations and a detailed audit trail for every recommendation and simulated outcome.
