"""
Bluestock Mutual Fund Analytics
Master Pipeline

Runs the main data-processing scripts in sequence.
"""

from pathlib import Path
import subprocess
import sys


BASE_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = BASE_DIR / "src"


PIPELINE_STEPS = [
    "data_ingestion.py",
    "clean_investor_transactions.py",
    "clean_nav_history.py",
    "clean_scheme_performance.py",
    "live_nav_fetch.py",
]


def run_script(script_name):
    """Run one pipeline script and stop if it fails."""
    script_path = SRC_DIR / script_name

    print(f"\nRunning {script_name}")

    result = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=BASE_DIR,
    )

    if result.returncode != 0:
        print(f"\nPipeline failed at {script_name}")
        sys.exit(result.returncode)

    print(f"Completed {script_name}")


def main():
    """Run the complete Bluestock data pipeline."""
    print("Bluestock Mutual Fund Analytics Pipeline")
    print("Starting pipeline")

    for script in PIPELINE_STEPS:
        run_script(script)

    print("\nPipeline completed successfully.")


if __name__ == "__main__":
    main()
