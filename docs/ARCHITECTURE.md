# RecoverAI Architecture

## Components

### 1. Event/Data Layer
Input fields include:
- transaction ID
- amount
- failure reason
- customer segment
- retry count
- days since failure
- historical success rate

### 2. ML Scoring Layer
A Random Forest pipeline:
1. encodes categorical features,
2. passes numeric features,
3. estimates recoverability probability.

### 3. Policy-Aware Agent
The agent converts scores into actions while enforcing controls.

| Condition | Action |
|---|---|
| Fraud/compliance signal | Manual review |
| Retry count >= 3 | Stop and escalate |
| High score + transient error | Optimized retry |
| Recoverable abandoned checkout | Reminder |
| Recoverable card/funds issue | Alternate method |
| Low confidence | Manual review |

### 4. Simulation Layer
For demo purposes, each action has a controlled simulated success probability. This creates measurable batch outcomes without claiming real-world recovery.

### 5. Audit Layer
Every transaction records:
- score
- confidence band
- recommended action
- reason
- review requirement
- simulated execution
- recovered amount
