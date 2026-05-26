import streamlit as st
import pandas as pd
from datetime import datetime
from database import get_connection, create_tables
from products import model_options, price_map, charger_accessories, audio_devices, mobile_protection

# Setup
create_tables()
conn = get_connection()

st.set_page_config(layout="wide")
st.title("📱 Mobile Shop Sales System")

# ---------------------------
# 🔹 SIDEBAR - DATA ENTRY
# ---------------------------
st.sidebar.header("➕ Add New Sale")

brand = st.sidebar.selectbox("Brand", list(model_options.keys()))

# Select model
model = st.sidebar.selectbox("Model", model_options[brand])

price = price_map[model]
st.sidebar.write(f"💰 Price: ₹{price}")

discount_percent = st.sidebar.slider(
    "Discount on Phone (%)",
    min_value=0,
    max_value=50,
    step=1
)

# Quantity
quantity = st.sidebar.number_input("Quantity", min_value=1, step=1)

# Charger_Accessories 
st.sidebar.subheader("🔌 Charger Accessories")

charger_data = {}

for category, items in charger_accessories.items():

    st.sidebar.markdown(f"### {category}")

    for item, default_price in items.items():

        col1, col2 = st.sidebar.columns(2)

        qty = col1.number_input(
            f"{item} Qty",
            min_value=0,
            step=1,
            key=f"{item}_qty"
        )

        price = col2.number_input(
            f"{item} ₹",
            min_value=0,
            step=100,
            value=default_price,
            key=f"{item}_price"
        )

        if qty > 0:
            charger_data[item] = {
                "qty": qty,
                "price": price,
                "category": category   # 👈 IMPORTANT
            }

# Audio Devices 
st.sidebar.subheader("🎧 Audio Devices")

audio_data = {}

for category, items in audio_devices.items():

    st.sidebar.markdown(f"### {category}")

    for item, default_price in items.items():

        col1, col2 = st.sidebar.columns(2)

        qty = col1.number_input(
            f"{item} Qty",
            min_value=0,
            step=1,
            key=f"{item}_qty_audio"
        )

        price = col2.number_input(
            f"{item} ₹",
            min_value=0,
            step=100,
            value=default_price,
            key=f"{item}_price_audio"
        )

        if qty > 0:
            audio_data[item] = {
                "qty": qty,
                "price": price,
                "category": category   # Earphones & Headsets / Speakers
            }
# Protection_Accessories

st.sidebar.subheader("🛡️ Mobile Protection")

protection_data = {}

for category, items in mobile_protection.items():

    st.sidebar.markdown(f"### {category}")

    for item, default_price in items.items():

        col1, col2 = st.sidebar.columns(2)

        qty = col1.number_input(
            f"{item} Qty",
            min_value=0,
            step=1,
            key=f"{item}_qty_protect"
        )

        price = col2.number_input(
            f"{item} ₹",
            min_value=0,
            step=50,
            value=default_price,
            key=f"{item}_price_protect"
        )

        if qty > 0:
            protection_data[item] = {
                "qty": qty,
                "price": price,
                "category": category
            }

# 💰 Total Calculation
discount_amount = (price * discount_percent / 100)
discounted_price = price - discount_amount

phone_total = discounted_price * quantity

audio_total = sum([
    data["price"] * data["qty"]
    for data in audio_data.values()
])


charger_total = sum([
    data["price"] * data["qty"]
    for data in charger_data.values()
])

protection_total = sum([
    data["price"] * data["qty"]
    for data in protection_data.values()
])

total = phone_total + charger_total + audio_total + protection_total

total = phone_total + protection_total + charger_total + audio_total

# ✅ 👉 ADD BILL BREAKDOWN HERE
st.sidebar.write("### 🧾 Bill Breakdown")

# 📱 Phone
st.sidebar.write(f"📱 Phone: ₹{phone_total}")

# 🔌 Chargers
for item, data in charger_data.items():
    st.sidebar.write(
        f"🔌 {item} x{data['qty']} = ₹{data['price'] * data['qty']}"
    )

# 🎧 Audio Devices
for item, data in audio_data.items():
    st.sidebar.write(
        f"🎧 {item} x{data['qty']} = ₹{data['price'] * data['qty']}"
    )

# 🛡️ Protection Accessories
for item, data in protection_data.items():
    st.sidebar.write(
        f"🛡️ {item} x{data['qty']} = ₹{data['price'] * data['qty']}"
    )

# 💰 Final Total
st.sidebar.write("#### 🔌 Chargers")
st.sidebar.write("#### 🎧 Audio Devices")
st.sidebar.write("#### 📦 Accessories")
st.sidebar.write(f"💰 Total: ₹{total}")



# Payment
payment = st.sidebar.selectbox("Payment Method", ["UPI", "Card", "Cash"])

# ---------------------------
# 🔹 INSERT DATA
# ---------------------------
if st.sidebar.button("Add Sale"):

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor = conn.cursor()

    # ✅ 1. INSERT MAIN TRANSACTION
    cursor.execute('''
        INSERT INTO transactions (date_time, total_amount, payment_method)
        VALUES (?, ?, ?)
    ''', (now, total, payment))

    txn_id = cursor.lastrowid   # 🔥 MUST BE HERE

    # ✅ 2. INSERT PHONE
    cursor.execute('''
        INSERT INTO transaction_items (txn_id, item_name, category, price, quantity)
        VALUES (?, ?, ?, ?, ?)
    ''', (txn_id, model, "phone", price, quantity))

    # ✅ 3. INSERT CHARGERS
    for item, data in charger_data.items():
        cursor.execute('''
            INSERT INTO transaction_items (txn_id, item_name, category, price, quantity)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            txn_id,
            item,
            data["category"],
            data["price"],
            data["qty"]
        ))

    # ✅ 4. INSERT AUDIO
    for item, data in audio_data.items():
        cursor.execute('''
            INSERT INTO transaction_items (txn_id, item_name, category, price, quantity)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            txn_id,
            item,
            data["category"],
            data["price"],
            data["qty"]
        ))

    # ✅ 5. 👉 ADD YOUR PROTECTION CODE HERE
    for item, data in protection_data.items():
        cursor.execute('''
            INSERT INTO transaction_items (txn_id, item_name, category, price, quantity)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            txn_id,
            item,
            data["category"],
            data["price"],
            data["qty"]
        ))

    # ✅ 6. SAVE
    conn.commit()

    st.sidebar.success(f"✅ Bill Generated! ₹{total}")

# ---------------------------
# 🔹 LOAD DATA
# ---------------------------
df = pd.read_sql("SELECT * FROM transactions ORDER BY date_time DESC", conn)
items_df = pd.read_sql("SELECT * FROM transaction_items", conn)

# ---------------------------
# 🔹 KPI SECTION
# ---------------------------
col1, col2, col3 = st.columns(3)

col1.metric("💰 Total Revenue", f"₹{int(df['total_amount'].sum()):,}")
col2.metric("📦 Total Units Sold", int(items_df["quantity"].sum()))
col3.metric("🧾 Total Transactions", len(df))

# ---------------------------
# 🔹 CHARTS
# ---------------------------

# 📊 Brand / Model Performance (Phones only)
st.subheader("📊 Phone Sales Performance")

phone_df = items_df[items_df["category"] == "phone"]

model_sales = phone_df.groupby("item_name")["quantity"].sum().sort_values(ascending=False)

st.bar_chart(model_sales)

# 📊 Category Split
st.subheader("📊 Category Distribution")

category_sales = items_df.groupby("category")["price"].sum()

st.bar_chart(category_sales)

# 📈 Daily Sales Trend
st.subheader("📈 Daily Sales Trend")

df["date"] = pd.to_datetime(df["date_time"]).dt.date
daily_sales = df.groupby("date")["total_amount"].sum()

st.line_chart(daily_sales)

# ---------------------------
# 🔹 DATA TABLE
# ---------------------------
st.subheader("📋 Transactions")
st.dataframe(df, use_container_width=True)

st.subheader("📦 Transaction Items")
st.dataframe(items_df, use_container_width=True)