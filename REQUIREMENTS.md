# 📋 Take-Home Assessment — Data Intelligence Skill Developer

**Role:** Junior Data Engineer / Analytics Tooling
**Deliverable:** A Claude custom skill codebase
**Dataset:** `SuperStore Data.xlsx` (provided)

---

## Background

Our analytics team receives ad-hoc requests like *"which product sub-categories are bleeding profit?"* or *"are our discounts actually hurting us?"* constantly. Right now, someone manually pulls the xlsx, writes a one-off Python script, and pastes results into Slack. It's slow and not reusable.

Your job is to build a **Claude custom skill** — called `superstore-analyst` — that lets Claude reliably answer business questions about this dataset through a structured, repeatable workflow. The skill must live as a proper codebase, not a one-shot script.

---

## Goal

When Claude is given the `SuperStore Data.xlsx` and a business question, it should invoke your skill and produce a clean, accurate analysis. The skill should handle the three question types below without Claude needing to invent its own ad-hoc approach each time.

---

## Required Question Types

Your skill must support exactly these three analysis modes:

**1. Profitability Breakdown**
> *"Which \[category / sub-category / region / segment\] are unprofitable, and by how much?"*

Output: ranked table of profit by the requested dimension, flagging anything with negative total profit, plus the overall profit margin %.

**2. Discount Impact Analysis**
> *"Are discounts correlated with profit loss? Where is discounting hurting us most?"*

Output: average profit at each discount tier (0%, 1–10%, 11–20%, 20%+), identify the discount threshold where profit turns negative, broken down by category.

**3. Sales Velocity & Fulfillment**
> *"Which products/regions have high sales volume but slow shipping, and does ship mode explain it?"*

Output: average days-to-ship by ship mode and region, flag combinations where avg > threshold (you decide a sensible threshold), cross-referenced with sales volume.

---

## Codebase Requirements

```
superstore-analyst/
├── SKILL.md          ← the Claude skill instruction file
├── analyze.py        ← core analysis logic (3 modes above)
├── loader.py         ← xlsx ingestion + validation + column normalization
├── report.py         ← formats output into clean plain-text tables
└── README.md         ← how to run it, dependencies, example invocations
```

- `loader.py` must validate that required columns exist and raise a descriptive error if not
- `analyze.py` functions must be independently callable (not just a top-level script)
- `SKILL.md` must follow the official Claude custom skill format — it's what Claude actually reads to know how to invoke your tools
- All output goes to stdout as plain text (no GUI, no saving files unless asked)

---

## Evaluation Criteria

| Area | What I'm looking for |
|---|---|
| **SKILL.md quality** | Does Claude actually know *when* to use this skill, *what steps* to follow, and *which script/function* to call for each question type? |
| **Code correctness** | Does the analysis produce accurate numbers? I'll spot-check against my own queries. |
| **Error handling** | What happens with a malformed xlsx, missing columns, or an unsupported question type? |
| **Separation of concerns** | Is loader/analysis/formatting cleanly separated, or is it one 300-line blob? |
| **README** | Can I run this cold with zero prior context? |

---

## Constraints

- Python only, pandas is fine, no BI tools (no Tableau, no notebooks as deliverable)
- Must work on the provided xlsx without any manual pre-cleaning
- Don't hardcode column names — normalize them in `loader.py` (trim whitespace, consistent casing)
- The SKILL.md is the most important file. If Claude can't correctly follow it to produce an analysis, the whole thing fails regardless of how clean the Python is

---

**Deadline:** Whenever you're ready — but come back with the full codebase, not a partial draft. Questions are fair game.
