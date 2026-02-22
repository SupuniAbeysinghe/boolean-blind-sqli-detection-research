import csv
import re
import urllib.parse

INPUT_FILE = "attack_dataset.csv"
OUTPUT_FILE = "attack_dataset_boolean_only.csv"

# Boolean-based blind SQLi pattern (decoded)
BOOLEAN_PATTERN = re.compile(
    r"('|\")?\s*(and|or)\s+\d+\s*(=|!=|<|>)\s*\d+",
    re.IGNORECASE
)

EXCLUDE_KEYWORDS = [
    "union", "select", "insert", "update", "delete",
    "xp_cmdshell", "<script", "information_schema"
]

with open(INPUT_FILE, newline="", encoding="utf-8") as infile, \
     open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as outfile:

    reader = csv.DictReader(infile)
    writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames)
    writer.writeheader()

    for row in reader:
        raw_payload = row["payload"]

        # 🔑 URL decode the payload
        decoded_payload = urllib.parse.unquote(raw_payload).lower()

        # Exclude non-Boolean techniques
        if any(k in decoded_payload for k in EXCLUDE_KEYWORDS):
            continue

        # Keep only Boolean-based blind SQLi
        if BOOLEAN_PATTERN.search(decoded_payload):
            writer.writerow(row)

print("Boolean-only attack dataset saved as attack_dataset_boolean_only.csv")

