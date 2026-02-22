import pandas as pd
import random
import urllib.parse

df = pd.read_csv("final_dataset.csv")

attack_rows = df[df["label"] == 1].copy()
benign_rows = df[df["label"] == 0].copy()

def obfuscate(payload):
    payload = str(payload)

    # Case variation
    payload = payload.replace("AND", "aNd")
    payload = payload.replace("OR", "oR")

    # Inline comments
    payload = payload.replace("aNd", "/**/aNd/**/")
    payload = payload.replace("oR", "/**/oR/**/")

    # Replace space with encoded whitespace randomly
    if random.random() > 0.5:
        payload = payload.replace(" ", "%20")
    else:
        payload = payload.replace(" ", "%09")

    # Replace AND with && occasionally
    if random.random() > 0.5:
        payload = payload.replace("aNd", "&&")

    return payload

# Apply obfuscation to 50% of attack rows
obfuscated_attacks = attack_rows.sample(frac=0.5, random_state=42).copy()

for idx in obfuscated_attacks.index:
    original = obfuscated_attacks.loc[idx, "input_data"]
    obfuscated_attacks.loc[idx, "input_data"] = obfuscate(original)

# Combine dataset
new_df = pd.concat([benign_rows, attack_rows, obfuscated_attacks], ignore_index=True)

# Shuffle
new_df = new_df.sample(frac=1, random_state=42).reset_index(drop=True)

new_df.to_csv("final_dataset_obfuscated.csv", index=False)

print("Obfuscated dataset created.")
print("Total rows:", len(new_df))
