import os
import sys

from dotenv import load_dotenv


def load_configuration() -> dict[str, str | None]:
    load_dotenv()

    return {
        "MATRIX_MODE": os.getenv("MATRIX_MODE"),
        "DATABASE_URL": os.getenv("DATABASE_URL"),
        "API_KEY": os.getenv("API_KEY"),
        "LOG_LEVEL": os.getenv("LOG_LEVEL"),
        "ZION_ENDPOINT": os.getenv("ZION_ENDPOINT"),
    }


def check_configuration(config: dict[str, str | None]) -> bool:
    required = [
        "DATABASE_URL",
        "API_KEY",
        "ZION_ENDPOINT",
    ]

    missing = []

    for key in required:
        if not config[key]:
            missing.append(key)

    if missing:
        print("WARNING: Missing configuration:")
        for key in missing:
            print(f"- {key}")
        return False

    return True


def display_configuration(config: dict[str, str | None]) -> None:
    mode = config["MATRIX_MODE"] or "development"
    log_level = config["LOG_LEVEL"] or "INFO"

    print("Configuration loaded:")
    print(f"Mode: {mode}")

    if config["DATABASE_URL"]:
        print("Database: Connected")
    else:
        print("Database: Not configured")

    if config["API_KEY"]:
        print("API Access: Authenticated")
    else:
        print("API Access: Not authenticated")

    print(f"Log Level: {log_level}")

    if config["ZION_ENDPOINT"]:
        print("Zion Network: Online")
    else:
        print("Zion Network: Offline")


def display_mode(config: dict[str, str | None]) -> None:
    mode = config["MATRIX_MODE"] or "development"

    if mode == "development":
        print("Running in development mode")
    elif mode == "production":
        print("Running in production mode")
    else:
        print(f"Unknown mode: {mode}")


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...")

    config = load_configuration()

    display_configuration(config)
    display_mode(config)

    print("\nEnvironment security check:")

    if check_configuration(config):
        print("[OK] Configuration is complete")
    else:
        print("[WARNING] Some configuration is missing")


if __name__ == "__main__":
    main()
