# Group Meeting 04: Main Data Collection & Quota Monitoring

**Location:** Online Telegram Call  

---

## Agenda
1. Coordinate distribution across AAU batch, department, and freshman Telegram groups.
2. Set up response tracking and soft-quota monitoring by year of study and college.
3. Prepare automated data cleaning and de-identification workflow prior to full statistical analysis.

---

## Deliberations & Key Decisions
- **Distribution Strategy:** Share the finalized Google Form link across batch-wide, department-specific, and freshman placement Telegram groups, with periodic reminders to reach the target of $150\text{--}200$ valid responses.
- **Quota Monitoring:** Track incoming exports in `data/response_tracker.md` and `data/telegram_distribution_log.md` to identify under-represented years or colleges (especially 1st-year Freshman students).
- **Data Cleaning Pipeline:** Standardized `data/clean_survey_data.py` to filter declined-consent rows, recode Likert text labels to `1–5`, compute composite scores, scrub any accidental PII from open-ended text, and output cleaned data to `data/processed/`.

---

## Action Items
- [x] Set up `data/telegram_distribution_log.md` and `data/response_tracker.md`.
- [x] Add `data/clean_survey_data.py` for export validation and de-identification.
- [ ] Export main survey responses to `data/raw/` and monitor demographic balance.
