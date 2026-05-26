import pandas as pd
import random
from datetime import datetime, timedelta

def generate_sales(month=1):
    monthly_target = 1800000
    days = 30
    daily_target = monthly_target / days

    brand_distribution = {
        "Apple": 0.35,
        "Samsung": 0.30,
        "Xiaomi": 0.20,
        "OnePlus": 0.15
    }

    # Alternate month logic
    if month % 2 == 0:
        products = {
            "Apple": ["iPhone 16"],
            "Samsung": ["S24"],
            "Xiaomi": ["Mi 14"],
            "OnePlus": ["OnePlus 12"]
        }
    else:
        products = {
            "Apple": ["iPhone 15"],
            "Samsung": ["S23"],
            "Xiaomi": ["Redmi Note 13"],
            "OnePlus": ["OnePlus 11"]
        }

    prices = {
        "iPhone 15": 70000,
        "iPhone 16": 80000,
        "S23": 60000,
        "S24": 70000,
        "Redmi Note 13": 18000,
        "Mi 14": 30000,
        "OnePlus 11": 50000,
        "OnePlus 12": 60000
    }

    data = []
    start_date = datetime(2026, month, 1)

    for day in range(days):
        date = start_date + timedelta(days=day)

        for brand, percent in brand_distribution.items():
            revenue = daily_target * percent
            model = random.choice(products[brand])
            price = prices[model]

            qty = int(revenue / price)
            total = qty * price

            data.append([
                date.strftime("%Y-%m-%d"),
                brand,
                model,
                price,
                qty,
                total,
                random.choice(["UPI", "Card", "Cash"])
            ])

    df = pd.DataFrame(data, columns=[
        "date_time", "brand", "model",
        "price", "quantity", "total_amount", "payment_method"
    ])

    return df