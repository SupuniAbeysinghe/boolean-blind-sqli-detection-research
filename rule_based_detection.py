import sys
import pandas as pd
import re
from sklearn.metrics import classification_report, confusion_matrix

# Load experimental dataset
dataset_name = sys.argv[1]
df = pd.read_csv(dataset_name)

def simple_signature_detector(payload):
    """
    Basic signature-based rule detection.
    Detects common SQL injection keywords.
    Does NOT check comparison operators or single quotes.
    """
    if pd.isna(payload):
        return 0

    payload = str(payload)

    # Common SQL injection patterns
    patterns = [
        r"\bAND\b",
        r"\bOR\b",
        r"--",
        r"\bUNION\b",
        r"\bSELECT\b"
    ]

    for pattern in patterns:
        if re.search(pattern, payload):
            return 1  # Attack detected

    return 0  # Benign


# Apply rule-based detection
df["rule_prediction"] = df["input_data"].apply(simple_signature_detector)

# Evaluate performance
print("===== Simple Signature-Based Detection =====")
print("Confusion Matrix:")
print(confusion_matrix(df["label"], df["rule_prediction"]))

print("\nClassification Report:")
print(classification_report(df["label"], df["rule_prediction"]))
