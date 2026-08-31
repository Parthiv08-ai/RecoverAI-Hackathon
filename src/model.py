from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import precision_score, recall_score, f1_score, roc_auc_score

FEATURES = [
    "amount",
    "failure_reason",
    "customer_segment",
    "retry_count",
    "days_since_failure",
    "hour",
    "prior_success_rate",
]

def train_risk_model(df):
    """Train on a held-out split and return pipeline, features and metrics."""
    X = df[FEATURES]
    y = df["recoverable"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    categorical = ["failure_reason", "customer_segment"]
    numeric = [feature for feature in FEATURES if feature not in categorical]

    preprocessor = ColumnTransformer([
        ("categorical", OneHotEncoder(handle_unknown="ignore"), categorical),
        ("numeric", "passthrough", numeric),
    ])

    classifier = RandomForestClassifier(
        n_estimators=250,
        max_depth=10,
        min_samples_leaf=3,
        class_weight="balanced",
        random_state=42,
    )

    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", classifier),
    ])

    pipeline.fit(X_train, y_train)
    probabilities = pipeline.predict_proba(X_test)[:, 1]
    predictions = (probabilities >= 0.50).astype(int)

    metrics = {
        "precision": round(float(precision_score(y_test, predictions)), 3),
        "recall": round(float(recall_score(y_test, predictions)), 3),
        "f1_score": round(float(f1_score(y_test, predictions)), 3),
        "roc_auc": round(float(roc_auc_score(y_test, probabilities)), 3),
        "test_samples": int(len(y_test)),
    }

    return pipeline, FEATURES, metrics
