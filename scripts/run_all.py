"""
run_all.py
----------
Master script that runs the full pipeline in order:
  1. Generate raw synthetic data   → data/raw/
  2. Run ETL cleaning pipeline     → data/processed/
  3. Load processed data to SQLite → database/ecommerce_analytics.db

Run: python scripts/run_all.py
"""

import subprocess
import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def run_script(name):
    """Run a Python script in the scripts/ folder and check for errors."""
    path = os.path.join(BASE_DIR, name)
    print(f"\n{'='*60}")
    print(f"▶  Running: {name}")
    print(f"{'='*60}")
    result = subprocess.run([sys.executable, path], check=True)
    return result

if __name__ == "__main__":
    print("\n=== Flipkart-Style Analytics Dashboard - Full Setup ===\n")

    run_script("generate_data.py")
    run_script("etl_pipeline.py")
    run_script("load_to_sqlite.py")

    print("\n" + "="*60)
    print("SUCCESS: Project setup completed successfully.")
    print("    Run:  streamlit run app.py")
    print("="*60 + "\n")
