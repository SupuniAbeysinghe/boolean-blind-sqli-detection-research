import pandas as pd

df = pd.read_csv("final_dataset_obfuscated.csv")

new_rows = []

benign_variants = [
    "username=test1&password=pass=123",
    "username=user123&password=abc=xyz",
    "username=andrew1&password=hello=world",
    "username=normal_user&password=12345=67890",
    "username=orlando2&password=test=case",
    "username=admin_test&password=value=check",
    "username=logic_user&password=true=false",
]

for payload in benign_variants:
    new_row = {
        "method": "POST",
        "url": "http://localhost:5000/login",
        "input_data": payload,
        "response_code": 200,
        "response_length": 2000,
        "label": 0
    }
    new_rows.append(new_row)

df = pd.concat([df, pd.DataFrame(new_rows)], ignore_index=True)

df = df.sample(frac=1, random_state=42).reset_index(drop=True)

df.to_csv("final_dataset_experiment.csv", index=False)

print("Structural benign overlap added.")
print("New dataset size:", len(df))
