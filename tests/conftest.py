import pandas as pd
import pytest


ORDER_DATE = pd.Timestamp("2023-01-01")
SHIP_DATES = {
    "Standard Class": pd.Timestamp("2023-01-06"),  # 5 days
    "First Class":    pd.Timestamp("2023-01-03"),  # 2 days
    "Same Day":       pd.Timestamp("2023-01-01"),  # 0 days
}

# 20 rows: all 4 discount tiers, all 4 dimensions, known profit totals
# Category totals:  Furniture=-73, Technology=223, Office Supplies=30  (total=180)
# Overall margin:   180/3000 = 6.0%
# Discount avgs:    0%=162/7, 1-10%=87/4, 11-20%=41/4, 20%+=-110/5=-22.0
# Velocity:         Standard Class=5 days (flagged >4), First Class=2, Same Day=0
_ROWS = [
    # category            sub_category   region    segment       sales  disc   profit  ship_mode
    ("Furniture",       "Tables",       "East",    "Consumer",    200, 0.00,  -20, "Standard Class"),
    ("Furniture",       "Chairs",       "West",    "Corporate",   100, 0.00,   15, "Standard Class"),
    ("Technology",      "Phones",       "East",    "Consumer",    300, 0.00,   60, "First Class"),
    ("Technology",      "Phones",       "West",    "Corporate",   250, 0.05,   50, "First Class"),
    ("Office Supplies", "Paper",        "Central", "Home Office",  80, 0.15,   10, "Same Day"),
    ("Office Supplies", "Binders",      "South",   "Consumer",     50, 0.30,  -15, "Same Day"),
    ("Furniture",       "Tables",       "West",    "Corporate",   180, 0.30,  -25, "Standard Class"),
    ("Technology",      "Accessories",  "Central", "Consumer",    150, 0.05,   30, "First Class"),
    ("Office Supplies", "Paper",        "South",   "Corporate",    60, 0.15,    8, "Same Day"),
    ("Furniture",       "Chairs",       "Central", "Home Office", 120, 0.30,  -10, "Standard Class"),
    ("Technology",      "Phones",       "South",   "Consumer",    200, 0.00,   40, "First Class"),
    ("Furniture",       "Tables",       "Central", "Corporate",   300, 0.30,  -40, "Same Day"),
    ("Office Supplies", "Binders",      "East",    "Home Office",  70, 0.00,   14, "Standard Class"),
    ("Technology",      "Accessories",  "South",   "Consumer",    120, 0.15,   18, "First Class"),
    ("Furniture",       "Chairs",       "South",   "Corporate",    90, 0.05,   12, "Same Day"),
    ("Office Supplies", "Paper",        "West",    "Home Office",  40, 0.00,    8, "Standard Class"),
    ("Technology",      "Phones",       "Central", "Corporate",   180, 0.30,  -20, "First Class"),
    ("Office Supplies", "Binders",      "West",    "Consumer",     60, 0.15,    5, "Same Day"),
    ("Furniture",       "Tables",       "South",   "Home Office", 250, 0.05,   -5, "Standard Class"),
    ("Technology",      "Accessories",  "East",    "Corporate",   200, 0.00,   45, "First Class"),
]


@pytest.fixture
def fixture_df():
    records = []
    for i, (cat, sub, region, seg, sales, disc, profit, ship) in enumerate(_ROWS, start=1):
        records.append({
            "row_id": i,
            "order_id": f"ORD-{i:04d}",
            "order_date": ORDER_DATE,
            "ship_date": SHIP_DATES[ship],
            "ship_mode": ship,
            "customer_id": f"CUST-{i:03d}",
            "customer_name": f"Customer {i}",
            "segment": seg,
            "country_region": "United States",
            "city": "New York",
            "state": "New York",
            "postal_code": "10001",
            "region": region,
            "product_id": f"PROD-{i:03d}",
            "category": cat,
            "sub_category": sub,
            "sales": float(sales),
            "quantity": 1,
            "discount": disc,
            "profit": float(profit),
        })
    return pd.DataFrame(records)
