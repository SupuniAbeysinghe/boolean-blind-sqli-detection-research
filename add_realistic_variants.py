import pandas as pd
import urllib.parse
import random

df = pd.read_csv("final_dataset.csv")

attack_rows = df[df["label"] == 1].copy()

new_rows = []

for _, row in attack_rows.sample(frac=0.4, random_state=42).iterrows():
    payload = row["input_data"]

    # URL encode randomly
    encoded_payload = urllib.parse.quote(payload, safe="=&")

    new_row = row.copy()
    new_row["input_data"] = encoded_payload

    new_rows.append(new_row)

# Add new encoded rows
df = pd.concat([df, pd.DataFrame(new_rows)], ignore_index=True)

df.to_csv("final_dataset.csv", index=False)

print("Encoded attack variants added.")
print("New dataset size:", len(df))
