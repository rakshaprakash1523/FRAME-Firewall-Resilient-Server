import sys
from app import app

HOST = "0.0.0.0"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 5000

print("=" * 45)
print("F.R.A.M.E. RESILIENT SERVER")
print("=" * 45)
print(f"Listening on port {PORT}")

app.config["PORT"] = PORT
app.run(
    host=HOST,
    port=PORT,
    debug=False,
    threaded=True,
    use_reloader=False
)