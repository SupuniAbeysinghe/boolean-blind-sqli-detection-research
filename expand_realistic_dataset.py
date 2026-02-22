import pandas as pd
import random
import json

df = pd.read_csv("final_dataset_realistic_base.csv")

new_rows = []

# --------------------------
# 1. Multiple benign endpoints
# --------------------------

benign_endpoints = [
    ("GET", "/search?q=iphone"),
    ("GET", "/product?id=101"),
    ("POST", "/cart/add"),
    ("POST", "/api/user/update"),
    ("GET", "/category?name=electronics"),
]

for method, endpoint in benign_endpoints:
    for _ in range(20):
        new_rows.append({
            "method": method,
            "url": f"http://localhost:5000{endpoint}",
            "input_data": "normal=traffic&utm_source=google&session_id=XYZ123",
            "response_code": 200,
            "response_length": random.randint(1500, 3000),
            "label": 0
        })

# --------------------------
# 2. Add JSON benign traffic
# --------------------------

for _ in range(30):
    json_payload = json.dumps({
        "username": "user" + str(random.randint(1, 100)),
        "password": "pass" + str(random.randint(1, 100)),
        "csrf_token": "abc123xyz"
    })

    new_rows.append({
        "method": "POST",
        "url": "http://localhost:5000/api/login",
        "input_data": json_payload,
        "response_code": 200,
        "response_length": random.randint(1500, 3000),
        "label": 0
    })

# --------------------------
# 3. Add JSON attack traffic
# --------------------------

for _ in range(40):
    json_payload = json.dumps({
        "username": "admin' && 5=5#",
        "password": "x"
    })

    new_rows.append({
        "method": "POST",
        "url": "http://localhost:5000/api/login",
        "input_data": json_payload,
        "response_code": 302,
        "response_length": random.randint(150, 500),
        "label": 1
    })

# --------------------------
# Combine dataset
# --------------------------

df = pd.concat([df, pd.DataFrame(new_rows)], ignore_index=True)

# --------------------------
# 4. Introduce Class Imbalance
# Make benign 3x more frequent
# --------------------------

benign_df = df[df["label"] == 0]
attack_df = df[df["label"] == 1]

benign_expanded = pd.concat([benign_df]*3, ignore_index=True)

final_df = pd.concat([benign_expanded, attack_df], ignore_index=True)

# Shuffle dataset
final_df = final_df.sample(frac=1, random_state=42).reset_index(drop=True)

final_df.to_csv("final_dataset_realistic.csv", index=False)

print("Final realistic dataset created.")
print("Total rows:", len(final_df))
print("Benign:", len(final_df[final_df["label"]==0]))
print("Attack:", len(final_df[final_df["label"]==1]))
