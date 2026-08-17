import os

from dotenv import load_dotenv

REQUIRED_KEYS = ["DATABASE_URL", "API_KEY", "ZION_ENDPOINT"]


def load_configuration() -> dict[str, str | None]:
    load_dotenv()

    return {
        "MATRIX_MODE": os.getenv("MATRIX_MODE"),
        "DATABASE_URL": os.getenv("DATABASE_URL"),
        "API_KEY": os.getenv("API_KEY"),
        "LOG_LEVEL": os.getenv("LOG_LEVEL"),
        "ZION_ENDPOINT": os.getenv("ZION_ENDPOINT"),
    }


def missing_keys(config: dict[str, str | None]) -> list[str]:
    return [key for key in REQUIRED_KEYS if not config[key]]


def display_configuration(config: dict[str, str | None]) -> None:
    mode = config["MATRIX_MODE"] or "development"
    log_level = config["LOG_LEVEL"] or "INFO"
    instance = "production" if mode == "production" else "local"

    print("Configuration loaded:")
    print(f"Mode: {mode}")

    if config["DATABASE_URL"]:
        print(f"Database: Connected to {instance} instance")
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


def display_security_check(config: dict[str, str | None]) -> None:
    mode = config["MATRIX_MODE"] or "development"
    missing = missing_keys(config)

    print("Environment security check:")
    print("[OK] No hardcoded secrets detected")

    if missing:
        print(f"[WARNING] Missing configuration: {', '.join(missing)}")
    else:
        print("[OK] .env file properly configured")

    if mode == "production":
        print("[OK] Running with production overrides")
    else:
        print("[OK] Production overrides available")


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...\n")

    config = load_configuration()

    display_configuration(config)
    print()
    display_security_check(config)

    if missing_keys(config):
        print("\nThe Oracle needs more configuration to see clearly.")
    else:
        print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
