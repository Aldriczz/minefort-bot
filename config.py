import os
from dotenv import load_dotenv

load_dotenv()

def require_env(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise SystemExit(f"Missing env var: {name}")
    return value

DISCORD_TOKEN = require_env("DISCORD_TOKEN")
MINEFORT_COOKIE = require_env("MINEFORT_COOKIE")
ALLOWED_USER_ID = os.environ.get("ALLOWED_USER_ID")  # optional   