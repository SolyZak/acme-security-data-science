from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

from features import build_pipeline
from evaluate import evaluate_model


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    data_path = repo_root / "data" / "synthetic" / "customer_engagement.csv"

    df = pd.read_csv(data_path)
    X = df.drop(columns=["converted", "customer_id"])
    y = df["converted"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )

    pipeline = build_pipeline()
    pipeline.fit(X_train, y_train)

    preds = pipeline.predict(X_test)
    metrics = evaluate_model(y_test, preds)

    print("Model metrics:")
    for k, v in metrics.items():
        print(f"{k}: {v:.3f}")


if __name__ == "__main__":
    main()
