"""
load_to_sqlite.py
-----------------
Loads all processed CSV files into a local SQLite database.

Database: database/ecommerce_analytics.db
Tables:   users, products, sessions, events, orders, reviews

Old tables are replaced on each run (if_exists='replace').

Run: python scripts/load_to_sqlite.py
"""

import os
import sqlite3
import pandas as pd

# ── Paths ─────────────────────────────────────────────────────────────────────
BASE_DIR = os.path.join(os.path.dirname(__file__), "..")
PROC_DIR = os.path.join(BASE_DIR, "data", "processed")
DB_DIR   = os.path.join(BASE_DIR, "database")
DB_PATH  = os.path.join(DB_DIR,   "ecommerce_analytics.db")

os.makedirs(DB_DIR, exist_ok=True)

# ── Tables to load ────────────────────────────────────────────────────────────
TABLES = ["users", "products", "sessions", "events", "orders", "reviews"]


def load_table(conn, table_name):
    """Load a single processed CSV into a SQLite table."""
    csv_path = os.path.join(PROC_DIR, f"{table_name}.csv")
    if not os.path.exists(csv_path):
        print(f"  ⚠  {table_name}.csv not found in data/processed/ — skipping.")
        return

    df = pd.read_csv(csv_path)

    # Write to SQLite — replace existing table on each run
    df.to_sql(table_name, conn, if_exists="replace", index=False)

    # Verify row count
    cursor = conn.execute(f"SELECT COUNT(*) FROM {table_name}")
    count  = cursor.fetchone()[0]
    print(f"  ✔ {table_name:12s}: {count:>7,} rows loaded")


if __name__ == "__main__":
    print(f"\n🗄️  Loading data into SQLite → {DB_PATH}\n")

    # Connect (creates file if it doesn't exist)
    conn = sqlite3.connect(DB_PATH)

    for table in TABLES:
        load_table(conn, table)

    conn.close()
    print("\n✅  Database ready: database/ecommerce_analytics.db\n")
