# Test Plan — Retail App QA (Simulated)

**Project:** SWYNEX Software Testing QA Internship — Curriculum V2 / Task 01  
**Primary Input:** `practice-data.csv` (24 synthetic test cases; identical to `mock-input.json`)  
**Data Dictionary:** `data-dictionary.csv`  
**Validation Template:** `validation-template.csv`  
**Environment:** Local sandbox only (no live accounts, APIs, credentials, or production systems)

---

## 1. Objectives
1. Define clear testing scope and boundaries for the simulated retail application.
2. Organize all 24 supplied synthetic test cases using a risk-based prioritization strategy (`high`, `medium`, `low`).
3. Validate input handling, missing-field handling, and constraint/anomaly detection with reproducible evidence.
4. Flag specification/mock-data discrepancies before automating strict assertions.

---

## 2. Scope

### In Scope
- **Catalog (`catalog`, 5 cases):** Record lookup with `valid record` and `invalid identifier` inputs.
- **Cart (`cart`, 8 cases):** Cart operations with `invalid identifier` and `missing required field` inputs.
- **Checkout Mock (`checkout mock`, 11 cases):** Simulated checkout flows with `valid record`, `invalid identifier`, and `missing required field` inputs.
- **Expected Response Categories:** `success` (8), `validation error` (9), `access denied` (7).
- **Schema & Integrity Checks:** Verifying required columns (`case_id`, `feature`, `input`, `expected_result`, `priority`), preserving `case_id` as text per `data-dictionary.csv`, and checking for logical anomalies.

### Out of Scope
- Real payment processing, live authentication, or customer PII.
- Performance/load testing, cross-browser UI testing, or live backend integration testing.

---

## 3. Risk-Based Testing Strategy

| Priority | Count | Risk Rationale | Case IDs |
| :--- | :---: | :--- | :--- |
| **High** | 9 | Core shopping flow blockers, invalid access control, or checkout failures. Execute first. | `CASE-0002`, `CASE-0004`, `CASE-0006`, `CASE-0007`, `CASE-0012`, `CASE-0014`, `CASE-0019`, `CASE-0021`, `CASE-0023` |
| **Medium** | 5 | Secondary validation checks and mid-impact workflow rules. Execute second. | `CASE-0001`, `CASE-0003`, `CASE-0018`, `CASE-0020`, `CASE-0024` |
| **Low** | 10 | Defensive negative paths and lower-impact edge cases. Execute after High/Medium. | `CASE-0005`, `CASE-0008`, `CASE-0009`, `CASE-0010`, `CASE-0011`, `CASE-0013`, `CASE-0015`, `CASE-0016`, `CASE-0017`, `CASE-0022` |

---

## 4. Full Test Case Inventory (`practice-data.csv`)

| case_id | feature | input | expected_result | priority | Anomaly Flag |
| :--- | :--- | :--- | :--- | :--- | :--- |
| CASE-0002 | cart | invalid identifier | access denied | high | No |
| CASE-0004 | catalog | valid record | success | high | No |
| CASE-0006 | checkout mock | invalid identifier | validation error | high | No |
| CASE-0007 | checkout mock | invalid identifier | access denied | high | No |
| CASE-0012 | cart | invalid identifier | success | high | **Yes** — invalid input expects `success` |
| CASE-0014 | checkout mock | valid record | access denied | high | **Yes** — valid input expects `access denied` |
| CASE-0019 | cart | invalid identifier | access denied | high | No |
| CASE-0021 | catalog | valid record | validation error | high | **Yes** — valid input expects `validation error` |
| CASE-0023 | cart | missing required field | validation error | high | No |
| CASE-0001 | checkout mock | invalid identifier | validation error | medium | No |
| CASE-0003 | cart | invalid identifier | success | medium | **Yes** — invalid input expects `success` |
| CASE-0018 | catalog | valid record | validation error | medium | **Yes** — valid input expects `validation error` |
| CASE-0020 | cart | invalid identifier | success | medium | **Yes** — invalid input expects `success` |
| CASE-0024 | checkout mock | valid record | success | medium | No |
| CASE-0005 | cart | invalid identifier | validation error | low | No |
| CASE-0008 | checkout mock | missing required field | validation error | low | No |
| CASE-0009 | checkout mock | valid record | access denied | low | **Yes** — valid input expects `access denied` |
| CASE-0010 | catalog | invalid identifier | access denied | low | No |
| CASE-0011 | checkout mock | invalid identifier | success | low | **Yes** — invalid input expects `success` |
| CASE-0013 | checkout mock | invalid identifier | success | low | **Yes** — invalid input expects `success` |
| CASE-0015 | cart | missing required field | validation error | low | No |
| CASE-0016 | catalog | invalid identifier | validation error | low | No |
| CASE-0017 | checkout mock | missing required field | access denied | low | No |
| CASE-0022 | checkout mock | invalid identifier | success | low | **Yes** — invalid input expects `success` |

---

## 5. Entry & Exit Criteria
- **Entry Criteria:** `practice-data.csv`, `mock-input.json`, and `data-dictionary.csv` are downloaded locally, confirmed to contain synthetic data only, and free of credentials/PII.
- **Exit Criteria:** All 24 test cases are documented and prioritized; 3 validation cases from `validation-template.csv` contain expected result, observed result, pass/fail status, and evidence; all assumptions, decisions, and limitations are documented for reproducibility.

---

## 6. Assumptions, Decisions & Limitations
- **Synthetic Data Only:** All values in `practice-data.csv` and `mock-input.json` are fictional practice inputs as confirmed by `data-dictionary.csv`.
- **Identifier Formatting Decision:** Per `data-dictionary.csv`, `case_id` values (`CASE-0001` to `CASE-0024`) are preserved as text strings.
- **Anomaly Handling Decision:** 10 of 24 cases show counterintuitive input/expected pairs (`invalid identifier` → `success` in 6 cases; `valid record` → `access denied` or `validation error` in 4 cases). Rather than altering the supplied inputs, these are preserved verbatim and flagged for clarification with product/engineering before writing automated assertions.
- **Limitation:** No live API, database, or frontend UI is provided in this simulated project. Validation therefore verifies dataset integrity, rule conformance, and expected-vs-observed schema/logic checks in a local sandbox rather than live server execution.