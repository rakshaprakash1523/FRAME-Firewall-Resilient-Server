
class FirewallSimulator:

    def __init__(self):
        self.blocked_ports = set()
        self.allowed_ports = {80, 443, 5000, 5001}

    def block_port(self, port):

        self.blocked_ports.add(port)
        self.allowed_ports.discard(port)

        return {
            "port": port,
            "status": "BLOCKED",
            "message": f"Port {port} blocked successfully"
        }

    def allow_port(self, port):

        self.blocked_ports.discard(port)
        self.allowed_ports.add(port)

        return {
            "port": port,
            "status": "ALLOWED",
            "message": f"Port {port} allowed successfully"
        }

    def check_port(self, port):

        if port in self.blocked_ports:
            return "BLOCKED"

        if port in self.allowed_ports:
            return "ALLOWED"

        return "NOT_CONFIGURED"


firewall = FirewallSimulator()
