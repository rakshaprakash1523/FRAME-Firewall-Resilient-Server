
import socket
import time
import hmac

from functools import wraps
from flask import Flask, jsonify, request
from config import Config

from networking.port_checker import check_port
from networking.firewall_simulator import firewall
from networking.client_handler import process_message


# ==========================================
# F.R.A.M.E.
# Firewall-Resilient Access and Messaging
# Environment
# ==========================================

app = Flask(__name__)
app.config.from_object(Config)

START_TIME = time.time()


# ==========================================
# ADMIN AUTHENTICATION
# ==========================================

def admin_required(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        admin_token = app.config.get("ADMIN_TOKEN")

        if not admin_token:
            return jsonify({
                "status": "error",
                "message": "Admin authentication is not configured"
            }), 503

        supplied_token = request.headers.get("X-Admin-Token", "")

        if not hmac.compare_digest(
            str(admin_token),
            str(supplied_token)
        ):
            return jsonify({
                "status": "error",
                "message": "Unauthorized access"
            }), 401

        return function(*args, **kwargs)

    return wrapper


# ==========================================
# HOME ROUTE
# ==========================================

@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "project": "F.R.A.M.E.",
        "description": "Firewall-Resilient Access and Messaging Environment",
        "server_status": "Running",
        "port": int(request.environ.get("SERVER_PORT", Config.PORT))
    })


# ==========================================
# HEALTH CHECK
# ==========================================

@app.route("/health", methods=["GET"])
def health():

    actual_port = int(
        request.environ.get("SERVER_PORT", Config.PORT)
    )

    return jsonify({
        "status": "healthy",
        "uptime": round(time.time() - START_TIME, 2),
        "server": socket.gethostname(),
        "port": actual_port
    })


# ==========================================
# NETWORK INFORMATION
# ==========================================

@app.route("/network-info", methods=["GET"])
def network_info():

    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)

    except socket.gaierror:
        hostname = socket.gethostname()
        local_ip = "127.0.0.1"

    return jsonify({
        "hostname": hostname,
        "local_ip": local_ip,
        "port": int(request.environ.get("SERVER_PORT", Config.PORT)),
        "protocol": "TCP",
        "transport": "HTTP"
    })


# ==========================================
# TCP PORT CHECKER
# ==========================================

@app.route("/check-port/<int:port>", methods=["GET"])
def port_status(port):

    if not 1 <= port <= 65535:
        return jsonify({
            "status": "error",
            "message": "Invalid port"
        }), 400

    result = check_port("127.0.0.1", port)

    return jsonify(result)


# ==========================================
# FIREWALL SIMULATOR
# ==========================================

@app.route("/firewall/block/<int:port>", methods=["POST"])
@admin_required
def block_port(port):

    if not 1 <= port <= 65535:
        return jsonify({
            "status": "error",
            "message": "Invalid port"
        }), 400

    return jsonify(firewall.block_port(port))


@app.route("/firewall/allow/<int:port>", methods=["POST"])
@admin_required
def allow_port(port):

    if not 1 <= port <= 65535:
        return jsonify({
            "status": "error",
            "message": "Invalid port"
        }), 400

    return jsonify(firewall.allow_port(port))


@app.route("/firewall/status/<int:port>", methods=["GET"])
def firewall_status(port):

    if not 1 <= port <= 65535:
        return jsonify({
            "status": "error",
            "message": "Invalid port"
        }), 400

    return jsonify({
        "port": port,
        "firewall_status": firewall.check_port(port)
    })


# ==========================================
# MESSAGE RECEIVER
# ==========================================

@app.route("/send-message", methods=["POST"])
def send_message():

    try:

        actual_port = int(
            request.environ.get("SERVER_PORT", Config.PORT)
        )

        firewall_status = firewall.check_port(actual_port)

        if firewall_status == "BLOCKED":

            return jsonify({
                "status": "error",
                "message": "Connection blocked by firewall",
                "port": actual_port,
                "firewall_status": "BLOCKED"
            }), 403

        result = process_message()

        return result

    except Exception:

        app.logger.exception("Message processing failed")

        return jsonify({
            "status": "error",
            "message": "Message processing failed"
        }), 500


# ==========================================
# DIAGNOSTICS
# ==========================================

@app.route("/diagnostics", methods=["GET"])
def diagnostics():

    actual_port = int(
        request.environ.get("SERVER_PORT", Config.PORT)
    )

    return jsonify({
        "project": "F.R.A.M.E.",
        "server": socket.gethostname(),
        "server_ip": request.host.split(":")[0],
        "active_port": actual_port,
        "uptime": round(time.time() - START_TIME, 2),
        "status": "operational",
        "available_endpoints": [
            "/",
            "/health",
            "/network-info",
            "/diagnostics",
            "/check-port/<port>",
            "/firewall/block/<port>",
            "/firewall/allow/<port>",
            "/firewall/status/<port>",
            "/send-message"
        ]
    })


# ==========================================
# ERROR HANDLERS
# ==========================================

@app.errorhandler(404)
def not_found(error):

    return jsonify({
        "status": "error",
        "message": "Endpoint not found"
    }), 404


@app.errorhandler(405)
def method_not_allowed(error):

    return jsonify({
        "status": "error",
        "message": "HTTP method not allowed"
    }), 405


# ==========================================
# SERVER START
# ==========================================

if __name__ == "__main__":

    print("=" * 50)
    print(" F.R.A.M.E. SECURE NETWORK SERVER")
    print("=" * 50)

    print("Available endpoints:")
    print("/")
    print("/health")
    print("/network-info")
    print("/diagnostics")
    print("/check-port/<port>")
    print("/firewall/block/<port>")
    print("/firewall/allow/<port>")
    print("/firewall/status/<port>")
    print("/send-message")

    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=False,
        threaded=True,
        use_reloader=False
    )
