
from flask import request, jsonify
import time
import socket


def process_message():

    start = time.time()

    data = request.get_json(silent=True)

    if not isinstance(data, dict):

        return jsonify({
            "status": "error",
            "message": "Invalid JSON request"
        }), 400

    message = data.get("message", "")

    if not isinstance(message, str) or not message.strip():

        return jsonify({
            "status": "error",
            "message": "A valid message is required"
        }), 400

    if len(message) > 1000:

        return jsonify({
            "status": "error",
            "message": "Message exceeds the 1000 character limit"
        }), 413

    return jsonify({

        "status": "success",

        "received_message": message,

        "server_response": "Message received successfully!",

        "server_hostname": socket.gethostname(),

        "client_ip": request.remote_addr,

        "response_time_ms": round(
            (time.time() - start) * 1000, 2
        )
    })
