import os
import site
import sys


def is_virtual_environment() -> bool:
    return sys.prefix != sys.base_prefix


def show_global_environment() -> None:
    print(
        "MATRIX STATUS: You're still plugged in\n\n"
        f"Current Python: {sys.executable}\n"
        "Virtual Environment: None detected\n\n"
        "WARNING: You're in the global environment!\n"
        "The machines can see everything you install.\n\n"
        "To enter the construct, run:\n"
        "python3 -m venv matrix_env\n"
        "source matrix_env/bin/activate  # On Unix\n"
        r"matrix_env\Scripts\activate     # On Windows"
        "\n\nThen run this program again.\n"
    )


def show_virtual_environment() -> None:
    environment_path = sys.prefix
    environment_name = os.path.basename(environment_path)
    package_paths = site.getsitepackages()

    print(
        "MATRIX STATUS: Welcome to the construct\n\n"
        f"Current Python: {sys.executable}\n"
        f"Virtual Environment: {environment_name}\n"
        f"Environment Path: {environment_path}\n\n"
        "SUCCESS: You're in an isolated environment!\n"
        "Safe to install packages without affecting\n"
        "the global system.\n\n"
        "Package installation path:"
    )

    for package_path in package_paths:
        print(package_path)


def main() -> None:
    """Display information about the current Python environment."""
    if is_virtual_environment():
        show_virtual_environment()
    else:
        show_global_environment()


if __name__ == "__main__":
    main()
