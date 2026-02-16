from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression


def build_pipeline() -> Pipeline:
    categorical = ["country", "city", "channel", "device_type"]
    numeric = [
        "visits_30d",
        "events_30d",
        "last_event_days_ago",
        "avg_event_value",
    ]

    preprocessor = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
        ],
        remainder="passthrough",
    )

    model = LogisticRegression(max_iter=200)

    return Pipeline(
        steps=[
            ("preprocess", preprocessor),
            ("model", model),
        ]
    )
