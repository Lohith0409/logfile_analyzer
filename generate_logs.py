import random
from datetime import datetime, timedelta

LOG_FILE = "server.log"
TOTAL_LINES = 50000

methods = ["GET", "POST", "PUT", "DELETE"]
status_codes = [200, 200, 200, 404, 403, 500]  # weighted for realism

def random_ip():
    return ".".join(str(random.randint(1, 255)) for _ in range(4))

def generate_logs():
    start_time = datetime.now()

    with open(LOG_FILE, "w") as file:
        for i in range(TOTAL_LINES):
            # Insert corrupted lines occasionally
            if random.random() < 0.02:  # 2% corrupted
                file.write("CORRUPTED LOG ENTRY\n")
                continue

            timestamp = start_time + timedelta(seconds=i)
            ip = random_ip()
            method = random.choice(methods)
            status = random.choice(status_codes)

            file.write(f"{timestamp:%Y-%m-%d %H:%M:%S} {ip} {method} {status}\n")

    print(f"✅ {TOTAL_LINES} log entries generated in '{LOG_FILE}'")

if __name__ == "__main__":
    generate_logs()
