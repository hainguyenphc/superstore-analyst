---
name: superstore-analyst
description: "Analyzes SuperStore Data.xlsx to answer business questions across three modes: profitability breakdown by category/region/segment, discount impact on profit, and sales velocity with fulfillment timing."
---

# SuperStore Analyst Skill

## Before invoking any mode

1. Load the dataset by running `python loader.py` with the path to `SuperStore Data.xlsx`. If the file is missing, tell the user it is required and stop.
2. If `loader.py` raises a column validation error, report the missing columns to the user and stop.
3. If the user's question does not match any of the three supported modes below, tell the user the skill only supports profitability breakdown, discount impact analysis, and sales velocity & fulfillment — do not attempt an ad-hoc analysis.

## Analysis modes

| Task | Trigger | Guide |
|---|---|---|
| Profitability breakdown | User asks which of: category, sub-category, region, or segment is unprofitable and by how much | [profitability_breakdown.md](profitability_breakdown.md) |
| Discount impact analysis | User asks whether discounts correlate with profit loss, or where discounting hurts most | [discount_impact_analysis.md](discount_impact_analysis.md) |
| Sales velocity & fulfillment | User asks which products or regions have high sales volume but slow shipping | [sales_velocity_fulfillment.md](sales_velocity_fulfillment.md) |
