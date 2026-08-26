import csv
import json
import os
import uuid
from datetime import datetime, timezone

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(BASE_DIR, "logs")
LOG_FILE = os.path.join(LOG_DIR, "predictions.csv")

FIELDNAMES = [
    "request_id",
    "timestamp",
    "model_used",
    "input_features",
    "prediction",
    "probability",
    "actual_outcome",
]


def _ensure_log_file():
    os.makedirs(LOG_DIR, exist_ok=True)
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(FIELDNAMES)


def log_prediction(model_used: str, input_features: dict, prediction: any, probability: any) -> tuple[str, str]:
    _ensure_log_file()
    request_id = str(uuid.uuid4())
    timestamp = datetime.now(timezone.utc).isoformat()

    features_str = json.dumps(input_features)
    prob_str = json.dumps(probability) if isinstance(probability, (list, dict)) else str(probability)

    with open(LOG_FILE, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            request_id,
            timestamp,
            model_used,
            features_str,
            str(prediction),
            prob_str,
            ""  # actual_outcome empty at prediction time
        ])

    return request_id, timestamp


def update_actual_outcome(request_id: str, actual_outcome: any) -> bool:
    _ensure_log_file()
    
    target_id = str(request_id).strip()
    rows = []
    found = False

    # Read rows safely using standard csv.reader
    with open(LOG_FILE, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        if not header:
            return False
        
        for row in reader:
            if not row:
                continue
            
            # Ensure row has at least 7 columns
            while len(row) < 7:
                row.append("")
                
            if row[0].strip() == target_id:
                row[6] = str(actual_outcome)
                found = True
                
            rows.append(row)

    if found:
        with open(LOG_FILE, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(FIELDNAMES)
            writer.writerows(rows)

    return found