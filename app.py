"""
app.py
------
Flipkart-Style User Engagement & Sales Analytics Dashboard
Built with Streamlit + Plotly + SQLite (demo data only)

Pages:
  1. Executive Overview
  2. User Engagement Analysis
  3. Product Analytics
  4. Funnel & Drop-off Analysis
  5. Sales & Revenue Analysis
  6. Customer Retention

Run: streamlit run app.py
"""

import os
import sqlite3
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Flipkart Analytics Dashboard",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Load custom CSS ───────────────────────────────────────────────────────────
css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
if os.path.exists(css_path):
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ── Plotly dark template ──────────────────────────────────────────────────────
PLOTLY_TEMPLATE = "plotly_dark"
COLOR_PALETTE   = px.colors.qualitative.Vivid

# ─────────────────────────────────────────────────────────────────────────────
# Database helper
# ─────────────────────────────────────────────────────────────────────────────
DB_PATH = os.path.join(os.path.dirname(__file__), "database", "ecommerce_analytics.db")


@st.cache_resource
def get_connection():
    """Return a cached SQLite connection."""
    if not os.path.exists(DB_PATH):
        st.error(
            "⚠️  Database not found. Please run `python scripts/run_all.py` first."
        )
        st.stop()
    return sqlite3.connect(DB_PATH, check_same_thread=False)


@st.cache_data(ttl=300)
def query(sql: str, params=()) -> pd.DataFrame:
    """Execute a SQL query and return a DataFrame (cached for 5 min)."""
    conn = get_connection()
    return pd.read_sql_query(sql, conn, params=params)


# ─────────────────────────────────────────────────────────────────────────────
# Load base tables (cached)
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_data(ttl=300)
def load_all():
    users    = query("SELECT * FROM users")
    products = query("SELECT * FROM products")
    sessions = query("SELECT * FROM sessions")
    events   = query("SELECT * FROM events")
    orders   = query("SELECT * FROM orders")
    reviews  = query("SELECT * FROM reviews")

    # Convert date columns
    users["signup_date"]    = pd.to_datetime(users["signup_date"], errors="coerce")
    sessions["session_date"] = pd.to_datetime(sessions["session_date"], errors="coerce")
    events["event_date"]    = pd.to_datetime(events["event_date"],    errors="coerce")
    orders["order_date"]    = pd.to_datetime(orders["order_date"],    errors="coerce")
    reviews["review_date"]  = pd.to_datetime(reviews["review_date"],  errors="coerce")

    return users, products, sessions, events, orders, reviews


# Load data
users, products, sessions, events, orders, reviews = load_all()


# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🛒 Flipkart Analytics")
    st.markdown("*Flipkart-style e-commerce demo*")
    st.markdown("---")

    # ── Page selector ──────────────────────────────────────────────────────
    page = st.selectbox(
        "📊 Navigate to",
        [
            "🏠 Executive Overview",
            "👥 User Engagement",
            "📦 Product Analytics",
            "🔽 Funnel & Drop-off",
            "💰 Sales & Revenue",
            "🔁 Customer Retention",
        ],
        key="page_select",
    )

    st.markdown("---")
    st.markdown("### 🔧 Filters")

    # Date range filter
    min_date = orders["order_date"].min().date()
    max_date = orders["order_date"].max().date()
    date_range = st.date_input(
        "📅 Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
        key="date_range",
    )
    start_dt = pd.Timestamp(date_range[0])
    end_dt   = pd.Timestamp(date_range[1]) if len(date_range) > 1 else pd.Timestamp(max_date)

    # Category filter
    categories = ["All"] + sorted(products["category"].unique().tolist())
    sel_category = st.selectbox("🏷️ Category", categories, key="category_filter")

    # Device filter
    devices = ["All"] + sorted(sessions["device"].unique().tolist())
    sel_device = st.selectbox("📱 Device", devices, key="device_filter")

    # City filter
    cities = ["All"] + sorted(users["city"].unique().tolist())
    sel_city = st.selectbox("🏙️ City", cities, key="city_filter")

    # Membership filter
    memberships = ["All"] + sorted(users["membership_type"].unique().tolist())
    sel_membership = st.selectbox("⭐ Membership", memberships, key="membership_filter")

    st.markdown("---")
    st.markdown('<div class="footer">Built with ❤️ for Portfolio Demo</div>', unsafe_allow_html=True)


# ── Apply filters ─────────────────────────────────────────────────────────────
# 1. Filter Products first (Category-wise)
filtered_products = products.copy()
if sel_category != "All":
    filtered_products = products[products["category"] == sel_category]

# 2. Filter Users (City & Membership-wise)
filtered_users = users.copy()
if sel_city != "All":
    filtered_users = filtered_users[filtered_users["city"] == sel_city]
if sel_membership != "All":
    filtered_users = filtered_users[filtered_users["membership_type"] == sel_membership]

# 3. Filter Sessions (Date, Device & User-wise)
filtered_sessions = sessions[(sessions["session_date"] >= start_dt) & (sessions["session_date"] <= end_dt)]
if sel_device != "All":
    filtered_sessions = filtered_sessions[filtered_sessions["device"] == sel_device]
filtered_sessions = filtered_sessions[filtered_sessions["user_id"].isin(filtered_users["user_id"])]

# 4. Filter Events (Date, User, Session, Product-wise)
filtered_events = events[(events["event_date"] >= start_dt) & (events["event_date"] <= end_dt)]
filtered_events = filtered_events[filtered_events["user_id"].isin(filtered_users["user_id"])]
filtered_events = filtered_events[filtered_events["session_id"].isin(filtered_sessions["session_id"])]
if sel_category != "All":
    product_ids = set(filtered_products["product_id"])
    filtered_events = filtered_events[filtered_events["product_id"].isin(product_ids) | filtered_events["product_id"].isna()]

# 5. Filter Orders (Date, User, Device & Category-wise)
filtered_orders = orders[(orders["order_date"] >= start_dt) & (orders["order_date"] <= end_dt)]
filtered_orders = filtered_orders[filtered_orders["user_id"].isin(filtered_users["user_id"])]
if sel_device != "All":
    filtered_orders = filtered_orders[filtered_orders["user_id"].isin(filtered_sessions["user_id"])]
if sel_category != "All":
    cat_users = filtered_events[filtered_events["product_id"].isin(filtered_products["product_id"])]["user_id"].unique()
    filtered_orders = filtered_orders[filtered_orders["user_id"].isin(cat_users)]

# 6. Filter Reviews (User & Category-wise)
filtered_reviews = reviews[reviews["product_id"].isin(filtered_products["product_id"])]
filtered_reviews = filtered_reviews[filtered_reviews["user_id"].isin(filtered_users["user_id"])]


def insight(text: str):
    """Render a styled business insight box."""
    st.markdown(f'<div class="insight-box">💡 <b>Insight:</b> {text}</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# PAGE 1 — EXECUTIVE OVERVIEW
# ─────────────────────────────────────────────────────────────────────────────
if page == "🏠 Executive Overview":
    st.markdown('<div class="page-banner"><h1>🏠 Executive Overview</h1><p>Top-level KPIs and business health metrics</p></div>', unsafe_allow_html=True)

    delivered = filtered_orders[filtered_orders["order_status"] == "Delivered"]

    # ── KPI Metrics ──────────────────────────────────────────────────────────
    total_users    = len(filtered_users)
    total_sessions = len(filtered_sessions)
    total_orders   = len(filtered_orders)
    total_revenue  = delivered["revenue_after_discount"].sum()
    aov            = delivered["revenue_after_discount"].mean() if len(delivered) > 0 else 0

    unique_buyers  = filtered_orders["user_id"].nunique()
    unique_visitors = filtered_events["user_id"].nunique()
    conv_rate      = (unique_buyers / unique_visitors * 100) if unique_visitors > 0 else 0

    cart_users     = filtered_events[filtered_events["event_type"] == "add_to_cart"]["user_id"].nunique()
    paid_users     = filtered_events[filtered_events["event_type"] == "payment_success"]["user_id"].nunique()
    cart_abandon   = ((cart_users - paid_users) / cart_users * 100) if cart_users > 0 else 0

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("👥 Total Users",    f"{total_users:,}")
    c2.metric("🌐 Total Sessions", f"{total_sessions:,}")
    c3.metric("📦 Total Orders",   f"{total_orders:,}")
    c4.metric("💰 Total Revenue",  f"₹{total_revenue:,.0f}")

    c5, c6, c7, c8 = st.columns(4)
    c5.metric("🎯 Avg Order Value",   f"₹{aov:,.0f}")
    c6.metric("📈 Conversion Rate",   f"{conv_rate:.1f}%")
    c7.metric("🛒 Cart Abandonment",  f"{cart_abandon:.1f}%")
    c8.metric("⭐ Avg Rating",         f"{filtered_products['rating'].mean():.2f} / 5" if len(filtered_products) > 0 else "0.0 / 5")

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📈 Revenue Trend")
        rev_trend = (
            delivered.groupby(delivered["order_date"].dt.date)["revenue_after_discount"]
            .sum().reset_index()
        )
        rev_trend.columns = ["Date", "Revenue"]
        fig = px.area(rev_trend, x="Date", y="Revenue",
                      template=PLOTLY_TEMPLATE, color_discrete_sequence=["#58a6ff"])
        fig.update_layout(margin=dict(l=0,r=0,t=30,b=0))
        st.plotly_chart(fig, use_container_width=True)
        insight("Revenue shows consistent upward trends driven by high-season promotions and repeat buyers.")

    with col2:
        st.subheader("📦 Orders Trend")
        ord_trend = (
            filtered_orders.groupby(filtered_orders["order_date"].dt.date)["order_id"]
            .count().reset_index()
        )
        ord_trend.columns = ["Date", "Orders"]
        fig = px.bar(ord_trend, x="Date", y="Orders",
                     template=PLOTLY_TEMPLATE, color_discrete_sequence=["#f78166"])
        fig.update_layout(margin=dict(l=0,r=0,t=30,b=0))
        st.plotly_chart(fig, use_container_width=True)
        insight("Order volume peaks on weekends and during promotional periods.")

    col3, col4 = st.columns(2)

    with col3:
        if sel_category == "All":
            st.subheader("🏷️ Category-wise Revenue")
            cat_orders = (
                filtered_orders.merge(events[events["event_type"]=="payment_success"][["user_id","product_id"]], on="user_id", how="left")
                .merge(products[["product_id","category"]], on="product_id", how="left")
                .dropna(subset=["category"])
            )
            cat_rev = cat_orders.groupby("category")["revenue_after_discount"].sum().reset_index()
            cat_rev.columns = ["Category", "Revenue"]
            fig = px.pie(cat_rev, names="Category", values="Revenue",
                         template=PLOTLY_TEMPLATE, color_discrete_sequence=COLOR_PALETTE,
                         hole=0.4)
            fig.update_layout(margin=dict(l=0,r=0,t=30,b=0))
            st.plotly_chart(fig, use_container_width=True)
            insight("Mobiles and Electronics together account for the majority of platform revenue.")
        else:
            st.subheader(f"🏷️ Sub-Category Revenue: {sel_category}")
            cat_orders = (
                filtered_orders.merge(events[events["event_type"]=="payment_success"][["user_id","product_id"]], on="user_id", how="left")
                .merge(products[["product_id","sub_category","category"]], on="product_id", how="left")
                .dropna(subset=["category"])
            )
            cat_orders = cat_orders[cat_orders["category"] == sel_category]
            cat_rev = cat_orders.groupby("sub_category")["revenue_after_discount"].sum().reset_index()
            cat_rev.columns = ["Sub-Category", "Revenue"]
            fig = px.pie(cat_rev, names="Sub-Category", values="Revenue",
                         template=PLOTLY_TEMPLATE, color_discrete_sequence=COLOR_PALETTE,
                         hole=0.4)
            fig.update_layout(margin=dict(l=0,r=0,t=30,b=0))
            st.plotly_chart(fig, use_container_width=True)
            insight(f"Sub-category drill down reveals internal contribution splits within the {sel_category} department.")

    with col4:
        st.subheader("📱 Device-wise Sessions")
        dev_sess = filtered_sessions["device"].value_counts().reset_index()
        dev_sess.columns = ["Device", "Sessions"]
        fig = px.bar(dev_sess, x="Device", y="Sessions", color="Device",
                     template=PLOTLY_TEMPLATE, color_discrete_sequence=COLOR_PALETTE)
        fig.update_layout(margin=dict(l=0,r=0,t=30,b=0), showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        insight("Android leads session share, confirming mobile-first shopping behavior in India.")


# ─────────────────────────────────────────────────────────────────────────────
# PAGE 2 — USER ENGAGEMENT ANALYSIS
# ─────────────────────────────────────────────────────────────────────────────
elif page == "👥 User Engagement":
    st.markdown('<div class="page-banner"><h1>👥 User Engagement Analysis</h1><p>DAU, MAU, session behaviour and traffic</p></div>', unsafe_allow_html=True)

    # KPIs
    dau = filtered_events.groupby(filtered_events["event_date"].dt.date)["user_id"].nunique().mean()
    mau = filtered_events.groupby(filtered_events["event_date"].dt.to_period("M"))["user_id"].nunique().mean()
    avg_dur  = filtered_sessions["session_duration_minutes"].mean()
    avg_pages = filtered_sessions["pages_viewed"].mean()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("📅 Avg DAU",             f"{dau:,.0f}")
    c2.metric("📆 Avg MAU",             f"{mau:,.0f}")
    c3.metric("⏱️ Avg Session (min)",   f"{avg_dur:.1f}")
    c4.metric("📄 Avg Pages Viewed",    f"{avg_pages:.1f}")

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📅 DAU Trend")
        dau_trend = (
            filtered_events.groupby(filtered_events["event_date"].dt.date)["user_id"]
            .nunique().reset_index()
        )
        dau_trend.columns = ["Date", "DAU"]
        fig = px.line(dau_trend, x="Date", y="DAU",
                      template=PLOTLY_TEMPLATE, color_discrete_sequence=["#58a6ff"])
        fig.update_layout(margin=dict(l=0,r=0,t=30,b=0))
        st.plotly_chart(fig, use_container_width=True)
        insight("DAU is stable with periodic spikes corresponding to sales events and flash deals.")

    with col2:
        st.subheader("⏱️ Session Duration Trend")
        sess_dur = (
            filtered_sessions.groupby("session_date")["session_duration_minutes"]
            .mean().reset_index()
        )
        sess_dur.columns = ["Date", "Avg Duration (min)"]
        fig = px.line(sess_dur, x="Date", y="Avg Duration (min)",
                      template=PLOTLY_TEMPLATE, color_discrete_sequence=["#f78166"])
        fig.update_layout(margin=dict(l=0,r=0,t=30,b=0))
        st.plotly_chart(fig, use_container_width=True)
        insight("Session duration dips post-purchase suggest users leave quickly once they complete a transaction.")

    col3, col4 = st.columns(2)

    with col3:
        st.subheader("🌐 Traffic Source Engagement")
        ts = (
            filtered_sessions.groupby("traffic_source")
            .agg(Sessions=("session_id","count"), Avg_Pages=("pages_viewed","mean"))
            .reset_index()
        )
        fig = px.scatter(ts, x="Sessions", y="Avg_Pages", text="traffic_source", size="Sessions",
                         template=PLOTLY_TEMPLATE, color_discrete_sequence=COLOR_PALETTE)
        fig.update_traces(textposition="top center")
        fig.update_layout(margin=dict(l=0,r=0,t=30,b=0))
        st.plotly_chart(fig, use_container_width=True)
        insight("Referral traffic has the highest pages-per-session, indicating highly engaged users.")

    with col4:
        st.subheader("🏙️ City-wise Users")
        city_users = filtered_users["city"].value_counts().head(10).reset_index()
        city_users.columns = ["City", "Users"]
        fig = px.bar(city_users, x="Users", y="City", orientation="h",
                     template=PLOTLY_TEMPLATE, color_discrete_sequence=["#58a6ff"])
        fig.update_layout(yaxis=dict(autorange="reversed"), margin=dict(l=0,r=0,t=30,b=0))
        st.plotly_chart(fig, use_container_width=True)
        insight("Metro cities lead user registration, reflecting strong urban e-commerce adoption.")

    st.subheader("📱 Device-wise Avg Session Duration")
    dev_dur = (
        filtered_sessions.groupby("device")["session_duration_minutes"]
        .mean().reset_index()
    )
    dev_dur.columns = ["Device", "Avg Duration (min)"]
    fig = px.bar(dev_dur, x="Device", y="Avg Duration (min)", color="Device",
                 template=PLOTLY_TEMPLATE, color_discrete_sequence=COLOR_PALETTE)
    fig.update_layout(showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
    insight("Desktop users tend to spend more time per session, suggesting deeper product research.")


# ─────────────────────────────────────────────────────────────────────────────
# PAGE 3 — PRODUCT ANALYTICS
# ─────────────────────────────────────────────────────────────────────────────
elif page == "📦 Product Analytics":
    st.markdown('<div class="page-banner"><h1>📦 Product Analytics</h1><p>Views, revenue, ratings and brand performance</p></div>', unsafe_allow_html=True)

    filtered_products = products.copy()
    if sel_category != "All":
        filtered_products = products[products["category"] == sel_category]

    top_cat  = filtered_products["category"].value_counts().idxmax() if len(filtered_products) > 0 else "N/A"
    avg_rat  = filtered_products["rating"].mean()

    product_views = (
        filtered_events[filtered_events["event_type"] == "product_view"]["product_id"]
        .value_counts()
    )
    most_viewed_id = product_views.index[0] if len(product_views) > 0 else "N/A"
    most_viewed    = products[products["product_id"] == most_viewed_id]["product_name"].values
    most_viewed_name = most_viewed[0] if len(most_viewed) > 0 else "N/A"

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("📦 Total Products",     f"{len(filtered_products):,}")
    c2.metric("🏷️ Top Category",       top_cat)
    c3.metric("⭐ Avg Product Rating",  f"{avg_rat:.2f}")
    c4.metric("👁️ Most Viewed Product", most_viewed_name[:20] + "…")

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("👁️ Top 10 Products by Views")
        pv = (
            filtered_events[filtered_events["event_type"] == "product_view"]
            .merge(products[["product_id","product_name","category"]], on="product_id", how="left")
            .dropna(subset=["product_name"])
            .groupby(["product_id","product_name","category"])
            .size().reset_index(name="Views")
            .sort_values("Views", ascending=False)
            .head(10)
        )
        fig = px.bar(pv, x="Views", y="product_name", orientation="h", color="category",
                     template=PLOTLY_TEMPLATE, color_discrete_sequence=COLOR_PALETTE)
        fig.update_layout(yaxis=dict(autorange="reversed"), margin=dict(l=0,r=0,t=30,b=0))
        st.plotly_chart(fig, use_container_width=True)
        insight("Top viewed products are mainly from Mobiles & Electronics — high consideration categories.")

    with col2:
        st.subheader("💰 Top 10 Products by Revenue")
        pr = (
            filtered_events[filtered_events["event_type"] == "payment_success"]
            .merge(products[["product_id","product_name","price","category"]], on="product_id", how="left")
            .dropna(subset=["product_name"])
            .groupby(["product_id","product_name","category"])
            .agg(Revenue=("price","sum"), Purchases=("event_id","count"))
            .reset_index()
            .sort_values("Revenue", ascending=False)
            .head(10)
        )
        fig = px.bar(pr, x="Revenue", y="product_name", orientation="h", color="category",
                     template=PLOTLY_TEMPLATE, color_discrete_sequence=COLOR_PALETTE)
        fig.update_layout(yaxis=dict(autorange="reversed"), margin=dict(l=0,r=0,t=30,b=0))
        st.plotly_chart(fig, use_container_width=True)
        insight("High-ticket items like Appliances and Laptops drive most revenue despite fewer purchases.")

    col3, col4 = st.columns(2)

    with col3:
        if sel_category == "All":
            st.subheader("📂 Category-wise Product Views")
            cv = (
                filtered_events[filtered_events["event_type"] == "product_view"]
                .merge(products[["product_id","category"]], on="product_id", how="left")
                .dropna(subset=["category"])
                .groupby("category").size().reset_index(name="Views")
            )
            fig = px.pie(cv, names="category", values="Views",
                         template=PLOTLY_TEMPLATE, color_discrete_sequence=COLOR_PALETTE, hole=0.4)
            st.plotly_chart(fig, use_container_width=True)
            insight("Mobiles dominate product views — users browse phones frequently before purchasing.")
        else:
            st.subheader(f"📂 Sub-Category Product Views: {sel_category}")
            cv = (
                filtered_events[filtered_events["event_type"] == "product_view"]
                .merge(products[["product_id","sub_category","category"]], on="product_id", how="left")
                .dropna(subset=["category"])
                .groupby(["sub_category","category"]).size().reset_index(name="Views")
            )
            cv = cv[cv["category"] == sel_category]
            fig = px.pie(cv, names="sub_category", values="Views",
                         template=PLOTLY_TEMPLATE, color_discrete_sequence=COLOR_PALETTE, hole=0.4)
            st.plotly_chart(fig, use_container_width=True)
            insight(f"Sub-category product views breakdown within the {sel_category} category.")

    with col4:
        st.subheader("🏢 Brand-wise Avg Rating")
        br = (
            filtered_reviews.merge(products[["product_id","brand","category"]], on="product_id", how="left")
            .dropna(subset=["brand"])
            .groupby("brand")["rating"]
            .mean().reset_index()
            .sort_values("rating", ascending=False)
            .head(15)
        )
        br.columns = ["Brand", "Avg Rating"]
        fig = px.bar(br, x="Brand", y="Avg Rating", color="Avg Rating",
                     template=PLOTLY_TEMPLATE, color_continuous_scale="Blues")
        fig.update_layout(xaxis_tickangle=-30, margin=dict(l=0,r=0,t=30,b=0))
        st.plotly_chart(fig, use_container_width=True)
        insight("Brands with ratings above 4.0 have significantly higher repeat purchase rates.")


# ─────────────────────────────────────────────────────────────────────────────
# PAGE 4 — FUNNEL & DROP-OFF ANALYSIS
# ─────────────────────────────────────────────────────────────────────────────
elif page == "🔽 Funnel & Drop-off":
    st.markdown('<div class="page-banner"><h1>🔽 Funnel & Drop-off Analysis</h1><p>Track user journey from app open to payment</p></div>', unsafe_allow_html=True)

    # Define funnel steps in order
    funnel_steps = [
        ("app_open",       "App Open"),
        ("search",         "Search"),
        ("product_view",   "Product View"),
        ("add_to_cart",    "Add to Cart"),
        ("checkout_start", "Checkout Start"),
        ("payment_success","Payment Success"),
    ]

    # Count distinct users at each step
    funnel_data = []
    for event_type, label in funnel_steps:
        count = filtered_events[filtered_events["event_type"] == event_type]["user_id"].nunique()
        funnel_data.append({"Step": label, "Users": count})

    funnel_df = pd.DataFrame(funnel_data)

    # Calculate drop-off %
    funnel_df["Drop-off %"] = 0.0
    for i in range(1, len(funnel_df)):
        prev = funnel_df.loc[i-1, "Users"]
        curr = funnel_df.loc[i,   "Users"]
        if prev > 0:
            funnel_df.loc[i, "Drop-off %"] = round((prev - curr) / prev * 100, 1)

    # ── KPI Summary ───────────────────────────────────────────────────────────
    top_val    = funnel_df["Users"].iloc[0]
    bottom_val = funnel_df["Users"].iloc[-1]
    overall_conv = (bottom_val / top_val * 100) if top_val > 0 else 0
    biggest_drop_idx = funnel_df["Drop-off %"].idxmax()
    biggest_drop_step = funnel_df.loc[biggest_drop_idx, "Step"]

    c1, c2, c3 = st.columns(3)
    c1.metric("🚀 Top-of-Funnel Users",    f"{top_val:,}")
    c2.metric("✅ Converted Users",         f"{bottom_val:,}")
    c3.metric("📉 Overall Conversion",     f"{overall_conv:.1f}%")

    st.markdown("---")

    col1, col2 = st.columns([3, 2])

    with col1:
        st.subheader("🔽 Purchase Funnel")
        fig = go.Figure(go.Funnel(
            y=funnel_df["Step"].tolist(),
            x=funnel_df["Users"].tolist(),
            textinfo="value+percent initial",
            marker=dict(color=["#58a6ff","#3fb950","#f78166","#d2a8ff","#ffa657","#ff7b72"]),
        ))
        fig.update_layout(
            template=PLOTLY_TEMPLATE,
            margin=dict(l=0, r=0, t=40, b=0),
            height=420,
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("📋 Step-by-Step Details")
        st.dataframe(funnel_df.style.format({"Users": "{:,}", "Drop-off %": "{:.1f}%"}), use_container_width=True)

    insight(
        f"The biggest drop-off occurs at the <b>{biggest_drop_step}</b> step ({funnel_df.loc[biggest_drop_idx,'Drop-off %']:.1f}% drop). "
        f"Optimising this step — e.g. with UX improvements or targeted nudges — can significantly boost conversions."
    )

    st.subheader("📊 Drop-off % at Each Step")
    drop_fig = px.bar(
        funnel_df.iloc[1:],  # skip first step (no previous step)
        x="Step", y="Drop-off %", color="Drop-off %",
        template=PLOTLY_TEMPLATE,
        color_continuous_scale="Reds",
        text="Drop-off %",
    )
    drop_fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
    drop_fig.update_layout(margin=dict(l=0,r=0,t=40,b=0))
    st.plotly_chart(drop_fig, use_container_width=True)
    insight("Steps with >50% drop-off are critical focus areas for product and UX teams.")


# ─────────────────────────────────────────────────────────────────────────────
# PAGE 5 — SALES & REVENUE ANALYSIS
# ─────────────────────────────────────────────────────────────────────────────
elif page == "💰 Sales & Revenue":
    st.markdown('<div class="page-banner"><h1>💰 Sales & Revenue Analysis</h1><p>Monthly trends, payment mix and order status</p></div>', unsafe_allow_html=True)

    delivered  = filtered_orders[filtered_orders["order_status"] == "Delivered"]
    cancelled  = filtered_orders[filtered_orders["order_status"] == "Cancelled"]
    returned   = filtered_orders[filtered_orders["order_status"] == "Returned"]

    total_rev   = delivered["revenue_after_discount"].sum()
    gross_rev   = delivered["total_amount"].sum()
    discount    = delivered["discount_amount"].sum()

    c1, c2, c3 = st.columns(3)
    c1.metric("💰 Total Revenue (Net)",  f"₹{total_rev:,.0f}")
    c2.metric("📊 Gross Revenue",         f"₹{gross_rev:,.0f}")
    c3.metric("🎁 Discount Given",        f"₹{discount:,.0f}")

    c4, c5, c6 = st.columns(3)
    c4.metric("✅ Delivered Orders",   f"{len(delivered):,}")
    c5.metric("❌ Cancelled Orders",   f"{len(cancelled):,}")
    c6.metric("↩️ Returned Orders",    f"{len(returned):,}")

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📅 Monthly Revenue")
        mon_rev = (
            delivered.groupby("order_month")["revenue_after_discount"]
            .sum().reset_index()
        )
        mon_rev.columns = ["Month", "Revenue"]
        fig = px.bar(mon_rev, x="Month", y="Revenue", text_auto=".2s",
                     template=PLOTLY_TEMPLATE, color_discrete_sequence=["#3fb950"])
        fig.update_layout(margin=dict(l=0,r=0,t=30,b=0))
        st.plotly_chart(fig, use_container_width=True)
        insight("Revenue peaks in Q1 (Jan–Feb) driven by Republic Day sales and Valentine's Day promotions.")

    with col2:
        st.subheader("💳 Payment Method Distribution")
        pm = filtered_orders["payment_method"].value_counts().reset_index()
        pm.columns = ["Payment Method", "Orders"]
        fig = px.pie(pm, names="Payment Method", values="Orders",
                     template=PLOTLY_TEMPLATE, color_discrete_sequence=COLOR_PALETTE, hole=0.4)
        st.plotly_chart(fig, use_container_width=True)
        insight("UPI leads payment methods, reflecting India's digital payments revolution.")

    col3, col4 = st.columns(2)

    with col3:
        st.subheader("📦 Order Status Distribution")
        os_df = filtered_orders["order_status"].value_counts().reset_index()
        os_df.columns = ["Status", "Count"]
        fig = px.bar(os_df, x="Status", y="Count", color="Status",
                     template=PLOTLY_TEMPLATE,
                     color_discrete_map={
                         "Delivered": "#3fb950",
                         "Cancelled": "#f78166",
                         "Returned":  "#ffa657",
                     })
        fig.update_layout(showlegend=False, margin=dict(l=0,r=0,t=30,b=0))
        st.plotly_chart(fig, use_container_width=True)
        insight("A ~20% cancellation rate indicates room for improvement in product listing quality and delivery SLA.")

    with col4:
        st.subheader("🗺️ State-wise Revenue")
        st_rev = (
            delivered.merge(users[["user_id","state"]], on="user_id", how="left")
            .dropna(subset=["state"])
            .groupby("state")["revenue_after_discount"]
            .sum().reset_index()
            .sort_values("revenue_after_discount", ascending=False)
            .head(10)
        )
        st_rev.columns = ["State", "Revenue"]
        fig = px.bar(st_rev, x="State", y="Revenue",
                     template=PLOTLY_TEMPLATE, color_discrete_sequence=["#d2a8ff"])
        fig.update_layout(xaxis_tickangle=-30, margin=dict(l=0,r=0,t=30,b=0))
        st.plotly_chart(fig, use_container_width=True)
        insight("Maharashtra & Karnataka consistently lead revenue, supported by large urban user bases.")


# ─────────────────────────────────────────────────────────────────────────────
# PAGE 6 — CUSTOMER RETENTION
# ─────────────────────────────────────────────────────────────────────────────
# ── Customer Retention Page ──────────────────────────────────────────────────
elif page == "🔁 Customer Retention":
    st.markdown('<div class="page-banner"><h1>🔁 Customer Retention</h1><p>New vs returning users, repeat purchases and cohort analysis</p></div>', unsafe_allow_html=True)

    # New vs Returning: users with >1 order = returning (using filtered_orders)
    order_counts = filtered_orders.groupby("user_id")["order_id"].count()
    returning    = (order_counts > 1).sum()
    new_buyers   = (order_counts == 1).sum()
    repeat_rate  = (returning / len(order_counts) * 100) if len(order_counts) > 0 else 0

    c1, c2, c3 = st.columns(3)
    c1.metric("🆕 New Buyers",          f"{new_buyers:,}")
    c2.metric("🔁 Returning Buyers",    f"{returning:,}")
    c3.metric("📊 Repeat Purchase Rate", f"{repeat_rate:.1f}%")

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🆕 New vs Returning Buyers")
        nv_df = pd.DataFrame({
            "Type":  ["New Buyers", "Returning Buyers"],
            "Count": [new_buyers, returning],
        })
        fig = px.pie(nv_df, names="Type", values="Count",
                     template=PLOTLY_TEMPLATE,
                     color_discrete_map={"New Buyers": "#58a6ff", "Returning Buyers": "#3fb950"},
                     hole=0.45)
        st.plotly_chart(fig, use_container_width=True)
        insight("A healthy platform should see at least 30% returning buyers — this shows customer loyalty.")

    with col2:
        st.subheader("⭐ Membership-wise Retention")
        mem_ret = (
            filtered_orders.merge(filtered_users[["user_id","membership_type"]], on="user_id", how="left")
            .groupby("membership_type")["user_id"]
            .agg(lambda x: (x.value_counts() > 1).sum() / len(x) * 100 if len(x) > 0 else 0)
            .reset_index()
        )
        mem_ret.columns = ["Membership", "Retention %"]
        fig = px.bar(mem_ret, x="Membership", y="Retention %", color="Membership",
                     template=PLOTLY_TEMPLATE, color_discrete_sequence=COLOR_PALETTE)
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        insight("Platinum and Gold members have significantly higher retention, justifying loyalty program investments.")

    st.subheader("📅 Monthly Cohort-style Retention Table")
    # Build simple monthly active user table (using filtered_events)
    if len(filtered_events) > 0:
        monthly_users = (
            filtered_events.groupby("event_month")["user_id"]
            .nunique().reset_index()
        )
        monthly_users.columns = ["Month", "Active Users"]
        monthly_users["Retention %"] = (
            monthly_users["Active Users"] / monthly_users["Active Users"].iloc[0] * 100
        ).round(1)
        st.dataframe(monthly_users.style.format({"Active Users": "{:,}", "Retention %": "{:.1f}%"}), use_container_width=True)
    else:
        st.info("No active user event data found for the selected filter combinations.")
    insight("Tracking monthly cohort retention helps identify when users churn and design timely re-engagement campaigns.")

    st.subheader("📈 Repeat Purchase Users by Month")
    if len(filtered_orders) > 0:
        repeat_by_month = (
            filtered_orders[filtered_orders["order_status"] == "Delivered"]
            .groupby(["order_month","user_id"])
            .size().reset_index(name="cnt")
        )
        repeat_by_month = (
            repeat_by_month[repeat_by_month["cnt"] > 1]
            .groupby("order_month")["user_id"]
            .nunique().reset_index()
        )
        if len(repeat_by_month) > 0:
            repeat_by_month.columns = ["Month", "Repeat Buyers"]
            fig = px.area(repeat_by_month, x="Month", y="Repeat Buyers",
                          template=PLOTLY_TEMPLATE, color_discrete_sequence=["#d2a8ff"])
            fig.update_layout(margin=dict(l=0,r=0,t=30,b=0))
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No repeat buyers found for the selected filter combination.")
    else:
        st.info("No orders found for the selected filter combinations.")
    insight("Growing repeat buyers month-over-month is a strong signal of product-market fit and service satisfaction.")
