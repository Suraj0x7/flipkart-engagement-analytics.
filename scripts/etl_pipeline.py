"""
etl_pipeline.py
---------------
ETL (Extract → Transform → Load) pipeline for the Flipkart-style
e-commerce analytics project.

Steps:
  1. Read raw CSV files from data/raw/
  2. Clean missing values and remove duplicates
  3. Convert date columns to proper datetime types
  4. Validate foreign key relationships
  5. Create derived / enriched columns
  6. Save processed files to data/processed/

Run: python scripts/etl_pipeline.py
"""

import os
import pandas as pd

# ── Directory paths ───────────────────────────────────────────────────────────
BASE_DIR  = os.path.join(os.path.dirname(__file__), "..")
RAW_DIR   = os.path.join(BASE_DIR, "data", "raw")
PROC_DIR  = os.path.join(BASE_DIR, "data", "processed")
os.makedirs(PROC_DIR, exist_ok=True)


# ─────────────────────────────────────────────────────────────────────────────
# Helper: load & basic clean
# ─────────────────────────────────────────────────────────────────────────────
def load_csv(name):
    """Load a CSV from data/raw/ and return a DataFrame."""
    path = os.path.join(RAW_DIR, name)
    df   = pd.read_csv(path)
    before = len(df)
    df.drop_duplicates(inplace=True)
    df.dropna(how="all", inplace=True)
    after = len(df)
    print(f"  ✔ {name}: {before} → {after} rows after dedup/null-drop")
    return df


def save_csv(df, name):
    """Save a DataFrame to data/processed/."""
    path = os.path.join(PROC_DIR, name)
    df.to_csv(path, index=False)
    print(f"    💾 Saved {name} ({len(df)} rows) → data/processed/")


# ─────────────────────────────────────────────────────────────────────────────
# 1. USERS
# ─────────────────────────────────────────────────────────────────────────────
def transform_users():
    print("\n[Users]")
    df = load_csv("users.csv")

    # Convert signup_date to datetime
    df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")
    df.dropna(subset=["signup_date"], inplace=True)

    # Derived column: how many days since signup (as of 2026-06-30)
    reference_date = pd.Timestamp("2026-06-30")
    df["user_tenure_days"] = (reference_date - df["signup_date"]).dt.days

    # Fill any missing membership types with 'Free'
    df["membership_type"].fillna("Free", inplace=True)

    save_csv(df, "users.csv")
    return df


# ─────────────────────────────────────────────────────────────────────────────
# 2. PRODUCTS
# ─────────────────────────────────────────────────────────────────────────────
def transform_products():
    print("\n[Products]")
    df = load_csv("products.csv")

    # Clamp rating to valid range 1-5
    df["rating"] = df["rating"].clip(1.0, 5.0)

    # Ensure price is positive
    df = df[df["price"] > 0]

    save_csv(df, "products.csv")
    return df


# ─────────────────────────────────────────────────────────────────────────────
# 3. SESSIONS
# ─────────────────────────────────────────────────────────────────────────────
def transform_sessions(users_df):
    print("\n[Sessions]")
    df = load_csv("sessions.csv")

    # Convert session_start to datetime
    df["session_start"] = pd.to_datetime(df["session_start"], errors="coerce")
    df.dropna(subset=["session_start"], inplace=True)

    # Derived: date part of session start
    df["session_date"] = df["session_start"].dt.date

    # Validate foreign key: only keep sessions with valid user_id
    valid_users = set(users_df["user_id"])
    before = len(df)
    df = df[df["user_id"].isin(valid_users)]
    print(f"    FK user_id filter: {before} → {len(df)} rows")

    # Clamp session duration to reasonable range
    df["session_duration_minutes"] = df["session_duration_minutes"].clip(0.1, 180)

    save_csv(df, "sessions.csv")
    return df


# ─────────────────────────────────────────────────────────────────────────────
# 4. EVENTS
# ─────────────────────────────────────────────────────────────────────────────
def transform_events(users_df, sessions_df):
    print("\n[Events]")
    df = load_csv("events.csv")

    # Convert event_date to datetime
    df["event_date"] = pd.to_datetime(df["event_date"], errors="coerce")
    df.dropna(subset=["event_date"], inplace=True)

    # Derived: event month label
    df["event_month"] = df["event_date"].dt.to_period("M").astype(str)

    # Validate foreign keys
    valid_users    = set(users_df["user_id"])
    valid_sessions = set(sessions_df["session_id"])

    before = len(df)
    df = df[df["user_id"].isin(valid_users)]
    df = df[df["session_id"].isin(valid_sessions)]
    print(f"    FK filter: {before} → {len(df)} rows")

    save_csv(df, "events.csv")
    return df


# ─────────────────────────────────────────────────────────────────────────────
# 5. ORDERS
# ─────────────────────────────────────────────────────────────────────────────
def transform_orders(users_df):
    print("\n[Orders]")
    df = load_csv("orders.csv")

    # Convert order_date to datetime
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df.dropna(subset=["order_date"], inplace=True)

    # Derived columns
    df["order_month"]           = df["order_date"].dt.to_period("M").astype(str)
    df["order_week"]            = df["order_date"].dt.isocalendar().week.astype(int)
    df["revenue_after_discount"] = (df["total_amount"] - df["discount_amount"]).clip(lower=0)

    # FK validation
    valid_users = set(users_df["user_id"])
    before = len(df)
    df = df[df["user_id"].isin(valid_users)]
    print(f"    FK user_id filter: {before} → {len(df)} rows")

    save_csv(df, "orders.csv")
    return df


# ─────────────────────────────────────────────────────────────────────────────
# 6. REVIEWS
# ─────────────────────────────────────────────────────────────────────────────
def transform_reviews(users_df, products_df):
    print("\n[Reviews]")
    df = load_csv("reviews.csv")

    # Convert review_date
    df["review_date"] = pd.to_datetime(df["review_date"], errors="coerce")
    df.dropna(subset=["review_date"], inplace=True)

    # FK validation
    valid_users    = set(users_df["user_id"])
    valid_products = set(products_df["product_id"])

    before = len(df)
    df = df[df["user_id"].isin(valid_users) & df["product_id"].isin(valid_products)]
    print(f"    FK filter: {before} → {len(df)} rows")

    # Clamp rating
    df["rating"] = df["rating"].clip(1, 5)

    save_csv(df, "reviews.csv")
    return df


# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\n🔄 Running ETL Pipeline …")
    users    = transform_users()
    products = transform_products()
    sessions = transform_sessions(users)
    events   = transform_events(users, sessions)
    orders   = transform_orders(users)
    reviews  = transform_reviews(users, products)
    print("\n✅  ETL complete. Processed files saved to data/processed/\n")
