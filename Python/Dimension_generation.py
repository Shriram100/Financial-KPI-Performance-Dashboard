import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

# =====================================================
# 1. CUSTOMERS TABLE (MESSY)
# =====================================================

N_CUSTOMERS = 3000

first_names = ["Arun","Priya","Rahul","Sneha","Vikram","Divya","Karthik","Meena","Rohit","Anjali"]
last_names = ["Kumar","Sharma","Iyer","Reddy","Nair","Gupta","Verma","Patel","Singh","Das"]

cities = [
    "Chennai","Bangalore","Mumbai","Delhi","Hyderabad",
    "Pune","Kolkata","Ahmedabad","Jaipur","Coimbatore"
]

segments = ["Consumer", "Corporate", "Home Office"]

customer_rows = []

for i in range(1, N_CUSTOMERS + 1):
    fname = random.choice(first_names)
    lname = random.choice(last_names)

    email_base = f"{fname.lower()}.{lname.lower()}{i}@gmail.com"

    # introduce messy emails
    email_styles = [
        email_base,
        email_base.upper(),
        f" {email_base} ",
    ]

    # some missing segments
    segment_value = random.choice(segments)
    if random.random() < 0.08:
        segment_value = None

    # messy city casing
    city_value = random.choice(cities)
    city_styles = [
        city_value,
        city_value.upper(),
        city_value.lower(),
        f" {city_value} ",
    ]

    customer_rows.append({
        "customer_id": f"C{str(i).zfill(5)}",
        "customer_name": f"{fname} {lname}",
        "email": random.choice(email_styles),
        "city": random.choice(city_styles),
        "segment": segment_value,
        "signup_date": pd.Timestamp("2021-01-01") + pd.Timedelta(days=random.randint(0, 900))
    })

customers_df = pd.DataFrame(customer_rows)

# duplicate emails issue
dup_idx = np.random.choice(customers_df.index, size=int(0.02 * N_CUSTOMERS), replace=False)
customers_df.loc[dup_idx, "email"] = customers_df.loc[dup_idx[0], "email"]

customers_df.to_csv("dim_customers_messy.csv", index=False)

print("✅ dim_customers_messy.csv created")


# =====================================================
# 2. PRODUCTS TABLE (MESSY)
# =====================================================

N_PRODUCTS = 200

categories = ["Electronics", "Furniture", "Clothing", "Grocery", "Accessories"]
subcats = ["Premium", "Standard", "Budget"]

product_rows = []

for i in range(1, N_PRODUCTS + 1):
    category = random.choice(categories)

    # category spelling issues
    category_styles = [
        category,
        category.upper(),
        category.lower(),
        category.replace("e", "3") if random.random() < 0.1 else category,
    ]

    cost_price = round(np.random.uniform(50, 5000), 2)

    # zero cost issue
    if random.random() < 0.03:
        cost_price = 0

    product_rows.append({
        "product_id": f"P{str(i).zfill(4)}",
        "product_name": f"Product_{i}",
        "category": random.choice(category_styles),
        "subcategory": random.choice(subcats),
        "standard_cost": cost_price
    })

products_df = pd.DataFrame(product_rows)

# extra spaces in product names
space_idx = np.random.choice(products_df.index, size=int(0.05 * N_PRODUCTS), replace=False)
products_df.loc[space_idx, "product_name"] = products_df.loc[space_idx, "product_name"] + " "

products_df.to_csv("dim_products_messy.csv", index=False)

print("✅ dim_products_messy.csv created")


# =====================================================
# 3. MONTHLY TARGETS TABLE (WIDE + MESSY)
# =====================================================

years = ["FY2023", "FY2024", "2024", "FY-2025"]  # mixed year labels

months = [
    "Jan","Feb","Mar","Apr","May","Jun",
    "Jul","Aug","Sep","Oct","Nov","Dec"
]

target_rows = []

for region in ["North", "South", "East", "West"]:
    for yr in years:
        row = {
            "region": region,
            "year_label": yr
        }

        for m in months:
            value = round(np.random.uniform(200000, 800000), 0)

            # introduce blanks
            if random.random() < 0.1:
                value = None

            row[m] = value

        target_rows.append(row)

targets_df = pd.DataFrame(target_rows)

# messy region casing
targets_df["region"] = targets_df["region"].apply(
    lambda x: random.choice([x.lower(), x.upper(), f" {x} ", x])
)

targets_df.to_csv("fact_targets_messy_wide.csv", index=False)

print("✅ fact_targets_messy_wide.csv created")


# =====================================================
# 4. OPTIONAL REGION DIMENSION
# =====================================================

regions_df = pd.DataFrame({
    "region_key": [1,2,3,4],
    "region_name": ["North","South","East","West"]
})

regions_df.to_csv("dim_region_clean.csv", index=False)

print("✅ dim_region_clean.csv created")

print("\n🎉 All dimension tables generated successfully!")