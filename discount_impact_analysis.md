# Discount Impact Analysis

## Trigger

Use this mode when the user asks whether discounts are correlated with profit loss, or where discounting hurts most (e.g. which category or discount level is the problem).

---

## Steps

### 1. Run the analysis

This mode requires no extra arguments beyond the data path:

```
python analyze.py discount --data <path/to/SuperStore Data.xlsx>
```

Example:
```
python analyze.py discount --data "resources/SuperStore Data.xlsx"
```

### 2. Present the output

`analyze.py` prints two tables via `report.py`. Relay them to the user exactly as printed — do not reformat or summarize.

**Table 1 — Average Profit by Discount Tier:** shows average profit and order count for each of the four tiers (0%, 1–10%, 11–20%, 20%+). Tiers with negative average profit are flagged with `(!)`. The line below the table states the first tier where profit turns negative.

**Table 2 — Average Profit by Category and Discount Tier:** a category × tier breakdown showing where the damage is concentrated.

---

## Expected output shape

```
Average Profit by Discount Tier
──────────────────────────────────────────────────
Tier         Avg Profit   Orders
──────────────────────────────────────────────────
0%              $66.90     4798
1-10%           $96.06       94
11-20%          $24.74     3709
20%+           -$97.18     1393  (!)
──────────────────────────────────────────────────
Profit turns negative at: 20%+ discount tier

Average Profit by Category and Discount Tier
─────────────────────────────────────────────────────────────────
Category                   0%       1-10%      11-20%        20%+
─────────────────────────────────────────────────────────────────
Furniture              $69.54      $93.57      $11.52    -$100.51
Office Supplies        $41.71      $67.88      $17.28     -$69.32
Technology            $158.88     $416.04      $54.74    -$197.42
─────────────────────────────────────────────────────────────────
```

---

## Interpreting the results

Guide the user through the two key findings:

1. **Threshold:** the tier where average profit first turns negative is the actionable cutoff — discounts at or above this level are systematically destroying margin.
2. **Category breakdown:** the category with the steepest drop at the threshold tier is where discounting is most damaging and should be prioritised for policy review.

---

## Error conditions

- This mode has no variable arguments. If `analyze.py` exits with an error, it will be a data loading issue — report the error message to the user and refer them to the loader error handling guidance in `SKILL.md`.
