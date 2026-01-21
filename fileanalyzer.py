import re
import logging
from collections import Counter
import pandas as pd
import matplotlib.pyplot as plt

# ------------------ Logging Configuration ------------------
logging.basicConfig(
    filename="log_analyzer.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ------------------ Regex Pattern ------------------
LOG_PATTERN = re.compile(
    r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\s+"
    r"(\d+\.\d+\.\d+\.\d+)\s+"
    r"(GET|POST|PUT|DELETE)\s+"
    r"(\d{3})"
)

# ------------------ Log Processing ------------------
def process_log_file(file_path):
    total_requests = 0
    total_errors = 0
    error_counter = Counter()
    ip_error_counter = Counter()
    records = []

    logging.info("Log file processing started")

    with open(file_path, "r") as file:
        for line_number, line in enumerate(file, start=1):
            try:
                match = LOG_PATTERN.search(line)
                if not match:
                    raise ValueError("Malformed log entry")

                timestamp, ip, method, status = match.groups()
                status = int(status)
                total_requests += 1

                if status >= 400:
                    total_errors += 1
                    error_counter[status] += 1
                    ip_error_counter[ip] += 1

                records.append([timestamp, ip, method, status])

            except Exception as e:
                logging.warning(f"Line {line_number} skipped: {e}")

    logging.info("Log file processing completed")
    return records, total_requests, total_errors, error_counter, ip_error_counter

# ------------------ Summary Report ------------------
def generate_summary(total_requests, total_errors, error_counter):
    print("\n📄 SUMMARY REPORT")
    print("-" * 40)
    print(f"Total Requests: {total_requests}")
    print(f"Total Errors: {total_errors}")
    print("\nError-wise Frequency:")
    for error, count in error_counter.items():
        print(f"HTTP {error}: {count}")

# ------------------ Visualization ------------------
def visualize_errors(error_counter):
    if not error_counter:
        print("No errors to visualize.")
        return

    codes = list(error_counter.keys())
    counts = list(error_counter.values())

    plt.figure(figsize=(8, 5))
    plt.bar(codes, counts)
    plt.xlabel("HTTP Error Codes")
    plt.ylabel("Frequency")
    plt.title("HTTP Error Distribution")
    plt.tight_layout()
    plt.show()

# ------------------ Main Execution ------------------
def main():
    log_file = "server.log"  # ≥50,000 lines simulated

    records, total_requests, total_errors, error_counter, ip_error_counter = process_log_file(log_file)

    generate_summary(total_requests, total_errors, error_counter)

    print("\n🔥 Top 5 IPs Generating Errors:")
    for ip, count in ip_error_counter.most_common(5):
        print(f"{ip}: {count} errors")

    visualize_errors(error_counter)

    # Convert to Pandas DataFrame (optional advanced analysis)
    df = pd.DataFrame(records, columns=["Timestamp", "IP", "Method", "Status"])
    logging.info("DataFrame created successfully")

if __name__ == "__main__":
    main()
