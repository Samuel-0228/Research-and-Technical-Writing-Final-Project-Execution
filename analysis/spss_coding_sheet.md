# SPSS Coding Sheet (Variable Dictionary & Scoring Rules)

**Project:** Social Media as an Unofficial Advisory System: Trust and Reliance on Crowdsourced Academic Advice Among AAU Undergraduate Students  
**Software:** IBM SPSS Statistics (or equivalent Python/Excel pipeline)  
**Missing Value Convention:** `99` = Not Applicable / Skipped (for conditional items); `-99` = Missing / Invalid Response

---

## 1. Administrative & Section A: Consent & Demographics

| Variable Name | Item ID | Variable Label | Type | Measure | Value Codes | Missing |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `resp_id` | N/A | Anonymous Respondent ID | Numeric | Nominal | Sequential integer (`1`, `2`, ..., `N`) assigned after export | N/A |
| `consent` | `A_0` | Informed consent given | Numeric | Nominal | `0` = No (excluded), `1` = Yes (included) | `-99` |
| `year_study` | `A_1` | Current year of study at AAU | Numeric | Ordinal | `1` = 1st Year (Freshman), `2` = 2nd Year, `3` = 3rd Year, `4` = 4th Year, `5` = 5th Year or above | `-99` |
| `department` | `A_2` | College or academic area | Numeric | Nominal | `1` = Freshman Program (Undeclared), `2` = Computational & Natural Sciences, `3` = Engineering & Technology, `4` = Business & Economics, `5` = Social Sciences, Humanities, & Law, `6` = Health & Life Sciences, `7` = Other | `-99` |
| `dept_other` | `A_2_txt` | Other college/department specified | String (100) | Nominal | Free text if `department = 7` | `""` |
| `tg_batch` | `A_3a` | Uses batch-wide Telegram group | Numeric | Nominal | `0` = No, `1` = Yes | `-99` |
| `tg_dept` | `A_3b` | Uses department-specific Telegram group | Numeric | Nominal | `0` = No, `1` = Yes | `-99` |
| `tg_section` | `A_3c` | Uses section/class Telegram group | Numeric | Nominal | `0` = No, `1` = Yes | `-99` |
| `tg_freshman` | `A_3d` | Uses freshman placement/advisory channel | Numeric | Nominal | `0` = No, `1` = Yes | `-99` |
| `tg_senior_qa` | `A_3e` | Uses informal senior Q&A / general AAU group | Numeric | Nominal | `0` = No, `1` = Yes | `-99` |

---

## 2. Section B: Trust in Peer Advice Sources (Mayer et al., 1995)

**Common Value Codes for `trust_*`:**  
`1` = Strongly Disagree, `2` = Disagree, `3` = Neutral, `4` = Agree, `5` = Strongly Agree (`-99` = Missing)

| Variable Name | Item ID | Variable Label | Type | Measure |
| :--- | :--- | :--- | :--- | :--- |
| `trust_snr_1` | `B1_1` | Trust in Seniors: Ability (course & policy competence) | Numeric | Ordinal |
| `trust_snr_2` | `B1_2` | Trust in Seniors: Benevolence (genuinely wants to help) | Numeric | Ordinal |
| `trust_snr_3` | `B1_3` | Trust in Seniors: Integrity (honest, non-misleading) | Numeric | Ordinal |
| `trust_frn_1` | `B2_1` | Trust in Friends: Ability (reliable academic knowledge) | Numeric | Ordinal |
| `trust_frn_2` | `B2_2` | Trust in Friends: Benevolence (best interests in mind) | Numeric | Ordinal |
| `trust_frn_3` | `B2_3` | Trust in Friends: Integrity (truthful and fair) | Numeric | Ordinal |
| `trust_ano_1` | `B3_1` | Trust in Anonymous Posters: Ability (knows academic matters) | Numeric | Ordinal |
| `trust_ano_2` | `B3_2` | Trust in Anonymous Posters: Benevolence (helps vs. jokes/gain) | Numeric | Ordinal |
| `trust_ano_3` | `B3_3` | Trust in Anonymous Posters: Integrity (honest and unbiased) | Numeric | Ordinal |

---

## 3. Section C: Advice Quality & Credibility (Sussman & Siegal, 2003)

**Common Value Codes for `qual_*`:**  
`1` = Strongly Disagree, `2` = Disagree, `3` = Neutral, `4` = Agree, `5` = Strongly Agree (`-99` = Missing)

| Variable Name | Item ID | Variable Label | Type | Measure |
| :--- | :--- | :--- | :--- | :--- |
| `qual_1` | `C_1` | Advice Quality: Accuracy (free from major errors) | Numeric | Ordinal |
| `qual_2` | `C_2` | Advice Quality: Relevance (fits courses/batch/department) | Numeric | Ordinal |
| `qual_3` | `C_3` | Advice Quality: Timeliness (up to date with AAU rules) | Numeric | Ordinal |
| `qual_4` | `C_4` | Advice Quality: Completeness (enough detail, no missing steps) | Numeric | Ordinal |
| `qual_5` | `C_5` | Source Credibility: Contributors seem credible & knowledgeable | Numeric | Ordinal |
| `qual_6` | `C_6` | Verifiability: Easy to double-check against official AAU info | Numeric | Ordinal |

---

## 4. Section D: Reliance on Crowdsourced Academic Advice

| Variable Name | Item ID | Variable Label | Type | Measure | Value Codes | Missing |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `rely_1` | `D_1` | Frequency of following Telegram academic advice | Numeric | Ordinal | `1` = Never, `2` = Rarely, `3` = Sometimes, `4` = Often, `5` = Always | `-99` |
| `rely_2` | `D_2` | Frequency of checking official AAU sources first *(Reverse item)* | Numeric | Ordinal | `1` = Never, `2` = Rarely, `3` = Sometimes, `4` = Often, `5` = Always | `-99` |
| `rely_3` | `D_3` | Degree of acting directly on Telegram advice | Numeric | Ordinal | `1` = Not at all, `2` = Slightly, `3` = Moderately, `4` = Very much, `5` = Completely | `-99` |
| `rely_4` | `D_4` | Preference for Telegram peer advice over official guidance | Numeric | Ordinal | `1` = Not at all, `2` = Slightly, `3` = Moderately, `4` = Very much, `5` = Completely | `-99` |

---

## 5. Section E: Academic Decisions Affected (RQ2)

### E1. Decision Areas Checklist (`0 = Not selected`, `1 = Selected`, `-99 = Missing`)

| Variable Name | Item ID | Variable Label | Type | Measure |
| :--- | :--- | :--- | :--- | :--- |
| `dec_reg` | `E1_1` | Decision affected: Course registration / course load | Numeric | Nominal |
| `dec_drop` | `E1_2` | Decision affected: Dropping or adding a course | Numeric | Nominal |
| `dec_inst` | `E1_3` | Decision affected: Choosing an instructor when adding a course (ADD) | Numeric | Nominal |
| `dec_dept` | `E1_4` | Decision affected: Department preference / Freshman placement | Numeric | Nominal |
| `dec_mat` | `E1_5` | Decision affected: Study materials selection | Numeric | Nominal |
| `dec_none` | `E1_6` | Decision affected: None of the above | Numeric | Nominal |

### E2. Influence Ratings (`1 = Not at all` to `5 = Very strongly`, `99 = N/A`, `-99 = Missing`)

| Variable Name | Item ID | Variable Label | Type | Measure |
| :--- | :--- | :--- | :--- | :--- |
| `inf_reg` | `E2_1` | Influence rating: Course registration / load | Numeric | Ordinal |
| `inf_drop` | `E2_2` | Influence rating: Dropping or adding a course | Numeric | Ordinal |
| `inf_inst` | `E2_3` | Influence rating: Instructor choice when adding a course (ADD) | Numeric | Ordinal |
| `inf_dept` | `E2_4` | Influence rating: Department preference (Freshman) | Numeric | Ordinal |
| `inf_mat` | `E2_5` | Influence rating: Study materials selection | Numeric | Ordinal |

---

## 6. Section F: Negative Outcomes & Open-Ended Responses (RQ2)

### F1. Negative Outcomes Checklist (`0 = Not selected`, `1 = Selected`, `-99 = Missing`)

| Variable Name | Item ID | Variable Label | Type | Measure |
| :--- | :--- | :--- | :--- | :--- |
| `neg_course` | `F1_1` | Negative outcome: Registered/dropped wrong course | Numeric | Nominal |
| `neg_inst` | `F1_2` | Negative outcome: Unsuitable or overly difficult instructor | Numeric | Nominal |
| `neg_dead` | `F1_3` | Negative outcome: Missed official deadline | Numeric | Nominal |
| `neg_dept` | `F1_4` | Negative outcome: Poor department preference/placement | Numeric | Nominal |
| `neg_time` | `F1_5` | Negative outcome: Wasted time on outdated/wrong materials | Numeric | Nominal |
| `neg_none` | `F1_6` | Negative outcome: None experienced | Numeric | Nominal |

### F2–F3. Qualitative Text & Theme Codes

| Variable Name | Item ID | Variable Label | Type | Measure | Value Codes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `oe_wrong_advice` | `F2` | Open-ended: Time peer advice turned out wrong | String (1000) | Nominal | Raw anonymized text |
| `oe_afterwards` | `F3` | Open-ended: Action taken afterwards | String (1000) | Nominal | Raw anonymized text |
| `oe_f2_theme` | N/A | Primary theme code for F2 (from qualitative coding scheme) | Numeric | Nominal | See `open_ended_coding_scheme.md` |
| `oe_f3_theme` | N/A | Primary theme code for F3 (from qualitative coding scheme) | Numeric | Nominal | See `open_ended_coding_scheme.md` |

---

## 7. Computed Scale & Summary Variables (SPSS Syntax)

Run the following SPSS syntax after cleaning (`consent = 1` and valid cases retained) and declaring missing values (`MISSING VALUES ALL (-99, 99).` for `inf_*`, and `-99` for all Likert items):

```spss
* 1. Correct Q20/Q21 because both were presented with 1=Always and 5=Never.
* The intended scoring is 1=Never and 5=Always.
COMPUTE rely_1 = 6 - rely_1.
COMPUTE rely_2 = 6 - rely_2.

* 2. Reverse-code corrected rely_2 so higher = greater unverified reliance.
COMPUTE rely_2_rev = 6 - rely_2.
VARIABLE LABELS rely_2_rev 'Reliance: Do not check official sources first (Reversed)'.

* 3. Compute composite scale means (Scale measurement level).
COMPUTE trust_snr_mean = MEAN(trust_snr_1, trust_snr_2, trust_snr_3).
COMPUTE trust_frn_mean = MEAN(trust_frn_1, trust_frn_2, trust_frn_3).
COMPUTE trust_ano_mean = MEAN(trust_ano_1, trust_ano_2, trust_ano_3).
COMPUTE qual_mean      = MEAN(qual_1, qual_2, qual_3, qual_4, qual_5, qual_6).
COMPUTE rely_mean      = MEAN(rely_1, rely_2_rev, rely_3, rely_4).
COMPUTE rely_3item_mean = MEAN(rely_1, rely_3, rely_4).

VARIABLE LABELS
  trust_snr_mean 'Composite Trust in Senior Students (Mean)'
  trust_frn_mean 'Composite Trust in Friends/Classmates (Mean)'
  trust_ano_mean 'Composite Trust in Anonymous Posters (Mean)'
  qual_mean      'Composite Perceived Advice Quality & Credibility (Mean)'
  rely_mean      'Composite Reliance on Telegram Advice (Mean)'.

* 3. Compute count indicators for RQ2.
COMPUTE dec_total = SUM(dec_reg, dec_drop, dec_inst, dec_dept, dec_mat).
COMPUTE neg_total = SUM(neg_course, neg_inst, neg_dead, neg_dept, neg_time).

VARIABLE LABELS
  dec_total 'Total Number of Decision Areas Influenced (0-5)'
  neg_total 'Total Number of Negative Outcomes Experienced (0-5)'.

EXECUTE.
```
