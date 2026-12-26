"""Read private settings from the environment or an ignored local .env file."""
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().with_name(".env"))


def required_setting(name):
    value = os.environ.get(name)
    if not value or not value.strip():
        raise RuntimeError(f"Missing {name}. See docs/setup.md for configuration.")
    return value


def database_config():
    config = {
        "host": required_setting("DB_HOST"),
        "user": required_setting("DB_USER"),
        "password": required_setting("DB_PASSWORD"),
        "database": required_setting("DB_NAME"),
        "port": int(os.getenv("DB_PORT", "3306")),
    }
    if config["host"] not in {"localhost", "127.0.0.1", "::1"}:
        config["ssl_disabled"] = False
    return config
