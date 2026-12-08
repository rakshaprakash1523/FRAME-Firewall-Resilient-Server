
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    HOST = os.getenv("HOST", "0.0.0.0")
    PORT = int(os.getenv("PORT", "5000"))

    SECRET_KEY = os.getenv(
        "SECRET_KEY", "change-this-development-key"
    )

    # Admin authentication token
    ADMIN_TOKEN = os.getenv("ADMIN_TOKEN")

    DEBUG = os.getenv("DEBUG", "False").lower() == "true"

    CONNECT_TIMEOUT = int(
        os.getenv("CONNECT_TIMEOUT", "5")
    )

    MAX_RETRIES = int(
        os.getenv("MAX_RETRIES", "3")
    )
