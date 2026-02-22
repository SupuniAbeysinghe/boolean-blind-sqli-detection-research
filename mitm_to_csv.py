from mitmproxy import io, http
import csv

INPUT_FILE = "benign_flows.mitm"
OUTPUT_FILE = "benign_dataset.csv"

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow([
        "method",
        "url",
        "request_body",
        "response_code",
        "response_length",
        "label"
    ])

    with open(INPUT_FILE, "rb") as f:
        reader = io.FlowReader(f)
        for flow in reader.stream():
            if isinstance(flow, http.HTTPFlow):
                if (
                    flow.request
                    and flow.request.method == "POST"
                    and "/login" in flow.request.path
                ):
                    writer.writerow([
                        flow.request.method,
                        flow.request.url,
                        flow.request.get_text(),
                        flow.response.status_code if flow.response else "",
                        len(flow.response.get_text()) if flow.response else 0,
                        0  # 0 = BENIGN
                    ])

print("Benign dataset saved as benign_dataset.csv")
