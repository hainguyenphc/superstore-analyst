import argparse
import sys

import pandas as pd

import loader
import report

VALID_DIMENSIONS = {"category", "sub_category", "region", "segment"}
DISCOUNT_TIERS = ["0%", "1-10%", "11-20%", "20%+"]
DEFAULT_SHIP_THRESHOLD = 4


# ── analysis functions ────────────────────────────────────────────────────────

def profitability_breakdown(df: pd.DataFrame, dimension: str) -> tuple[pd.DataFrame, float]:
    if dimension not in VALID_DIMENSIONS:
        raise ValueError(
            f"Invalid dimension '{dimension}'. Valid options: {sorted(VALID_DIMENSIONS)}"
        )
    grouped = (
        df.groupby(dimension)
        .agg(total_profit=("profit", "sum"), total_sales=("sales", "sum"))
        .reset_index()
    )
    grouped["margin_pct"] = grouped["total_profit"] / grouped["total_sales"] * 100
    grouped = grouped.sort_values("total_profit", ascending=False).reset_index(drop=True)
    overall_margin = df["profit"].sum() / df["sales"].sum() * 100
    return grouped, overall_margin


def _assign_tier(discount: float) -> str:
    if discount == 0:
        return "0%"
    elif discount <= 0.10:
        return "1-10%"
    elif discount <= 0.20:
        return "11-20%"
    else:
        return "20%+"


def discount_impact(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, str | None]:
    df = df.copy()
    df["discount_tier"] = df["discount"].apply(_assign_tier)

    tier_summary = (
        df.groupby("discount_tier")
        .agg(avg_profit=("profit", "mean"), order_count=("profit", "count"))
        .reindex(DISCOUNT_TIERS)
        .reset_index()
    )
    tier_summary.rename(columns={"index": "discount_tier"}, inplace=True)

    threshold = next(
        (row["discount_tier"] for _, row in tier_summary.iterrows() if row["avg_profit"] < 0),
        None,
    )

    category_summary = (
        df.groupby(["category", "discount_tier"])
        .agg(avg_profit=("profit", "mean"))
        .reset_index()
    )

    return tier_summary, category_summary, threshold


def sales_velocity(
    df: pd.DataFrame, threshold_days: int = DEFAULT_SHIP_THRESHOLD
) -> tuple[pd.DataFrame, int]:
    df = df.copy()
    df["days_to_ship"] = (df["ship_date"] - df["order_date"]).dt.days

    summary = (
        df.groupby(["ship_mode", "region"])
        .agg(
            avg_days=("days_to_ship", "mean"),
            total_sales=("sales", "sum"),
            order_count=("days_to_ship", "count"),
        )
        .reset_index()
    )
    summary["avg_days"] = summary["avg_days"].round(1)
    summary["flagged"] = summary["avg_days"] > threshold_days
    summary = summary.sort_values("avg_days", ascending=False).reset_index(drop=True)
    return summary, threshold_days


# ── CLI ───────────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(prog="analyze.py")
    sub = parser.add_subparsers(dest="mode", required=True)

    p_prof = sub.add_parser("profitability", help="Profitability breakdown by dimension")
    p_prof.add_argument("--dimension", required=True, choices=sorted(VALID_DIMENSIONS))
    p_prof.add_argument("--data", required=True)

    p_disc = sub.add_parser("discount", help="Discount impact on profit")
    p_disc.add_argument("--data", required=True)

    p_vel = sub.add_parser("velocity", help="Sales velocity and fulfillment timing")
    p_vel.add_argument("--data", required=True)
    p_vel.add_argument("--threshold", type=int, default=DEFAULT_SHIP_THRESHOLD)

    args = parser.parse_args()

    try:
        df = loader.load(args.data)
    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    if args.mode == "profitability":
        result, overall_margin = profitability_breakdown(df, args.dimension)
        report.print_profitability(result, args.dimension, overall_margin)

    elif args.mode == "discount":
        tier_df, category_df, threshold = discount_impact(df)
        report.print_discount_impact(tier_df, category_df, threshold)

    elif args.mode == "velocity":
        summary, threshold_days = sales_velocity(df, args.threshold)
        report.print_velocity(summary, threshold_days)


if __name__ == "__main__":
    main()
