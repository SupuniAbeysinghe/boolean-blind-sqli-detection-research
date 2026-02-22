import pandas as pd
import random
import urllib.parse

df = pd.read_csv("attack_dataset_boolean_only.csv")

augmented = []

operators = ["=", "!=", "<", ">"]
numbers = list(range(1, 100))

for _, row in df.iterrows():
    payload = urllib.parse.unquote(row["payload"])

    for _ in range(10):  # 10 variants per real sample
        a = random.choice(numbers)
        b = random.choice(numbers)
        op = random.choice(operators)

        new_payload = payload
        new_payload = new_payload.replace("=", f"{op}{a}")
        new_payload = urllib.parse.quote(new_payload)

        new_row = row.copy()
        new_row["payload"] = new_payload
        augmented.append(new_row)

aug_df = pd.DataFrame(augmented)
final = pd.concat([df, aug_df], ignore_index=True)

final.to_csv("attack_dataset_augmented.csv", index=False)

print("Augmented attack dataset created:", len(final))
