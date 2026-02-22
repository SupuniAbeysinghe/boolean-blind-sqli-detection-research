import pandas as pd
import random

df = pd.read_csv("final_dataset.csv")

benign_words = [
    "andrew", "orlando", "candy", "normaluser",
    "android", "organic", "random"
]

new_rows = []

for word in benign_words:
    new_row = {
        "method": "POST",
        "url": "http://localhost:5000/login",
        "input_data": f"username={word}&password=hello123",
        "response_code": 200,
        "response_length": 2000,
        "label": 0
    }
    new_rows.append(new_row)

df = pd.concat([df, pd.DataFrame(new_rows)], ignore_index=True)

df.to_csv("final_dataset.csv", index=False)

print("Noisy benign samples added.")
print("New dataset size:", len(df))
