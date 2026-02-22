import pandas as pd
import urllib.parse

# Load the small real dataset
df = pd.read_csv("attack_dataset_boolean_only.csv")

# Keep original rows
rows = []

# Boolean variants to inject
booleans = [
    "1=1", "1=2", "2=2", "3>1", "1>3",
    "5>3", "3>5", "4!=5", "4!=4",
    "7>=7", "7>=8", "6<=6", "6<=5",
]

for _, row in df.iterrows():
    decoded = row["payload"]

    # Ensure we operate on decoded text
    if "%" in decoded:
        decoded = urllib.parse.unquote(decoded)

    for b in booleans:
        new_payload = decoded

        # Replace the first Boolean condition found after AND / OR
        if " AND " in new_payload:
            new_payload = new_payload.split(" AND ")[0] + f" AND {b}-- &password=admin123"
        elif " OR " in new_payload:
            new_payload = new_payload.split(" OR ")[0] + f" OR {b}-- &password=admin123"
        else:
            # fallback
            new_payload = f"username=admin' AND {b}-- &password=admin123"

        # URL-encode to keep HTTP realism
        encoded = urllib.parse.quote(new_payload, safe="=&")

        new_row = row.copy()
        new_row["payload"] = encoded
        rows.append(new_row)

expanded = pd.DataFrame(rows)

# Combine originals + expanded
final = pd.concat([df, expanded], ignore_index=True)

final.to_csv("attack_dataset_boolean_only.csv", index=False)

print("Expanded Boolean attack dataset created.")
print("Total rows:", len(final))
