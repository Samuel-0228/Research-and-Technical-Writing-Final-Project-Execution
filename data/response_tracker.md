# Survey Response Tracker

**Target Sample:** $150\text{--}200$ valid responses (consented, complete quantitative items)  
**Raw Export Location:** `data/raw/`  
**Cleaned Output Location:** `data/processed/`

---

## Export Checkpoints

| Export Batch | Raw Filename | Total Rows | Consented (`consent = 1`) | Valid Complete Cases | Notes / Under-represented Strata |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Export 1 | `data/raw/survey_export_1.csv` | — | — | — | Pending first main-collection export |
| Export 2 | `data/raw/survey_export_2.csv` | — | — | — | Pending |
| Final Export | `data/raw/survey_export_final.csv` | — | — | — | Pending |

---

## Soft Quota Balance (Year of Study & College)

Run `python3 data/clean_survey_data.py data/raw/<export>.csv --summary-only` after each export to populate the breakdown below:

### By Year of Study
| Year of Study | Count ($n$) | Share (%) | Status |
| :--- | :---: | :---: | :--- |
| 1st Year (Freshman) | — | — | Target $\ge 20\%$ |
| 2nd Year | — | — | — |
| 3rd Year | — | — | — |
| 4th Year | — | — | — |
| 5th Year or above | — | — | — |

### By College / Academic Area
| College / Area | Count ($n$) | Share (%) |
| :--- | :---: | :---: |
| Freshman Program (Undeclared) | — | — |
| Computational & Natural Sciences | — | — |
| Engineering & Technology | — | — |
| Business & Economics | — | — |
| Social Sciences, Humanities, & Law | — | — |
| Health & Life Sciences | — | — |
| Other | — | — |
