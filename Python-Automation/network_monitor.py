
import socket
import time
from datetime import datetime
import os

SERVER_IP = "192.168.240.129"
SERVER_PORT = 5000
TIMEOUT = 3
CHECK_INTERVAL = 5

LOG_FILE = os.path.join("logs", "monitor.log")


def check_server():
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        connection = socket.create_connection(
            (SERVER_IP, SERVER_PORT),
            timeout=TIMEOUT
        )
        connection.close()

        status = "ONLINE"

    except OSError:
        status = "OFFLINE"

    result = f"{timestamp} | Kali Server | {SERVER_IP}:{SERVER_PORT} | {status}"

    print(result)

    with open(LOG_FILE, "a") as log:
        log.write(result + "\n")


if __name__ == "__main__":
    os.makedirs("logs", exist_ok=True)

    print("===================================")
    print("     SecureBranch Network Monitor")
    print("===================================")

    try:
        while True:
            check_server()
            time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")
