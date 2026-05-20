import pandas as pd

DISCOUNT_TIERS = ["0%", "1-10%", "11-20%", "20%+"]


def _sep(width: int) -> str:
    return "─" * width


def _money(val: float) -> str:
    if pd.isna(val):
        return "N/A"
    return f"-${abs(val):,.2f}" if val < 0 else f"${val:,.2f}"


def _pct(val: float) -> str:
    if pd.isna(val):
        return "N/A"
    return f"{val:.1f}%"


def print_profitability(df: pd.DataFrame, dimension: str, overall_margin: float) -> None:
    label = dimension.replace("_", " ").title()
    col_w = max(len(label), df[dimension].astype(str).str.len().max()) + 2
    width = col_w + 32
    sep = _sep(width)

    print(f"\nProfitability by {dimension}")
    print(sep)
    print(f"{label:<{col_w}} {'Total Profit':>14}  {'Margin %':>8}")
    print(sep)

    for _, row in df.iterrows():
        flag = "  (!)" if row["total_profit"] < 0 else ""
        print(
            f"{str(row[dimension]):<{col_w}} {_money(row['total_profit']):>14}  {_pct(row['margin_pct']):>8}{flag}"
        )

    print(sep)
    print(f"Overall profit margin: {_pct(overall_margin)}")


def print_discount_impact(
    tier_df: pd.DataFrame,
    category_df: pd.DataFrame,
    threshold: str | None,
) -> None:
    width = 50
    sep = _sep(width)

    print("\nAverage Profit by Discount Tier")
    print(sep)
    print(f"{'Tier':<10} {'Avg Profit':>12}  {'Orders':>7}")
    print(sep)

    for _, row in tier_df.iterrows():
        flag = "  (!)" if not pd.isna(row["avg_profit"]) and row["avg_profit"] < 0 else ""
        print(
            f"{row['discount_tier']:<10} {_money(row['avg_profit']):>12}  {int(row['order_count']):>7}{flag}"
        )

    print(sep)
    if threshold:
        print(f"Profit turns negative at: {threshold} discount tier")
    else:
        print("Profit remains positive across all discount tiers.")

    pivot = (
        category_df.pivot(index="category", columns="discount_tier", values="avg_profit")
        .reindex(columns=DISCOUNT_TIERS)
    )

    cat_col_w = max(len("Category"), pivot.index.astype(str).str.len().max()) + 2
    tier_col_w = 12
    pivot_width = cat_col_w + tier_col_w * len(DISCOUNT_TIERS)
    pivot_sep = _sep(pivot_width)

    print(f"\nAverage Profit by Category and Discount Tier")
    print(pivot_sep)
    header = f"{'Category':<{cat_col_w}}" + "".join(f"{t:>{tier_col_w}}" for t in DISCOUNT_TIERS)
    print(header)
    print(pivot_sep)

    for category, row in pivot.iterrows():
        line = f"{str(category):<{cat_col_w}}"
        for tier in DISCOUNT_TIERS:
            line += f"{_money(row[tier]):>{tier_col_w}}"
        print(line)

    print(pivot_sep)


def print_velocity(df: pd.DataFrame, threshold_days: int) -> None:
    ship_w = max(len("Ship Mode"), df["ship_mode"].astype(str).str.len().max()) + 2
    reg_w = max(len("Region"), df["region"].astype(str).str.len().max()) + 2
    width = ship_w + reg_w + 42
    sep = _sep(width)

    print(f"\nDays to Ship by Ship Mode and Region  (flag: > {threshold_days} days)")
    print(sep)
    print(
        f"{'Ship Mode':<{ship_w}} {'Region':<{reg_w}} {'Avg Days':>9}  {'Total Sales':>12}  {'Orders':>7}"
    )
    print(sep)

    for _, row in df.iterrows():
        flag = "  (!)" if row["flagged"] else ""
        print(
            f"{str(row['ship_mode']):<{ship_w}} {str(row['region']):<{reg_w}}"
            f" {row['avg_days']:>9.1f}  {_money(row['total_sales']):>12}  {int(row['order_count']):>7}{flag}"
        )

    print(sep)
    flagged = df["flagged"].sum()
    print(f"{flagged} of {len(df)} combinations exceed the {threshold_days}-day threshold.")
