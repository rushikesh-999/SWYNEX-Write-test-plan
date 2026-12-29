# SWYNEX — Write Test Plan (Task 01)

Simulated **Retail App QA** test plan completed for the **SWYNEX Software Testing QA Internship (Curriculum V2)**.

## Tools Used
- Markdown & CSV (test plan and validation log)
- Python / pandas (local dataset verification and cross-tab anomaly checks)
- Git & GitHub (version control and submission)

## Original-to-Output Workflow
1. **Review Requirements:** Extracted scope, deliverables, and rubric from `task-brief.pdf` and `submission-checklist.pdf`.
2. **Inspect Inputs:** Loaded `data-dictionary.csv`, `practice-data.csv`, and `mock-input.json` (confirmed both contain the exact same 24 synthetic test cases across `catalog`, `cart`, and `checkout mock`).
3. **Analyze & Prioritize:** Grouped all 24 cases into High (9), Medium (5), and Low (10) priority based on retail workflow risk and flagged 10 counterintuitive input/expected-result pairs.
4. **Author Test Plan:** Created `outputs/TEST_PLAN.md` covering objectives, scope, risk-based strategy, full test case inventory, entry/exit criteria, and assumptions/limitations.
5. **Validate:** Completed `outputs/validation-results.csv` following `validation-template.csv` for normal input (`T01`), missing/empty input (`T02`), and constraint violation (`T03`).

## How to Reproduce the Data Check
Run the verification script locally from the project root folder:
```bash
python check_data.py
```

## Deliverables
- `outputs/TEST_PLAN.md` — Complete risk-based test plan and anomaly log
- `outputs/validation-results.csv` — Completed validation evidence table
- `inputs/` — Original unmodified synthetic input files (`practice-data.csv`, `mock-input.json`, `data-dictionary.csv`)

## Assumptions & Limitations
- Uses **synthetic inputs only**; no real credentials, API keys, PII, or production systems.
- Static mock dataset only (no live UI/API server), so validation focuses on data integrity, schema checks, and rule-consistency verification.
- `case_id` values are preserved strictly as text identifiers per `data-dictionary.csv`.
