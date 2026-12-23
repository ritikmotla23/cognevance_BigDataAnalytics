
import pandas as pd
import numpy as np
from pathlib import Path

rng = np.random.default_rng(42)

n = 100000

categories = [
    "Electronics", "Fashion", "Home & Kitchen",
    "Beauty", "Sports", "Books"
]

cities = [
    "Delhi", "Mumbai", "Bangalore", "Hyderabad",
    "Pune", "Chennai", "Kolkata", "Jaipur"
]

df = pd.DataFrame({
    "Order_ID": [f"ORD{i:06d}" for i in range(1, n + 1)],
    "Customer_ID": rng.integers(10001, 20001, n),
    "Order_Date": pd.Timestamp("2023-01-01") +
        pd.to_timedelta(rng.integers(0, 1096, n), unit="D"),
    "Category": rng.choice(categories, n),
    "City": rng.choice(cities, n),
    "Quantity": rng.integers(1, 6, n),
    "Unit_Price": rng.integers(200, 25000, n),
    "Discount": rng.choice([0, 5, 10, 15, 20, 25], n),
    "Payment_Method": rng.choice(
        ["UPI", "Credit Card", "Debit Card", "COD"], n
    ),
    "Customer_Rating": rng.choice(
        [1, 2, 3, 4, 5], n,
        p=[0.05, 0.10, 0.20, 0.35, 0.30]
    ),
    "Delivery_Days": rng.integers(1, 15, n)
})

df["Revenue"] = (
    df["Quantity"] * df["Unit_Price"] *
    (1 - df["Discount"] / 100)
).round(2)

df["Cost"] = (
    df["Quantity"] * df["Unit_Price"] *
    rng.uniform(0.50, 0.75, n)
).round(2)

df["Return_Status"] = np.where(
    rng.random(n) < (
        0.03 +
        0.15 * (df["Customer_Rating"] <= 2) +
        0.08 * (df["Delivery_Days"] > 10)
    ),
    "Returned", "Not Returned"
)

df["Net_Revenue"] = np.where(
    df["Return_Status"] == "Returned",
    0, df["Revenue"]
)

df["Profit"] = np.where(
    df["Return_Status"] == "Returned",
    -0.05 * df["Cost"],
    df["Revenue"] - df["Cost"]
).round(2)

output = Path(__file__).resolve().parents[1] / "data"
output.mkdir(exist_ok=True)

df.to_csv(output / "ecommerce_data.csv", index=False)

print("Dataset Generated Successfully!")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print(df.head())
