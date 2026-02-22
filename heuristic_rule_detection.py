import sys
import pandas as pd
import re
from sklearn.metrics import classification_report, confusion_matrix

# Load dataset
dataset_name = sys.argv[1]
df = pd.read_csv(dataset_name)

def heuristic_detector(payload):
    if pd.isna(payload):
        return 0
    
    payload = str(payload)
    score = 0

    # AND / OR patterns (basic only)
    if re.search(r"\bAND\b|\bOR\b", payload):
        score += 1

    # SQL comment markers
    if "--" in payload:
        score += 1

    # UNION or SELECT
    if re.search(r"\bUNION\b|\bSELECT\b", payload):
        score += 2

    # Threshold
    if score >= 2:
        return 1
    
    return 0



# Apply detection
df["heuristic_prediction"] = df["input_data"].apply(heuristic_detector)

# Evaluate
print("Confusion Matrix:")
print(confusion_matrix(df["label"], df["heuristic_prediction"]))

print("\nClassification Report:")
print(classification_report(df["label"], df["heuristic_prediction"]))
