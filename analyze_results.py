import csv
import os
from sklearn.metrics import accuracy_score, precision_score, recall_score

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "App", "logs", "predictions.csv")


def load_data():
    if not os.path.exists(LOG_FILE):
        return []

    rows = []
    with open(LOG_FILE, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            actual = row.get("actual_outcome", "").strip()
            pred = row.get("prediction", "").strip()

            rows.append({
                "request_id": row.get("request_id"),
                "model_used": row.get("model_used", "").strip().lower(),
                "prediction": pred,
                "actual_outcome": actual if actual != "" else None,
            })
    return rows


def calculate_metrics(model_name: str, records: list):
    subset = [r for r in records if r["model_used"] == model_name.lower()]
    sample_size = len(subset)

    print(f"\n--- {model_name.upper()} ---")
    print(f"Total Requests Processed : {sample_size}")

    evaluated = [r for r in subset if r["actual_outcome"] is not None]

    if not evaluated:
        print("Status                   : No feedback recorded yet (actual_outcome is NULL).")
        print("Accuracy                 : 0.0000")
        print("Precision                : 0.0000")
        print("Recall                   : 0.0000")
        return

    y_true = [r["actual_outcome"] for r in evaluated]
    y_pred = [r["prediction"] for r in evaluated]

    acc = accuracy_score(y_true, y_pred)
    prec = precision_score(y_true, y_pred, average="weighted", zero_division=0)
    rec = recall_score(y_true, y_pred, average="weighted", zero_division=0)

    print(f"Feedback Records Count   : {len(evaluated)} / {sample_size}")
    print(f"Accuracy                 : {acc:.4f}")
    print(f"Precision (weighted)     : {prec:.4f}")
    print(f"Recall (weighted)        : {rec:.4f}")


def main():
    rows = load_data()
    print(f"Total Logged Predictions : {len(rows)}")

    calculate_metrics("champion", rows)
    calculate_metrics("challenger", rows)


if __name__ == "__main__":
    main()