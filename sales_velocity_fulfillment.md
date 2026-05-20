# Sales Velocity & Fulfillment

## Trigger

Use this mode when the user asks which products or regions have high sales volume but slow shipping, or whether ship mode explains fulfillment delays.

---

## Steps

### 1. Determine the threshold

The default threshold is **4 days**. Use it unless the user explicitly asks for a different value.

### 2. Run the analysis

```
python analyze.py velocity --data <path/to/SuperStore Data.xlsx>
python analyze.py velocity --data <path/to/SuperStore Data.xlsx> --threshold <days>
```

Example with default threshold:
```
python analyze.py velocity --data "resources/SuperStore Data.xlsx"
```

Example with a custom threshold:
```
python analyze.py velocity --data "resources/SuperStore Data.xlsx" --threshold 3
```

### 3. Present the output

`analyze.py` prints a plain-text table via `report.py`. Relay it to the user exactly as printed — do not reformat or summarize.

The table is sorted from slowest to fastest average days-to-ship. Combinations where average days-to-ship exceeds the threshold are flagged with `(!)`. A summary line below the table states how many combinations are flagged out of the total.

---

## Expected output shape

```
Days to Ship by Ship Mode and Region  (flag: > 4 days)
───────────────────────────────────────────────────────────────────
Ship Mode        Region     Avg Days   Total Sales   Orders
───────────────────────────────────────────────────────────────────
Standard Class   West            5.1   $700,686.10     1882  (!)
Standard Class   Central         5.0   $317,090.28     1439  (!)
Standard Class   East            5.0   $403,684.60     1673  (!)
Standard Class   South           5.0   $326,873.29      974  (!)
Second Class     Central         3.3   $103,314.38      465
...
Same Day         South           0.0    $21,017.17       83
───────────────────────────────────────────────────────────────────
4 of 16 combinations exceed the 4-day threshold.
```

---

## Interpreting the results

Guide the user through the two key findings:

1. **Flagged combinations:** rows marked `(!)` are where slow shipping and meaningful sales volume overlap — these are the highest-priority fulfilment problems.
2. **Ship mode pattern:** if all flagged rows share the same ship mode, the issue is carrier/mode policy rather than regional operations. If flags are spread across modes within one region, the region itself is the bottleneck.

---

## Error conditions

- If the user supplies a non-integer `--threshold`, `analyze.py` will exit with an argument parsing error — ask the user to provide a whole number of days.
- If `analyze.py` exits with a data loading error, report the message to the user and refer them to the loader error handling guidance in `SKILL.md`.
