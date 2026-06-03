"""Cafe sales analysis.

Reads data/sales.csv, prints two summary tables, and saves two charts
into figures/. All chart labels are in English on purpose (the default
matplotlib fonts do not include Japanese glyphs).

Run it from the repository folder with the virtual environment active:

    python3 analyze.py
"""
import os

import matplotlib

# Use a non-interactive backend so this works even with no display
# (e.g. WSL2). This line must come before importing pyplot.
matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data", "sales.csv")
FIG_DIR = os.path.join(HERE, "figures")


def main():
    os.makedirs(FIG_DIR, exist_ok=True)

    df = pd.read_csv(DATA, parse_dates=["date"])
    df["month"] = df["date"].dt.strftime("%Y-%m")

    print("=" * 48)
    print(" Cafe sales analysis")
    print("=" * 48)
    print(f" rows read         : {len(df)}")
    print(f" period            : {df['month'].min()} .. {df['month'].max()}")
    print(f" products          : {df['product'].nunique()}")
    print(f" total revenue     : {df['revenue'].sum():,} JPY")
    print()

    # --- Summary 1: revenue by product -------------------------------------
    by_product = (
        df.groupby("product")["revenue"].sum().sort_values(ascending=False)
    )
    print("--- Revenue by product (sum over all months) ---")
    for name, value in by_product.items():
        print(f"  {name:<16} {value:>12,} JPY")
    print()

    # --- Summary 2: revenue by month ---------------------------------------
    by_month = df.groupby("month")["revenue"].sum()
    print("--- Revenue by month (first 6 rows) ---")
    for name, value in by_month.head(6).items():
        print(f"  {name}   {value:>12,} JPY")
    print("  ...")
    print()

    # --- Figure 1: revenue by product (bar) --------------------------------
    fig1, ax1 = plt.subplots(figsize=(8, 4.5))
    by_product.plot(kind="bar", ax=ax1, color="#7AA2F7")
    ax1.set_title("Total Revenue by Product")
    ax1.set_xlabel("Product")
    ax1.set_ylabel("Revenue (JPY)")
    ax1.tick_params(axis="x", rotation=30)
    fig1.tight_layout()
    out1 = os.path.join(FIG_DIR, "revenue_by_product.png")
    fig1.savefig(out1, dpi=120)

    # --- Figure 2: revenue by month (line) ---------------------------------
    fig2, ax2 = plt.subplots(figsize=(9, 4.5))
    by_month.plot(kind="line", ax=ax2, marker="o", color="#9ECE6A")
    ax2.set_title("Monthly Revenue Over Time")
    ax2.set_xlabel("Month")
    ax2.set_ylabel("Revenue (JPY)")
    ax2.tick_params(axis="x", rotation=60)
    fig2.tight_layout()
    out2 = os.path.join(FIG_DIR, "monthly_revenue.png")
    fig2.savefig(out2, dpi=120)

    print("Saved figures:")
    print(f"  {os.path.relpath(out1, HERE)}")
    print(f"  {os.path.relpath(out2, HERE)}")
    print()
    print("Done. Open the figures/ folder to view the charts.")


if __name__ == "__main__":
    main()
