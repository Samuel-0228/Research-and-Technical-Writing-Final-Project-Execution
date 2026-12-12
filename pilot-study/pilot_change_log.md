# Pilot Study Change Log

**Study:** Social Media as an Unofficial Advisory System: Trust and Reliance on Crowdsourced Academic Advice Among AAU Undergraduate Students  
**Pilot Sample:** $N = 10$ Addis Ababa University (AAU) undergraduate students  

---

## Summary of Pilot Feedback & Instrument Revisions

Following administration of the merged Google Form to 10 AAU undergraduate pilot respondents, feedback was reviewed for contextual relevance to AAU academic procedures and item clarity. Two revisions were applied to **Section E (Academic Decisions Affected)** prior to main data collection:

| Item / Area | Original Wording | Issue Identified in Pilot | Revision Applied |
| :--- | :--- | :--- | :--- |
| **Section E1 & E2** (`dec_sect` / `inf_sect`) | *"Section assignment or section transfer"* | Pilot respondents reported that regular AAU undergraduate students do not typically choose or change their section assignments, making this option irrelevant to their decision-making. | **Removed** `dec_sect` from the Section E1 decision checklist (Q24) and `inf_sect` from Section E2 influence ratings. Updated `dec_total` count range from `0–6` to `0–5`. |
| **Section E1 & E2** (`dec_inst` / `inf_inst`) | *"Choosing an instructor or preferred class"* / *"Instructor choice"* | Pilot respondents noted that regular AAU students do not get to choose instructors for their standard section courses. They must take the instructor assigned to their section. Instructor choice only applies when a student **ADDs** a course. | **Clarified** wording to *"Choosing an instructor when adding a course (ADD)"* in Section E1 (Q24) and *"Instructor choice when adding a course (ADD)"* in Section E2. |

---

## Synchronized Artifacts Updated

- [`instruments/section_a_d_e_f_survey_items.md`](../instruments/section_a_d_e_f_survey_items.md): Removed `dec_sect` / `inf_sect` and updated `dec_inst` / `inf_inst` wording.
- [`analysis/spss_coding_sheet.md`](../analysis/spss_coding_sheet.md): Removed `dec_sect` / `inf_sect`, updated `dec_inst` / `inf_inst` labels, and adjusted `dec_total` to `SUM(dec_reg, dec_drop, dec_inst, dec_dept, dec_mat)`.
