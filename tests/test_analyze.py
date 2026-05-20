import pytest
from pytest import approx
import analyze


# ── profitability breakdown ───────────────────────────────────────────────────

def test_profitability_invalid_dimension_raises(fixture_df):
    with pytest.raises(ValueError, match="Invalid dimension"):
        analyze.profitability_breakdown(fixture_df, "country")


def test_profitability_category_totals(fixture_df):
    result, _ = analyze.profitability_breakdown(fixture_df, "category")
    totals = result.set_index("category")["total_profit"]
    assert totals["Furniture"]       == approx(-73.0)
    assert totals["Technology"]      == approx(223.0)
    assert totals["Office Supplies"] == approx(30.0)


def test_profitability_sorted_descending(fixture_df):
    result, _ = analyze.profitability_breakdown(fixture_df, "category")
    profits = result["total_profit"].tolist()
    assert profits == sorted(profits, reverse=True)


def test_profitability_negative_rows_exist(fixture_df):
    result, _ = analyze.profitability_breakdown(fixture_df, "sub_category")
    assert (result["total_profit"] < 0).any()


def test_profitability_overall_margin(fixture_df):
    _, margin = analyze.profitability_breakdown(fixture_df, "category")
    assert margin == approx(6.0)  # 180 / 3000 * 100


def test_profitability_margin_per_dimension(fixture_df):
    result, _ = analyze.profitability_breakdown(fixture_df, "category")
    tech = result.set_index("category").loc["Technology"]
    assert tech["margin_pct"] == approx(223.0 / 1400.0 * 100)


def test_profitability_all_dimensions_covered(fixture_df):
    for dim in ("category", "sub_category", "region", "segment"):
        result, _ = analyze.profitability_breakdown(fixture_df, dim)
        assert len(result) > 0


# ── discount impact ───────────────────────────────────────────────────────────

def test_discount_tier_avg_profits(fixture_df):
    tier_df, _, _ = analyze.discount_impact(fixture_df)
    tiers = tier_df.set_index("discount_tier")["avg_profit"]
    assert tiers["0%"]     == approx(162 / 7)
    assert tiers["1-10%"]  == approx(87 / 4)
    assert tiers["11-20%"] == approx(41 / 4)
    assert tiers["20%+"]   == approx(-22.0)


def test_discount_tier_order(fixture_df):
    tier_df, _, _ = analyze.discount_impact(fixture_df)
    assert tier_df["discount_tier"].tolist() == ["0%", "1-10%", "11-20%", "20%+"]


def test_discount_threshold_identified(fixture_df):
    _, _, threshold = analyze.discount_impact(fixture_df)
    assert threshold == "20%+"


def test_discount_all_tiers_present(fixture_df):
    tier_df, _, _ = analyze.discount_impact(fixture_df)
    assert set(tier_df["discount_tier"]) == {"0%", "1-10%", "11-20%", "20%+"}


def test_discount_category_breakdown_present(fixture_df):
    _, category_df, _ = analyze.discount_impact(fixture_df)
    assert set(category_df["category"]) == {"Furniture", "Technology", "Office Supplies"}


def test_discount_order_count(fixture_df):
    tier_df, _, _ = analyze.discount_impact(fixture_df)
    counts = tier_df.set_index("discount_tier")["order_count"]
    assert counts["0%"]     == 7
    assert counts["1-10%"]  == 4
    assert counts["11-20%"] == 4
    assert counts["20%+"]   == 5


# ── sales velocity & fulfillment ─────────────────────────────────────────────

def test_velocity_days_to_ship_computed(fixture_df):
    result, _ = analyze.sales_velocity(fixture_df)
    row = result[(result["ship_mode"] == "Standard Class") & (result["region"] == "East")]
    assert row["avg_days"].iloc[0] == approx(5.0)


def test_velocity_same_day_is_zero(fixture_df):
    result, _ = analyze.sales_velocity(fixture_df)
    sd = result[result["ship_mode"] == "Same Day"]
    assert (sd["avg_days"] == 0.0).all()


def test_velocity_standard_class_flagged(fixture_df):
    result, _ = analyze.sales_velocity(fixture_df, threshold_days=4)
    flagged = result[result["flagged"]]
    assert set(flagged["ship_mode"]) == {"Standard Class"}


def test_velocity_first_class_not_flagged(fixture_df):
    result, _ = analyze.sales_velocity(fixture_df, threshold_days=4)
    fc = result[result["ship_mode"] == "First Class"]
    assert not fc["flagged"].any()


def test_velocity_custom_threshold(fixture_df):
    result, _ = analyze.sales_velocity(fixture_df, threshold_days=1)
    flagged_modes = set(result[result["flagged"]]["ship_mode"])
    assert "Standard Class" in flagged_modes
    assert "First Class"    in flagged_modes
    assert "Same Day"       not in flagged_modes


def test_velocity_sorted_descending(fixture_df):
    result, _ = analyze.sales_velocity(fixture_df)
    days = result["avg_days"].tolist()
    assert days == sorted(days, reverse=True)


def test_velocity_sales_aggregated(fixture_df):
    result, _ = analyze.sales_velocity(fixture_df)
    # Standard Class East: rows 1 (200) + 13 (70) = 270
    row = result[(result["ship_mode"] == "Standard Class") & (result["region"] == "East")]
    assert row["total_sales"].iloc[0] == approx(270.0)
