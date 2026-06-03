"""Generate the bundled sales.csv for the lecture 8 analysis repo.

Run once by the instructor to (re)create data/sales.csv.
Students do NOT run this; the CSV ships inside the repo.
A fixed seed keeps the data identical for everyone.
"""
import csv
import random
from datetime import date

random.seed(20260601)  # fixed -> everyone gets the same data and the same figures

# Five products. Base monthly demand + a seasonal pattern.
# "hot" items sell more in winter, "cold" items more in summer.
PRODUCTS = [
    # name,            unit_price, base_units, season  ("hot" / "cold" / "flat")
    ("Hot Coffee",      380, 320, "hot"),
    ("Iced Coffee",     420, 260, "cold"),
    ("Cafe Latte",      480, 240, "flat"),
    ("Herbal Tea",      400, 150, "hot"),
    ("Fruit Smoothie",  560, 180, "cold"),
]

# Seasonal multiplier by month (1=Jan ... 12=Dec). >1 = busier.
def season_factor(month, season):
    # winter months: Dec, Jan, Feb ; summer months: Jun, Jul, Aug
    winter = month in (12, 1, 2)
    summer = month in (6, 7, 8)
    if season == "hot":
        if winter:
            return 1.35
        if summer:
            return 0.80
        return 1.0
    if season == "cold":
        if summer:
            return 1.40
        if winter:
            return 0.75
        return 1.0
    return 1.0  # flat


rows = []
# 24 months: 2024-01 .. 2025-12
for year in (2024, 2025):
    for month in range(1, 13):
        for name, price, base, season in PRODUCTS:
            f = season_factor(month, season)
            noise = random.uniform(0.85, 1.15)
            units = int(round(base * f * noise))
            revenue = units * price
            rows.append({
                "date": date(year, month, 1).isoformat(),
                "product": name,
                "units": units,
                "unit_price": price,
                "revenue": revenue,
            })

with open("data/sales.csv", "w", newline="", encoding="utf-8") as fh:
    writer = csv.DictWriter(
        fh, fieldnames=["date", "product", "units", "unit_price", "revenue"]
    )
    writer.writeheader()
    writer.writerows(rows)

print(f"wrote data/sales.csv  ({len(rows)} rows)")
