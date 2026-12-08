
import requests
import sys
import time

SERVER_IP = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"

SERVER_PORTS = [5000, 5001]

MESSAGE = "Hello! F.R.A.M.E. automatic fallback is working!"

def send_with_fallback():

    for port in SERVER_PORTS:

        url = f"http://{SERVER_IP}:{port}/send-message"

        print(f"\nTrying server: {url}")

        try:
            start = time.time()

            response = requests.post(
                url,
                json={"message": MESSAGE},
                timeout=3
            )

            response.raise_for_status()

            result = response.json()

            elapsed = round((time.time() - start) * 1000, 2)

            print("\nMESSAGE DELIVERED SUCCESSFULLY!")
            print("Connected port:", port)
            print("Received message:", result["received_message"])
            print("Server hostname:", result["server_hostname"])
            print("Client IP:", result["client_ip"])
            print("Total response time:", elapsed, "ms")

            return

        except requests.exceptions.RequestException as error:

            print(f"Port {port} unavailable: {error}")
            print("Trying the next available port...")

    print("\nALL CONNECTION ATTEMPTS FAILED.")
    print("No server could be reached.")


if __name__ == "__main__":
    send_with_fallback()
