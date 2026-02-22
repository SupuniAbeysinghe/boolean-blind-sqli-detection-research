import pandas as pd
import random

df = pd.read_csv("final_dataset_clean.csv")  # start from clean version

attack_rows = df[df["label"] == 1].copy()
benign_rows = df[df["label"] == 0].copy()

def strong_obfuscate(payload):
    payload = str(payload)

    # Break AND into A/**/ND
    payload = payload.replace("AND", "A/**/ND")
    payload = payload.replace("and", "a/**/nd")

    # Break OR
    payload = payload.replace("OR", "O/**/R")
    payload = payload.replace("or", "o/**/r")

    # Replace -- with #
    payload = payload.replace("--", "#")

    # Randomly replace AND with &&
    if random.random() > 0.5:
        payload = payload.replace("A/**/ND", "&&")

    return payload

# Apply strong obfuscation to 60% of attack rows
obfuscated_attacks = attack_rows.sample(frac=0.6, random_state=42).copy()

for idx in obfuscated_attacks.index:
    original = obfuscated_attacks.loc[idx, "input_data"]
    obfuscated_attacks.loc[idx, "input_data"] = strong_obfuscate(original)

# Combine original + obfuscated attacks + benign
new_df = pd.concat([benign_rows, attack_rows, obfuscated_attacks], ignore_index=True)

# Shuffle
new_df = new_df.sample(frac=1, random_state=42).reset_index(drop=True)

new_df.to_csv("final_dataset_adversarial.csv", index=False)

print("Adversarial dataset created.")
print("Total rows:", len(new_df))
