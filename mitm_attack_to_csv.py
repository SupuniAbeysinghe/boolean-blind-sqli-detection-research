from mitmproxy import io, http
import csv

INPUT_FILE = "attack_flows.mitm"
OUTPUT_FILE = "attack_dataset.csv"

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow([
        "method",
        "url",
        "payload",
        "response_code",
        "response_length",
        "label"
    ])

    with open(INPUT_FILE, "rb") as f:
        reader = io.FlowReader(f)
        for flow in reader.stream():
            if not isinstance(flow, http.HTTPFlow):
                continue

            if flow.request.method != "POST":
                continue

            if "/login" not in flow.request.path:
                continue

            raw = flow.request.raw_content
            if not raw:
                continue

            body = raw.decode("utf-8", errors="ignore")

            if "username=" in body or "password=" in body:
                writer.writerow([
                    flow.request.method,
                    flow.request.url,
                    body,
                    flow.response.status_code if flow.response else "",
                    len(flow.response.get_text()) if flow.response else 0,
                    1
                ])

print("Clean attack dataset saved as attack_dataset.csv")
