# superstore-analyst

A Claude custom skill that answers business questions about the SuperStore dataset across three analysis modes: profitability breakdown, discount impact, and sales velocity & fulfillment.

---

## Prerequisites

- Python 3.10+
- `pyenv` with a virtual environment (the project was built against `3.10.20`, env name `claude`)
- The dataset file: `resources/SuperStore Data.xlsx`

---

## Setup

```bash
pyenv activate claude
pip install pandas openpyxl
```

Verify the dataset loads correctly:

```bash
python loader.py "resources/SuperStore Data.xlsx"
# Loaded 9,994 rows x 20 columns
```

---

## Usage

All output goes to stdout as plain text. The `--data` argument accepts any path to the xlsx file.

### Profitability Breakdown

Ranked table of total profit and margin % by a given dimension. Unprofitable entries are flagged with `(!)`.

```bash
python analyze.py profitability --dimension category    --data "resources/SuperStore Data.xlsx"
python analyze.py profitability --dimension sub_category --data "resources/SuperStore Data.xlsx"
python analyze.py profitability --dimension region      --data "resources/SuperStore Data.xlsx"
python analyze.py profitability --dimension segment     --data "resources/SuperStore Data.xlsx"
```

Valid dimensions: `category`, `sub_category`, `region`, `segment`.

### Discount Impact Analysis

Average profit at each discount tier (0%, 1–10%, 11–20%, 20%+), the threshold where profit turns negative, and a breakdown by category.

```bash
python analyze.py discount --data "resources/SuperStore Data.xlsx"
```

### Sales Velocity & Fulfillment

Average days-to-ship by ship mode and region, cross-referenced with sales volume. Combinations exceeding the threshold are flagged with `(!)`. Default threshold is 4 days.

```bash
python analyze.py velocity --data "resources/SuperStore Data.xlsx"
python analyze.py velocity --data "resources/SuperStore Data.xlsx" --threshold 3
```

---

## Testing

Install pytest if not already present:

```bash
pip install pytest
```

Run the full suite:

```bash
python -m pytest
```

Run with verbose output to see each test name:

```bash
python -m pytest -v
```

Run a single test file:

```bash
python -m pytest tests/test_loader.py
python -m pytest tests/test_analyze.py
```

The suite has 27 tests across two files:

| File | What it covers |
|---|---|
| `tests/test_loader.py` | Column normalization, date parsing, missing-column errors, file-not-found |
| `tests/test_analyze.py` | All three analysis functions against a 20-row fixture with known expected values |

Tests use an in-memory fixture DataFrame — no dependency on `resources/SuperStore Data.xlsx`.

---

## End-to-End Testing

These prompts test the full skill invocation path through Claude. Provide `SuperStore Data.xlsx` alongside each prompt.

### Happy path — all three modes

```
Given SuperStore Data.xlsx, which product sub-categories are unprofitable?
```
```
Given SuperStore Data.xlsx, how does profitability break down by region?
```
```
Given SuperStore Data.xlsx, which customer segments are losing money?
```
```
Given SuperStore Data.xlsx, which top-level categories are dragging down profit?
```
```
Given SuperStore Data.xlsx, are our discounts actually hurting profitability?
```
```
Given SuperStore Data.xlsx, where is discounting hurting us most?
```
```
Given SuperStore Data.xlsx, which regions have high sales but slow shipping?
```
```
Given SuperStore Data.xlsx, does ship mode explain fulfillment delays?
```
```
Given SuperStore Data.xlsx, show me shipping velocity with a 3-day threshold instead.
```

### Error & edge cases

These verify Claude follows the guardrails in `SKILL.md` rather than improvising.

| Prompt | Expected behaviour |
|---|---|
| `Given SuperStore Data.xlsx, which cities are unprofitable?` | Claude states that `city` is not a supported dimension and lists the valid ones |
| `Given SuperStore Data.xlsx, who are our top 10 customers by revenue?` | Claude states the skill only supports the three documented modes |
| `Given SuperStore Data.xlsx, which products have the highest return rate?` | Same as above — unsupported mode, no ad-hoc analysis |
| `Given SuperStore Data.xlsx, is our pricing strategy working?` | Claude asks for clarification rather than guessing a mode |

---

## File Structure

```
superstore-analyst/
├── SKILL.md                        ← Claude skill entry point and routing
├── profitability_breakdown.md      ← Step-by-step guide for mode 1
├── discount_impact_analysis.md     ← Step-by-step guide for mode 2
├── sales_velocity_fulfillment.md   ← Step-by-step guide for mode 3
├── loader.py                       ← xlsx ingestion, column normalization, validation
├── analyze.py                      ← core analysis logic for all three modes
├── report.py                       ← plain-text table formatting
├── resources/
│   └── SuperStore Data.xlsx
└── README.md
```

---

## Error Handling

| Situation | Behavior |
|---|---|
| `--data` path does not exist | `loader.py` raises `FileNotFoundError` with the path |
| xlsx is missing required columns | `loader.py` raises `ValueError` listing exactly which columns are absent |
| `--dimension` value is not supported | `analyze.py` exits with a descriptive error and lists valid options |
| Unsupported question type | `SKILL.md` instructs Claude to tell the user which modes are supported |
