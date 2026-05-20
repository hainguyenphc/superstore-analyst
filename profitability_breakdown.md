# Profitability Breakdown

## Trigger

Use this mode when the user asks which category, sub-category, region, or segment is unprofitable and by how much.

---

## Steps

### 1. Identify the dimension

Extract the grouping dimension from the user's question. Valid values:

| User asks about | Dimension argument |
|---|---|
| category | `category` |
| sub-category / sub category | `sub_category` |
| region | `region` |
| segment | `segment` |

If the user's question does not map to one of the four dimensions above, reply:
> "Profitability breakdown supports these dimensions: category, sub-category, region, segment. Which would you like?"

### 2. Run the analysis

```
python analyze.py profitability --dimension <dimension> --data <path/to/SuperStore Data.xlsx>
```

Example:
```
python analyze.py profitability --dimension sub_category --data "resources/SuperStore Data.xlsx"
```

### 3. Present the output

`analyze.py` prints a plain-text table via `report.py`. Relay it to the user exactly as printed — do not reformat or summarize.

The table is ranked from most profitable to least profitable. Rows with negative total profit are marked with a `(!)` flag. The overall profit margin % is printed below the table.

---

## Expected output shape

```
Profitability by sub_category
─────────────────────────────────────────────────────
Sub Category         Total Profit    Margin %
─────────────────────────────────────────────────────
Copiers                $55,617.82      37.4%
Phones                 $44,515.73      12.7%
...
Tables                 -$17,725.48      -8.6%  (!)
Bookcases               -$3,472.56      -3.1%  (!)
─────────────────────────────────────────────────────
Overall profit margin: 12.5%
```

---

## Error conditions

- If `analyze.py` raises a `ValueError` about an unrecognized dimension, restate the valid options to the user.
- If the dataset has no rows for a given dimension value (e.g., no data for a region), that value will be absent from the table — note this to the user if they ask why something is missing.
