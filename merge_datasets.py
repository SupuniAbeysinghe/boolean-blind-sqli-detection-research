import pandas as pd

# Load datasets
benign = pd.read_csv("benign_dataset.csv")
attack = pd.read_csv("attack_dataset_boolean_only.csv")

# Rename columns to unify schema
benign = benign.rename(columns={
    "request_body": "input_data"
})

attack = attack.rename(columns={
    "payload": "input_data"
})

# Ensure same column order
columns = [
    "method",
    "url",
    "input_data",
    "response_code",
    "response_length",
    "label"
]

benign = benign[columns]
attack = attack[columns]

# Merge datasets
merged = pd.concat([benign, attack], ignore_index=True)

# Shuffle rows (important for ML)
merged = merged.sample(frac=1, random_state=42).reset_index(drop=True)

# Save merged dataset
merged.to_csv("final_dataset.csv", index=False)

print("Merged dataset saved as final_dataset.csv")
print("Total samples:", len(merged))
print("Benign samples:", len(merged[merged['label'] == 0]))
print("Attack samples:", len(merged[merged['label'] == 1]))

