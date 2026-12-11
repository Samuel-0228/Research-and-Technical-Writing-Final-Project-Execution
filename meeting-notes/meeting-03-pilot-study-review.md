# Group Meeting 03: Pilot Study Review & Instrument Refinements

**Location:** Online Telegram Call  

---

## Agenda
1. Review feedback from the $N = 10$ AAU undergraduate pilot respondents.
2. Inspect indicative Cronbach's alpha values across all multi-item scales.
3. Finalize ethics statement, informed consent text, and repository readiness before main data collection.

---

## Deliberations & Key Decisions
- **Pilot Revisions to Section E (Decisions Affected):**
  - **Removed "Section assignment or section transfer"** (`dec_sect` / `inf_sect`): Pilot respondents noted that regular AAU undergraduate students do not choose their section assignments, making the item irrelevant.
  - **Clarified "Instructor choice"** (`dec_inst` / `inf_inst`) to **"Choosing an instructor when adding a course (ADD)"**: Regular students take the instructor assigned to their section and only choose instructors when adding a course.
- **Indicative Pilot Reliability ($N = 10$):**
  - Cronbach's alpha was computed via `analysis/pilot_reliability.py`: Seniors (`0.443`), Friends (`0.580`), Anonymous (`0.164`), Advice Quality (`0.616`), Reliance (`0.048`) after correcting Q20 and Q21 for their reversed presented anchors.
  - Because $N = 10$ is small, these values are treated as indicative only; item-total correlations for `rely_2` will be re-evaluated on the main sample ($N = 150\text{--}200$).
- **Ethics & Consent:** Confirmed mandatory consent gate on Page 1 with zero collection of names, student IDs, emails, or IP addresses (`instruments/ethics_and_consent.md`).

---

## Action Items
- [x] Update Section E items in `instruments/section_a_d_e_f_survey_items.md` and `analysis/spss_coding_sheet.md`.
- [x] Document revisions in `pilot-study/pilot_change_log.md` and save reliability results in `pilot-study/pilot_reliability_output.md`.
- [x] Launch main survey distribution across AAU Telegram groups.
