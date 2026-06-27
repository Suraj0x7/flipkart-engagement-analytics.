"""
generate_data.py
----------------
Generates synthetic demo data for a Flipkart-style e-commerce analytics project.
All data is completely fabricated for educational/portfolio purposes only.
No real Flipkart data is used.

Run: python scripts/generate_data.py
"""

import os
import random
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# ── Seed for reproducibility ─────────────────────────────────────────────────
random.seed(42)
np.random.seed(42)

# ── Output directory ──────────────────────────────────────────────────────────
RAW_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "raw")
os.makedirs(RAW_DIR, exist_ok=True)

# ── Date range ────────────────────────────────────────────────────────────────
START_DATE = datetime(2026, 1, 1)
END_DATE   = datetime(2026, 6, 30)

def random_date(start=START_DATE, end=END_DATE):
    """Return a random datetime between start and end."""
    delta = end - start
    return start + timedelta(seconds=random.randint(0, int(delta.total_seconds())))

# ── Indian Cities & States ────────────────────────────────────────────────────
CITY_STATE = [
    ("Mumbai",      "Maharashtra"),
    ("Delhi",       "Delhi"),
    ("Bengaluru",   "Karnataka"),
    ("Hyderabad",   "Telangana"),
    ("Chennai",     "Tamil Nadu"),
    ("Kolkata",     "West Bengal"),
    ("Pune",        "Maharashtra"),
    ("Ahmedabad",   "Gujarat"),
    ("Jaipur",      "Rajasthan"),
    ("Lucknow",     "Uttar Pradesh"),
    ("Surat",       "Gujarat"),
    ("Kanpur",      "Uttar Pradesh"),
    ("Nagpur",      "Maharashtra"),
    ("Visakhapatnam","Andhra Pradesh"),
    ("Bhopal",      "Madhya Pradesh"),
    ("Patna",       "Bihar"),
    ("Ludhiana",    "Punjab"),
    ("Agra",        "Uttar Pradesh"),
    ("Nashik",      "Maharashtra"),
    ("Vadodara",    "Gujarat"),
]

CATEGORIES = {
    "Mobiles":     ["Smartphones", "Feature Phones", "Accessories"],
    "Electronics": ["Laptops", "Tablets", "Cameras", "Headphones"],
    "Fashion":     ["Men Clothing", "Women Clothing", "Footwear", "Watches"],
    "Grocery":     ["Snacks", "Beverages", "Dairy", "Staples"],
    "Home":        ["Furniture", "Decor", "Kitchen", "Bedding"],
    "Beauty":      ["Skincare", "Haircare", "Makeup", "Fragrances"],
    "Appliances":  ["Washing Machines", "Refrigerators", "ACs", "Microwaves"],
    "Books":       ["Fiction", "Non-Fiction", "Textbooks", "Comics"],
}

BRANDS = {
    "Mobiles":     ["Samsung", "OnePlus", "Xiaomi", "Realme", "Apple", "Vivo", "OPPO"],
    "Electronics": ["HP", "Dell", "Lenovo", "Sony", "Canon", "Bose", "JBL"],
    "Fashion":     ["Levi's", "Puma", "Nike", "Adidas", "Zara", "H&M", "FabIndia"],
    "Grocery":     ["Amul", "Britannia", "Nestle", "ITC", "Patanjali", "Haldiram's"],
    "Home":        ["IKEA", "Pepperfry", "Urban Ladder", "Nilkamal", "Godrej"],
    "Beauty":      ["Lakme", "Himalaya", "Mamaearth", "Biotique", "Nykaa"],
    "Appliances":  ["LG", "Samsung", "Whirlpool", "IFB", "Bosch", "Haier"],
    "Books":       ["Penguin", "Harper Collins", "Scholastic", "Oxford", "Flipkart Books"],
}

MEMBERSHIP_TYPES = ["Free", "Silver", "Gold", "Platinum"]
DEVICES          = ["Android", "iOS", "Web", "Desktop"]
TRAFFIC_SOURCES  = ["Organic", "Paid Ad", "Social Media", "Email", "Referral", "Direct"]
PAYMENT_METHODS  = ["UPI", "Credit Card", "Debit Card", "Net Banking", "COD", "Wallet"]
EVENT_TYPES      = [
    "app_open", "search", "product_view", "add_to_cart",
    "remove_from_cart", "wishlist", "checkout_start", "payment_success", "logout",
]
ORDER_STATUSES   = ["Delivered", "Cancelled", "Returned"]


# ─────────────────────────────────────────────────────────────────────────────
# 1. USERS  (5 000 rows)
# ─────────────────────────────────────────────────────────────────────────────
def generate_users(n=5000):
    print("  Generating users …")
    first_names = [
        "Aarav","Vivaan","Aditya","Vihaan","Arjun","Sai","Reyansh","Krishna",
        "Ishaan","Shaurya","Ananya","Diya","Pihu","Myra","Anika","Isha","Kavya",
        "Riya","Sara","Priya","Raj","Deepak","Sunita","Pooja","Neha","Amit",
        "Vijay","Ramesh","Suresh","Manoj","Kiran","Lakshmi","Sneha","Divya",
    ]
    last_names = [
        "Sharma","Verma","Gupta","Singh","Patel","Kumar","Reddy","Nair","Joshi",
        "Mehta","Shah","Rao","Pillai","Iyer","Menon","Dubey","Mishra","Tiwari",
        "Yadav","Chauhan","Bose","Das","Ghosh","Chatterjee","Malhotra","Kapoor",
    ]

    rows = []
    for i in range(1, n + 1):
        city, state = random.choice(CITY_STATE)
        gender      = random.choice(["Male", "Female"])
        age_group   = random.choice(["18-24", "25-34", "35-44", "45-54", "55+"])
        rows.append({
            "user_id":          f"U{i:05d}",
            "name":             f"{random.choice(first_names)} {random.choice(last_names)}",
            "gender":           gender,
            "age_group":        age_group,
            "city":             city,
            "state":            state,
            "signup_date":      random_date().strftime("%Y-%m-%d"),
            "membership_type":  random.choices(MEMBERSHIP_TYPES, weights=[50, 25, 15, 10])[0],
            "preferred_device": random.choice(DEVICES),
        })
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(RAW_DIR, "users.csv"), index=False)
    print(f"    ✔ users.csv — {len(df)} rows")
    return df


# ─────────────────────────────────────────────────────────────────────────────
# 2. PRODUCTS  (800 rows)
# ─────────────────────────────────────────────────────────────────────────────
def generate_products(n=800):
    print("  Generating products …")
    adjectives = ["Premium", "Ultra", "Pro", "Lite", "Max", "Neo", "Plus", "Smart", "Eco"]
    rows = []
    cat_list = list(CATEGORIES.keys())
    for i in range(1, n + 1):
        cat      = random.choice(cat_list)
        sub_cat  = random.choice(CATEGORIES[cat])
        brand    = random.choice(BRANDS[cat])
        adj      = random.choice(adjectives)
        price    = round(random.uniform(99, 89999), 2)
        rating   = round(random.uniform(2.5, 5.0), 1)
        rows.append({
            "product_id":   f"P{i:04d}",
            "product_name": f"{brand} {adj} {sub_cat} {i}",
            "category":     cat,
            "sub_category": sub_cat,
            "brand":        brand,
            "price":        price,
            "rating":       rating,
        })
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(RAW_DIR, "products.csv"), index=False)
    print(f"    ✔ products.csv — {len(df)} rows")
    return df


# ─────────────────────────────────────────────────────────────────────────────
# 3. SESSIONS  (25 000 rows)
# ─────────────────────────────────────────────────────────────────────────────
def generate_sessions(users_df, n=25000):
    print("  Generating sessions …")
    user_ids = users_df["user_id"].tolist()
    rows = []
    for i in range(1, n + 1):
        start = random_date()
        rows.append({
            "session_id":               f"S{i:06d}",
            "user_id":                  random.choice(user_ids),
            "session_start":            start.strftime("%Y-%m-%d %H:%M:%S"),
            "session_duration_minutes": round(random.uniform(0.5, 90), 2),
            "device":                   random.choices(DEVICES, weights=[40, 30, 20, 10])[0],
            "pages_viewed":             random.randint(1, 30),
            "traffic_source":           random.choices(
                                            TRAFFIC_SOURCES,
                                            weights=[25, 20, 20, 10, 15, 10]
                                        )[0],
        })
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(RAW_DIR, "sessions.csv"), index=False)
    print(f"    ✔ sessions.csv — {len(df)} rows")
    return df


# ─────────────────────────────────────────────────────────────────────────────
# 4. EVENTS  (100 000 rows)
# ─────────────────────────────────────────────────────────────────────────────
def generate_events(users_df, sessions_df, products_df, n=100000):
    print("  Generating events …")
    user_ids    = users_df["user_id"].tolist()
    session_ids = sessions_df["session_id"].tolist()
    product_ids = products_df["product_id"].tolist() + [None] * 40  # some events have no product

    # Weights reflect realistic funnel distribution
    event_weights = [15, 14, 20, 12, 5, 8, 8, 6, 12]

    rows = []
    for i in range(1, n + 1):
        pid = random.choice(product_ids)
        evt = random.choices(EVENT_TYPES, weights=event_weights)[0]
        rows.append({
            "event_id":    f"E{i:07d}",
            "user_id":     random.choice(user_ids),
            "session_id":  random.choice(session_ids),
            "event_date":  random_date().strftime("%Y-%m-%d %H:%M:%S"),
            "event_type":  evt,
            "page_name":   evt.replace("_", " ").title(),
            "product_id":  pid,
        })
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(RAW_DIR, "events.csv"), index=False)
    print(f"    ✔ events.csv — {len(df)} rows")
    return df


# ─────────────────────────────────────────────────────────────────────────────
# 5. ORDERS  (12 000 rows)
# ─────────────────────────────────────────────────────────────────────────────
def generate_orders(users_df, n=12000):
    print("  Generating orders …")
    user_ids = users_df["user_id"].tolist()
    cities   = [c for c, _ in CITY_STATE]
    rows = []
    for i in range(1, n + 1):
        total    = round(random.uniform(99, 49999), 2)
        discount = round(total * random.uniform(0, 0.4), 2)
        rows.append({
            "order_id":        f"ORD{i:06d}",
            "user_id":         random.choice(user_ids),
            "order_date":      random_date().strftime("%Y-%m-%d %H:%M:%S"),
            "order_status":    random.choices(ORDER_STATUSES, weights=[70, 20, 10])[0],
            "payment_method":  random.choices(
                                   PAYMENT_METHODS,
                                   weights=[35, 20, 15, 10, 12, 8]
                               )[0],
            "total_amount":    total,
            "discount_amount": discount,
            "delivery_city":   random.choice(cities),
        })
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(RAW_DIR, "orders.csv"), index=False)
    print(f"    ✔ orders.csv — {len(df)} rows")
    return df


# ─────────────────────────────────────────────────────────────────────────────
# 6. REVIEWS  (8 000 rows)
# ─────────────────────────────────────────────────────────────────────────────
def generate_reviews(users_df, products_df, n=8000):
    print("  Generating reviews …")
    user_ids    = users_df["user_id"].tolist()
    product_ids = products_df["product_id"].tolist()

    positive_texts = [
        "Great product! Highly recommend.",
        "Excellent quality and fast delivery.",
        "Worth every rupee. Very happy with the purchase.",
        "Amazing product. Will buy again.",
        "Good value for money. Satisfied.",
    ]
    neutral_texts = [
        "Decent product. Nothing extraordinary.",
        "Okay product. Met my expectations.",
        "Average quality. Price could be lower.",
        "Neither good nor bad. Just okay.",
    ]
    negative_texts = [
        "Disappointed. Quality is very poor.",
        "Not worth the money. Don't buy.",
        "Product broke within a week. Terrible.",
        "Terrible experience. Bad quality.",
        "Would not recommend. Very unsatisfied.",
    ]

    rows = []
    for i in range(1, n + 1):
        rating = random.choices([1, 2, 3, 4, 5], weights=[5, 10, 15, 35, 35])[0]
        if rating >= 4:
            text      = random.choice(positive_texts)
            sentiment = "Positive"
        elif rating == 3:
            text      = random.choice(neutral_texts)
            sentiment = "Neutral"
        else:
            text      = random.choice(negative_texts)
            sentiment = "Negative"
        rows.append({
            "review_id":   f"R{i:05d}",
            "user_id":     random.choice(user_ids),
            "product_id":  random.choice(product_ids),
            "review_date": random_date().strftime("%Y-%m-%d"),
            "rating":      rating,
            "review_text": text,
            "sentiment":   sentiment,
        })
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(RAW_DIR, "reviews.csv"), index=False)
    print(f"    ✔ reviews.csv — {len(df)} rows")
    return df


# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\n🚀 Generating Flipkart-style synthetic demo data …\n")
    users    = generate_users()
    products = generate_products()
    sessions = generate_sessions(users)
    events   = generate_events(users, sessions, products)
    orders   = generate_orders(users)
    reviews  = generate_reviews(users, products)
    print("\n✅  All raw CSV files saved to data/raw/\n")
