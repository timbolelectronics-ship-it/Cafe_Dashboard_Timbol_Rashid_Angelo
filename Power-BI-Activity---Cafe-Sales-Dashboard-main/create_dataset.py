# -*- coding: utf-8 -*-
"""
Generates the 4 CSV files for the BrewPoint Cafe Sales Dashboard activity.

Star schema:
    orders (fact)  ->  branches, products, staff  (3 dimensions)

Run:  python create_dataset.py
Output: Cafe_branches.csv, Cafe_products.csv, Cafe_staff.csv, Cafe_orders.csv
"""

import csv
import os
import random
import datetime

random.seed(11)
HERE = os.path.dirname(os.path.abspath(__file__))


def write_csv(name, header, rows):
    path = os.path.join(HERE, name)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)
    print("wrote {0} ({1} rows)".format(name, len(rows)))


# ---------------------------------------------------------------- branches (8)
# branch_id, branch_name, city, region, latitude, longitude, opened_date
branches = [
    ("B01", "BrewPoint Quezon Ave", "Quezon City",     "NCR",                14.6760, 121.0437, "2021-03-15"),
    ("B02", "BrewPoint Ayala",      "Makati",          "NCR",                14.5547, 121.0244, "2021-06-10"),
    ("B03", "BrewPoint Ermita",     "Manila",          "NCR",                14.5995, 120.9842, "2022-01-20"),
    ("B04", "BrewPoint Ortigas",    "Pasig",           "NCR",                14.5764, 121.0851, "2022-05-05"),
    ("B05", "BrewPoint IT Park",    "Cebu City",       "Central Visayas",    10.3157, 123.8854, "2022-09-12"),
    ("B06", "BrewPoint Lanang",     "Davao City",      "Davao Region",        7.1907, 125.4553, "2023-02-18"),
    ("B07", "BrewPoint Smallville", "Iloilo City",     "Western Visayas",    10.7202, 122.5621, "2023-07-22"),
    ("B08", "BrewPoint Centrio",    "Cagayan de Oro",  "Northern Mindanao",   8.4542, 124.6319, "2024-01-10"),
]

# ---------------------------------------------------------------- products (15)
# product_id, product_name, category, price
products = [
    ("P01", "Americano",            "Coffee",     120),
    ("P02", "Cappuccino",           "Coffee",     150),
    ("P03", "Cafe Latte",           "Coffee",     160),
    ("P04", "Caramel Macchiato",    "Coffee",     175),
    ("P05", "Espresso",             "Coffee",     100),
    ("P06", "Hot Chocolate",        "Non-Coffee", 140),
    ("P07", "Strawberry Smoothie",  "Non-Coffee", 165),
    ("P08", "Matcha Latte",         "Non-Coffee", 170),
    ("P09", "Hot Green Tea",        "Tea",        110),
    ("P10", "Milk Tea Classic",     "Tea",        130),
    ("P11", "Butter Croissant",     "Pastry",      95),
    ("P12", "Chocolate Muffin",     "Pastry",     105),
    ("P13", "Cinnamon Roll",        "Pastry",     115),
    ("P14", "Ham & Cheese Sandwich","Snack",      145),
    ("P15", "Tuna Pie",             "Snack",       90),
]

# ---------------------------------------------------------------- staff (12)
# staff_id, staff_name, role, gender, hire_date
staff = [
    ("S01", "Liza Mangahas",   "Barista",    "F", "2021-04-01"),
    ("S02", "Paolo Rivera",    "Cashier",    "M", "2021-07-15"),
    ("S03", "Grace Tan",       "Supervisor", "F", "2021-03-20"),
    ("S04", "Mark Villanueva", "Barista",    "M", "2022-02-10"),
    ("S05", "Hannah Cruz",     "Shift Lead", "F", "2022-06-05"),
    ("S06", "Jerome Santos",   "Barista",    "M", "2022-09-18"),
    ("S07", "Bea Domingo",     "Cashier",    "F", "2023-01-12"),
    ("S08", "Carlo Aquino",    "Barista",    "M", "2023-03-25"),
    ("S09", "Diana Reyes",     "Supervisor", "F", "2023-08-08"),
    ("S10", "Kevin Lim",       "Barista",    "M", "2024-01-15"),
    ("S11", "Trisha Bautista", "Cashier",    "F", "2024-03-02"),
    ("S12", "Aaron Go",        "Shift Lead", "M", "2024-05-20"),
]

# ---------------------------------------------------------------- orders (fact)
price = {p[0]: p[3] for p in products}
branch_ids = [b[0] for b in branches]
product_ids = [p[0] for p in products]
staff_ids = [s[0] for s in staff]

# Slight weighting so charts look realistic (NCR busier; coffee sells more).
branch_weights = [22, 20, 14, 12, 10, 8, 7, 7]
product_weights = [12, 14, 13, 11, 8, 6, 5, 6, 4, 6, 5, 4, 3, 2, 1]
qty_choices = [1, 1, 1, 2, 2, 3, 4]

start = datetime.date(2025, 1, 1)
orders = []
for _ in range(180):
    day = start + datetime.timedelta(days=random.randint(0, 364))
    bid = random.choices(branch_ids, weights=branch_weights)[0]
    pid = random.choices(product_ids, weights=product_weights)[0]
    sid = random.choice(staff_ids)
    qty = random.choice(qty_choices)
    total = qty * price[pid]
    orders.append([day, bid, pid, sid, qty, total])

orders.sort(key=lambda r: r[0])                      # earliest first
order_rows = []
for i, r in enumerate(orders):
    order_rows.append([10001 + i, r[0].isoformat(), r[1], r[2], r[3], r[4], r[5]])

# ---------------------------------------------------------------- write files
write_csv("Cafe_branches.csv",
          ["branch_id", "branch_name", "city", "region", "latitude", "longitude", "opened_date"],
          branches)
write_csv("Cafe_products.csv",
          ["product_id", "product_name", "category", "price"],
          products)
write_csv("Cafe_staff.csv",
          ["staff_id", "staff_name", "role", "gender", "hire_date"],
          staff)
write_csv("Cafe_orders.csv",
          ["order_id", "order_date", "branch_id", "product_id", "staff_id", "quantity", "total"],
          order_rows)

print("Total sales:", sum(r[6] for r in order_rows))
