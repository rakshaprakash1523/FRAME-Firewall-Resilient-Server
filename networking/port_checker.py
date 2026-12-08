
import socket
import time


def check_port(host, port, timeout=3):

    start_time = time.time()

    try:
        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(timeout)

        result = sock.connect_ex((host, port))

        elapsed = round(
            (time.time() - start_time) * 1000, 2
        )

        sock.close()

        if result == 0:
            return {
                "host": host,
                "port": port,
                "status": "OPEN",
                "latency_ms": elapsed
            }

        return {
            "host": host,
            "port": port,
            "status": "CLOSED_OR_BLOCKED",
            "latency_ms": elapsed
        }

    except socket.timeout:
        return {
            "host": host,
            "port": port,
            "status": "TIMEOUT",
            "latency_ms": None
        }

    except OSError as error:
        return {
            "host": host,
            "port": port,
            "status": "ERROR",
            "message": str(error)
        }
