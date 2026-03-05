import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

# ----------------------------
# PARAMETERS
# ----------------------------
N_ROWS = 10000
START_DATE = datetime(2022, 1, 1)
END_DATE = datetime(2024, 12, 31)

# ----------------------------
# HELPER FUNCTIONS
# ----------------------------
def random_date(start, end):
    return start + timedelta(days=random.randint(0, (end - start).days))

def messy_date_format(dt):
    formats = [
        dt.strftime("%Y-%m-%d"),
        dt.strftime("%d/%m/%Y"),
        dt.strftime("%m-%d-%Y"),
        dt.strftime("%b %d, %Y"),
    ]
    return random.choice(formats)

def messy_currency(value):
    styles = [
        f"{value}",
        f"₹{value}",
        f"{value:,}",
        f" {value} ",
        f"₹{value:,}",
    ]
    return random.choice(styles)

def messy_region(region):
    styles = [
        region.lower(),
        region.upper(),
        region.title(),
        f" {region} ",
    ]
    return random.choice(styles)

# ----------------------------
# DIMENSION VALUES
# ----------------------------
regions = ["North", "South", "East", "West"]
channels = ["Online", "Store"]
payment_methods = ["Credit Card", "UPI", "Net Banking", "COD"]
order_statuses = ["Completed", "Returned", "Cancelled"]

product_ids = [f"P{str(i).zfill(4)}" for i in range(1, 201)]
customer_ids = [f"C{str(i).zfill(5)}" for i in range(1, 3001)]

# ----------------------------
# FACT TABLE GENERATION
# ----------------------------
data = []

for i in range(N_ROWS):
    order_date = random_date(START_DATE, END_DATE)
    ship_delay = random.randint(-3, 10)  # includes bad negative delays
    ship_date = order_date + timedelta(days=ship_delay)

    sales = round(np.random.uniform(100, 20000), 2)
    cost = round(sales * np.random.uniform(0.4, 0.9), 2)
    discount = round(np.random.uniform(0, 0.4), 2)

    status = random.choices(
        order_statuses,
        weights=[0.85, 0.10, 0.05],
        k=1
    )[0]

    # Inject negative revenue for returns
    if status == "Returned" and random.random() < 0.7:
        sales = -abs(sales)

    # Inject zero cost issues
    if random.random() < 0.02:
        cost = 0

    row = {
        "order_id": f"O{100000 + i}",
        "order_date": messy_date_format(order_date),
        "ship_date": messy_date_format(ship_date),
        "customer_id": random.choice(customer_ids),
        "product_id": random.choice(product_ids),
        "region": messy_region(random.choice(regions)),
        "sales_amount": messy_currency(sales),
        "cost_amount": messy_currency(cost),
        "discount_pct": discount,
        "channel": random.choice(channels),
        "payment_method": random.choice(payment_methods),
        "order_status": status,
    }

    data.append(row)

df = pd.DataFrame(data)

# ----------------------------
# INJECT DATA QUALITY ISSUES
# ----------------------------

# Null customer IDs
null_indices = np.random.choice(df.index, size=int(0.02 * N_ROWS), replace=False)
df.loc[null_indices, "customer_id"] = None

# Duplicate order IDs
dup_indices = np.random.choice(df.index, size=int(0.01 * N_ROWS), replace=False)
df.loc[dup_indices, "order_id"] = df.loc[dup_indices, "order_id"].values[0]

# Extra spaces in product_id
space_indices = np.random.choice(df.index, size=int(0.03 * N_ROWS), replace=False)
df.loc[space_indices, "product_id"] = df.loc[space_indices, "product_id"] + " "

# Future date errors
future_indices = np.random.choice(df.index, size=int(0.01 * N_ROWS), replace=False)
df.loc[future_indices, "order_date"] = "2035-01-01"

# ----------------------------
# SAVE FILE
# ----------------------------
df.to_csv("ugly_sales_transactions_10k.csv", index=False)

print("✅ Ugly dataset generated: ugly_sales_transactions_10k.csv")
print("Shape:", df.shape)
print("\nSample:")
print(df.head())