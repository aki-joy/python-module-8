import sys
import importlib

REQUIRED_PACKAGES = {
    "pandas": "Data manipulation ready",
    "numpy": "numerical computation ready",
    "matplotlib": "Visualization ready",
}


def check_dependencies() -> bool:
    print("Checking dependencies:")

    missing_packages = []

    for package_name, description in REQUIRED_PACKAGES.items():
        try:
            module = importlib.import_module(package_name)

            version = getattr(module, "__version__", "unknown")

            print(f"[OK] {package_name} ({version}) - {description}")

        except ImportError:
            print((f"[MISSING] {package_name}"))
            missing_packages.append(package_name)

    if missing_packages:
        print("\nMissing dependencies detected:")
        for package_name in missing_packages:
            print(f"- {package_name}")

        print(
            "\nInstall them with pip:\n"
            "python -m pip install -r requirements.txt\n"
            "Or with Poetry:\n"
            "poetry install\n"
        )
        return False

    return True


def analyze_matrix_data() -> None:
    import numpy
    import pandas
    import matplotlib.pyplot as plt

    print("\nAnalyzing Matrix data...")

    data = numpy.random.random(1000)

    print(f"Processing {len(data)} data points...")

    dataframe = pandas.DataFrame({"value": data})

    print("Generating visualizations...\n")
    plt.plot(dataframe["value"])
    plt.savefig("matrix_analysis.png")
    plt.close()

    print(
        "Analysis complete!\n"
        "Results saved to: matrix_analysis.png"
    )


if __name__ == "__main__":
    if not check_dependencies():
        sys.exit(1)

    analyze_matrix_data()
