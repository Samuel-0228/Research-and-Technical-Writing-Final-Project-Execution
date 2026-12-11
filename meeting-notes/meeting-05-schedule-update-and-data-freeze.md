# Group Meeting 05: Schedule Adjustment & Data Collection Freeze

**Date:** December 9, 2026  
**Location:** Online Telegram 

---

## Agenda
1. Review response volume and demographic coverage across AAU Telegram groups.
2. Formally close survey data collection and freeze the raw dataset.
3. Adjust the remaining project timeline to meet the December 13 submission deadline.

---

## Reason for Schedule Adjustment
- Primary data collection was originally planned to close on December 6, with cleaning and statistical analysis scheduled for December 7–9.
- Obtaining responses from undergraduate students across multiple colleges and academic years proved slower than anticipated, so the survey window was kept open through **December 9** to improve sample size and batch representation.
- The final negative-outcome checklist did not include the “unsuitable or overly difficult instructor” option because the team determined that the item was irrelevant to the final survey scope.
- At the time of closure on December 9, the survey reached **116 raw responses** (`data/raw/final-survey-responses.csv`). To keep the final December 13 deadline intact, the team agreed to freeze collection at 116 responses and compress the remaining phases as follows:
  - **December 9–10:** Data cleaning, de-identification, Cronbach's $\alpha$ reliability checks, quantitative analysis (RQ1 & RQ2), and qualitative thematic coding.
  - **December 11–12:** Full report drafting, internal peer review, APA 7 formatting, presentation slides, 1-page Contribution Statement, and AI Usage Declaration.
  - **December 13:** Final buffer, PDF export, repository audit, and submission.

---

## Action Items
- [x] Freeze Google Form and export raw responses to `data/raw/final-survey-responses.csv`.
- [x] Run `data/clean_survey_data.py` to generate `data/processed/cleaned_survey_data.csv` and update `data/response_tracker.md`.
- [x] Execute the reproducible quantitative & visual analysis pipeline (`analysis/analysis_pipeline.py`) and save outputs to `analysis/outputs/`. A separate notebook was not needed because the pipeline generates the analysis tables and figures.
- [x] Complete qualitative thematic coding of Section F open-ended responses, independently check a 22-response subset, resolve the documented disagreement, and summarize the final theme counts in `analysis/outputs/open_ended_theme_summary.md`.
