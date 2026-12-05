import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date, timedelta

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="FreshTrack | Food Inventory",
    page_icon="🥬",
    layout="wide"
)

# ---------------- DESIGN ----------------

st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #F7F9F6;
    color: #183B32;
}

/* Top navigation header */
[data-testid="stHeader"] {
    background-color: #F7F9F6;
    color: #183B32 !important;
}

/* Top navigation icons */
[data-testid="stHeader"] svg,
[data-testid="stToolbar"] svg {
    color: #183B32 !important;
    fill: currentColor !important;
    opacity: 1 !important;
}

/* Top navigation buttons */
[data-testid="stHeader"] button,
[data-testid="stToolbar"] button {
    color: #183B32 !important;
    opacity: 1 !important;
}

/* Icon hover effect */
[data-testid="stToolbar"] button:hover {
    background-color: #DCE7DF !important;
    border-radius: 8px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #183B32;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* Headings */
h1, h2, h3, h4, h5, h6 {
    color: #183B32 !important;
}

/* Main text, excluding alerts */
[data-testid="stMain"] p:not([data-testid="stAlert"] p),
[data-testid="stMain"] label {
    color: #183B32 !important;
}

/* Consistent alerts in light and dark mode */
.stApp [data-testid="stAlert"],
.stApp [data-testid="stAlertContainer"],
.stApp [data-testid="stAlert"] [role="alert"],
.stApp [data-testid="stAlert"] [data-baseweb="notification"] {
    background-color: #E8F0E9 !important;
    border-radius: 10px !important;
    color: #183B32 !important;
}

/* Force readable alert text */
.stApp [data-testid="stAlert"] *,
.stApp [data-testid="stAlertContainer"] * {
    color: #183B32 !important;
}

/* Dashboard metric cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #DCE7DF;
    box-shadow: 0 2px 8px rgba(24,59,50,0.06);
}

/* Metric labels and numbers */
[data-testid="stMetricLabel"] *,
[data-testid="stMetricValue"] * {
    color: #183B32 !important;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button,
.stFormSubmitButton > button {
    background-color: #285C49;
    color: #FFFFFF !important;
    border: none;
    border-radius: 8px;
}

.stButton > button:hover,
.stDownloadButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #183B32;
    color: #FFFFFF !important;
}

/* Dividers */
hr {
    border-color: #DCE7DF !important;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SAMPLE DATA ----------------
if "inventory" not in st.session_state:
    st.session_state.inventory = pd.DataFrame([
        {"Ingredient": "Tomatoes", "Category": "Vegetables", "Quantity": 2, "Unit": "kg", "Minimum": 5, "Price": 40, "Expiry": date.today() + timedelta(days=5)},
        {"Ingredient": "Rice", "Category": "Grains", "Quantity": 25, "Unit": "kg", "Minimum": 10, "Price": 65, "Expiry": date.today() + timedelta(days=120)},
        {"Ingredient": "Milk", "Category": "Dairy", "Quantity": 3, "Unit": "L", "Minimum": 8, "Price": 60, "Expiry": date.today() + timedelta(days=2)},
        {"Ingredient": "Chicken", "Category": "Meat", "Quantity": 0, "Unit": "kg", "Minimum": 5, "Price": 240, "Expiry": date.today() + timedelta(days=1)},
        {"Ingredient": "Onions", "Category": "Vegetables", "Quantity": 12, "Unit": "kg", "Minimum": 5, "Price": 35, "Expiry": date.today() + timedelta(days=15)},
        {"Ingredient": "Paneer", "Category": "Dairy", "Quantity": 4, "Unit": "kg", "Minimum": 3, "Price": 320, "Expiry": date.today() - timedelta(days=1)},
        {"Ingredient": "Cooking Oil", "Category": "Other", "Quantity": 10, "Unit": "L", "Minimum": 4, "Price": 150, "Expiry": date.today() + timedelta(days=90)},
        {"Ingredient": "Potatoes", "Category": "Vegetables", "Quantity": 18, "Unit": "kg", "Minimum": 8, "Price": 30, "Expiry": date.today() + timedelta(days=20)}
    ])

if "waste" not in st.session_state:
    st.session_state.waste = []

df = st.session_state.inventory

def get_status(row):
    if row["Expiry"] < date.today():
        return "Expired"
    elif row["Quantity"] <= 0:
        return "Out of stock"
    elif row["Quantity"] <= row["Minimum"]:
        return "Low stock"
    elif (row["Expiry"] - date.today()).days <= 3:
        return "Expiring soon"
    return "Available"

def status_color(status):
    colors = {
        "Expired": "⚫️",
        "Out of stock": "🔴",
        "Low stock": "🟠",
        "Expiring soon": "🟡",
        "Available": "🟢"
    }
    return colors.get(status, "")

df["Status"] = df.apply(get_status, axis=1)
df["Stock Value"] = df["Quantity"] * df["Price"]

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("# 🥬 FreshTrack")
    st.caption("SMART FOOD INVENTORY")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Dashboard", "Inventory", "Expiry Tracker", "Alerts", "Reports"]
    )

    st.divider()
    st.caption("Restaurant Management System")
    st.caption("Prototype Version 1.0")

# ---------------- DASHBOARD ----------------
if page == "Dashboard":
    st.title("Good food. Less waste.")
    st.write("Welcome to your restaurant inventory overview.")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Ingredients", len(df))
    c2.metric("Low Stock Items", int((df["Status"] == "Low stock").sum()))
    c3.metric("Expiring Soon", int((df["Status"] == "Expiring soon").sum()))
    c4.metric("Inventory Value", f"₹{df['Stock Value'].sum():,.0f}")

    st.divider()

    left, right = st.columns([1.5, 1])

    with left:
        st.subheader("Current Inventory")
        display = df[["Ingredient", "Quantity", "Unit", "Expiry", "Status"]].copy()
        display["Status"] = display["Status"].apply(
            lambda x: status_color(x) + " " + x
        )
        st.dataframe(display, use_container_width=True, hide_index=True)


    with right:
        st.subheader("Inventory by Category")

        category_data = df.groupby("Category")["Quantity"].sum().reset_index()

        fig = px.pie(
            category_data,
            names="Category",
            values="Quantity",
            hole=0.55,
            color="Category",
            color_discrete_map={
                "Meat": "#FF4545",
                "Vegetables": "#008000",
                "Dairy": "#87CEEB",
                "Grains": "#C4A35A",
                "Fruits": "#FFA500",
                "Other": "#D3D3D3"
            }
        )

        fig.update_traces(
            marker=dict(
                line=dict(color="#183B32", width=1.5)
            )
        )

        fig.update_layout(
            paper_bgcolor="#F7F9F6",
            plot_bgcolor="#F7F9F6",
            font=dict(color="#183B32"),
            margin=dict(t=10, b=10, l=5, r=5),
            showlegend=True
        )

        st.plotly_chart(fig, use_container_width=True, theme=None)



    st.subheader("Attention Required")
    alerts = df[df["Status"] != "Available"]

    if alerts.empty:
        st.success("All ingredients are in good condition!")
    else:
        for _, row in alerts.iterrows():
            st.warning(
                f"{row['Ingredient']}: {row['Status']} "
                f"({row['Quantity']} {row['Unit']} available)"
            )

# ---------------- INVENTORY ----------------
elif page == "Inventory":
    st.title("Ingredient Inventory")
    st.write("Manage your restaurant's ingredients and stock levels.")

    with st.expander("➕ Add New Ingredient", expanded=False):
        with st.form("add_ingredient"):
            col1, col2 = st.columns(2)

            name = col1.text_input("Ingredient Name")
            category = col2.selectbox(
                "Category",
                ["Vegetables", "Fruits", "Dairy", "Meat", "Grains", "Other"]
            )
            quantity = col1.number_input("Quantity", min_value=0.0, step=1.0)
            unit = col2.selectbox("Unit", ["kg", "g", "L", "ml", "pieces", "packets"])
            minimum = col1.number_input("Minimum Stock Level", min_value=0.0, step=1.0)
            price = col2.number_input("Price per Unit (₹)", min_value=0.0, step=5.0)
            expiry = st.date_input("Expiry Date", value=date.today() + timedelta(days=7))

            submitted = st.form_submit_button("Add Ingredient")

            if submitted:
                if not name.strip():
                    st.error("Please enter an ingredient name.")
                elif name.strip().lower() in df["Ingredient"].str.lower().values:
                    st.error("This ingredient already exists.")
                else:
                    new_row = pd.DataFrame([{
                        "Ingredient": name.strip(),
                        "Category": category,
                        "Quantity": quantity,
                        "Unit": unit,
                        "Minimum": minimum,
                        "Price": price,
                        "Expiry": expiry
                    }])
                    st.session_state.inventory = pd.concat(
                        [st.session_state.inventory, new_row],
                        ignore_index=True
                    )
                    st.success(f"{name} added successfully!")
                    st.rerun()

    st.subheader("All Ingredients")

    search = st.text_input("🔍 Search ingredients")
    filtered = df.copy()

    if search:
        filtered = filtered[
            filtered["Ingredient"].str.contains(search, case=False, na=False)
        ]

    st.dataframe(
        filtered[["Ingredient", "Category", "Quantity", "Unit", "Minimum", "Price", "Expiry", "Status"]],
        use_container_width=True,
        hide_index=True
    )

    st.divider()
    st.subheader("Update Stock")

    with st.form("update_stock"):
        names = df["Ingredient"].tolist()
        selected = st.selectbox("Select Ingredient", names)
        action = st.radio("Action", ["Add stock", "Record usage"], horizontal=True)
        amount = st.number_input("Quantity (use the ingredient's unit)", min_value=0.1, step=0.5)
        update = st.form_submit_button("Update Inventory")

        if update:
            idx = st.session_state.inventory.index[
                st.session_state.inventory["Ingredient"] == selected
            ][0]

            current = st.session_state.inventory.loc[idx, "Quantity"]

            if action == "Record usage" and amount > current:
                st.error("You cannot use more stock than is available.")
            else:
                if action == "Add stock":
                    st.session_state.inventory.loc[idx, "Quantity"] = current + amount
                    st.success("Stock added successfully!")
                else:
                    st.session_state.inventory.loc[idx, "Quantity"] = current - amount
                    st.success("Stock usage recorded!")
                st.rerun()

    with st.expander("🗑️ Remove Ingredient"):
        if not df.empty:
            remove_name = st.selectbox(
                "Choose ingredient to remove",
                df["Ingredient"].tolist(),
                key="remove_item"
            )
            if st.button("Delete Ingredient"):
                st.session_state.inventory = (
                    st.session_state.inventory[
                        st.session_state.inventory["Ingredient"] != remove_name
                    ].reset_index(drop=True)
                )
                st.success(f"{remove_name} removed.")
                st.rerun()

# ---------------- EXPIRY TRACKER ----------------
elif page == "Expiry Tracker":
    st.title("Expiry Tracker")
    st.write("Monitor ingredient freshness and prevent food wastage.")

    expired = df[df["Expiry"] < date.today()]
    soon = df[
        (df["Expiry"] >= date.today()) &
        (df["Expiry"] <= date.today() + timedelta(days=3))
    ]

    c1, c2 = st.columns(2)
    c1.metric("Expired Ingredients", len(expired))
    c2.metric("Expiring Within 3 Days", len(soon))

    st.subheader("⚫️ Expired Ingredients")
    if expired.empty:
        st.success("No expired ingredients.")
    else:
        st.dataframe(
            expired[["Ingredient", "Quantity", "Unit", "Expiry"]],
            use_container_width=True,
            hide_index=True
        )

    st.subheader("🟡 Expiring Soon")
    if soon.empty:
        st.success("No ingredients expiring within 3 days.")
    else:
        st.dataframe(
            soon[["Ingredient", "Quantity", "Unit", "Expiry"]],
            use_container_width=True,
            hide_index=True
        )

    st.subheader("All Expiry Dates")
    st.dataframe(
        df[["Ingredient", "Expiry", "Status"]].sort_values("Expiry"),
        use_container_width=True,
        hide_index=True
    )

# ---------------- ALERTS ----------------
elif page == "Alerts":
    st.title("Inventory Alerts")
    st.write("Important notifications requiring restaurant manager attention.")

    alert_items = df[df["Status"] != "Available"]

    if alert_items.empty:
        st.success("No active alerts.")
    else:
        for _, row in alert_items.iterrows():
            if row["Status"] in ["Expired", "Out of stock"]:
                st.error(
                    f"**{row['Ingredient']} — {row['Status']}**\n\n"
                    f"Current quantity: {row['Quantity']} {row['Unit']}"
                )
            elif row["Status"] == "Low stock":
                st.warning(
                    f"**{row['Ingredient']} — Low Stock**\n\n"
                    f"Available: {row['Quantity']} {row['Unit']} | "
                    f"Minimum: {row['Minimum']} {row['Unit']} | "
                    f"Suggested reorder: {max(0, 2 * row['Minimum'] - row['Quantity'])} {row['Unit']}"
                )
            else:
                st.info(
                    f"**{row['Ingredient']} — Expiring Soon**\n\n"
                    f"Expiry date: {row['Expiry']}"
                )

    st.divider()
    st.subheader("Purchase Recommendations")

    low = df[df["Quantity"] <= df["Minimum"]].copy()

    if low.empty:
        st.success("No purchases currently recommended.")
    else:
        low["Recommended Purchase"] = (
            2 * low["Minimum"] - low["Quantity"]
        ).clip(lower=0)

        st.dataframe(
            low[["Ingredient", "Quantity", "Minimum", "Recommended Purchase", "Unit"]],
            use_container_width=True,
            hide_index=True
        )

# ---------------- REPORTS ----------------
elif page == "Reports":
    st.title("Inventory Reports")
    st.write("Understand stock distribution, inventory value and food wastage.")

    c1, c2 = st.columns(2)
    c1.metric("Total Inventory Value", f"₹{df['Stock Value'].sum():,.2f}")
    c2.metric("Total Ingredients", len(df))

    st.divider()

    st.subheader("Stock Quantity by Ingredient")
   
    fig1 = px.bar(
        df,
        x="Ingredient",
        y="Quantity",
        color="Category",
        title="Current Ingredient Stock",
        color_discrete_map={
                "Meat": "#FF4545",
                "Vegetables": "#008000",
                "Dairy": "#87CEEB",
                "Grains": "#C4A35A",
                "Fruits": "#FFA500",
                "Other": "#D3D3D3"
            },
        hover_data=["Unit"]
    )

    fig1.update_traces(
        marker_line_color="#183B32",
        marker_line_width=1.5
    )

    fig1.update_layout(
        paper_bgcolor="#F7F9F6",
        plot_bgcolor="#F7F9F6",
        font=dict(color="#183B32"),
        xaxis=dict(showgrid=False),
        yaxis=dict(gridcolor="#DCE7DF")
    )

    
    st.plotly_chart(
        fig1,
        use_container_width=True,
        theme=None
    )

    st.subheader("Inventory Value by Category")

    value_data = df.groupby("Category")["Stock Value"].sum().reset_index()

    fig2 = px.bar(
        value_data,
        x="Category",
        y="Stock Value",
        color="Category",
        title="Estimated Inventory Value (₹)",
        color_discrete_map={
                "Meat": "#FF4545",
                "Vegetables": "#008000",
                "Dairy": "#87CEEB",
                "Grains": "#C4A35A",
                "Fruits": "#FFA500",
                "Other": "#D3D3D3"
            }
    )

    fig2.update_traces(
        marker_line_color="#183B32",
        marker_line_width=1.5
    )

    fig2.update_layout(
        paper_bgcolor="#F7F9F6",
        plot_bgcolor="#F7F9F6",
        font=dict(color="#183B32"),
        xaxis=dict(showgrid=False),
        yaxis=dict(gridcolor="#DCE7DF")
    )

    st.plotly_chart(
        fig2,
        use_container_width=True,
        theme=None
    )

    st.subheader("Inventory Summary")
    report = df[[
        "Ingredient", "Category", "Quantity", "Unit",
        "Expiry", "Status", "Stock Value"
    ]].copy()

    st.dataframe(report, use_container_width=True, hide_index=True)

    csv = report.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Download Inventory Report (CSV)",
        data=csv,
        file_name="FreshTrack_Inventory_Report.csv",
        mime="text/csv"
    )

# ---------------- FOOTER ----------------
st.divider()
st.caption(
    "FreshTrack | Smart Food Inventory Management System | "
    "MIS Prototype • Sample Data"
)
