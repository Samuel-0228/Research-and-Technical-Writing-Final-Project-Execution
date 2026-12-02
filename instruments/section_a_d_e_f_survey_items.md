# Survey Instrument: Sections A, D, E, & F (Demographics, Reliance, Decisions, & Negative Outcomes)

**Project:** Social Media as an Unofficial Advisory System: Trust and Reliance on Crowdsourced Academic Advice Among AAU Undergraduate Students  
**Target Population:** Addis Ababa University (AAU) Undergraduate Students active in peer-led Telegram advisory groups  
**Estimated Completion Time:** 5–7 minutes (when merged with Sections B & C)

---

## Section A: Informed Consent & Demographics

### A0. Informed Consent (Mandatory Gate)

> **Participant Information & Consent Statement:**  
> You are invited to participate in an undergraduate research study conducted by Information Science students at Addis Ababa University (AAU) examining how students trust and use academic advice shared in Telegram groups. Participation is completely voluntary and anonymous—we do **not** collect your name, student ID, phone number, or email address. Your responses will be used solely for academic research and reported in aggregate. You may stop at any time before submitting.

| Item ID | Variable | Question Text | Response Options |
| :--- | :--- | :--- | :--- |
| `A_0` | `consent` | Do you agree to participate in this survey under these terms? | `1` = Yes, I consent to participate *(Proceed to A1)*<br>`0` = No, I do not consent *(End survey immediately)* |

### A1–A3. Demographic & Telegram Usage Profile

| Item ID | Variable | Question Text | Response Format & Options |
| :--- | :--- | :--- | :--- |
| `A_1` | `year_study` | What is your current year of study at AAU? | **Single choice:**<br>`1` = 1st Year (Freshman)<br>`2` = 2nd Year<br>`3` = 3rd Year<br>`4` = 4th Year<br>`5` = 5th Year or above |
| `A_2` | `department` | Which college or academic area are you currently in? | **Single choice:**<br>`1` = Freshman Program (Undeclared / Pre-placement)<br>`2` = Computational & Natural Sciences (e.g., CS, IS, Math, Stats)<br>`3` = Engineering & Technology (AAiT / EiABC)<br>`4` = Business & Economics<br>`5` = Social Sciences, Humanities, & Law<br>`6` = Health & Life Sciences<br>`7` = Other (please specify) |
| `A_3` | `tg_groups` | Which types of AAU Telegram groups do you use for academic advice? *(Select all that apply)* | **Multiple response (`0 = No`, `1 = Yes` per option):**<br>- `tg_batch`: Batch-wide Telegram group<br>- `tg_dept`: Department-specific Telegram group<br>- `tg_section`: Section or class-level Telegram group<br>- `tg_freshman`: Freshman placement / advisory channel<br>- `tg_senior_qa`: Informal senior-student Q&A or general AAU group |

---

## Section D: Reliance on Crowdsourced Academic Advice

**Prompt to Respondents:**  
*The following questions ask about how often and how much you rely on academic advice from AAU Telegram groups when making university decisions.*

**Response Scale:** `1 = Never` | `2 = Rarely` | `3 = Sometimes` | `4 = Often` | `5 = Always` *(for D1–D2)*; `1 = Not at all` | `2 = Slightly` | `3 = Moderately` | `4 = Very much` | `5 = Completely` *(for D3–D4)*

| Item ID | Variable | Survey Item Wording | Scoring / Notes |
| :--- | :--- | :--- | :--- |
| `D_1` | `rely_1` | How often do you follow academic advice you read in AAU Telegram groups? | `1` (Never) to `5` (Always) |
| `D_2` | `rely_2` | How often do you check official AAU sources (e.g., registrar, department office, academic advisor, official portal) **before** acting on Telegram advice? | `1` (Never) to `5` (Always). **Reverse-coded (`rely_2_rev = 6 - rely_2`)** when computing composite reliance score so higher values indicate greater unverified reliance on peer advice. |
| `D_3` | `rely_3` | When making academic plans, how much do you act directly on advice from Telegram peer groups? | `1` (Not at all) to `5` (Completely) |
| `D_4` | `rely_4` | How much do you prefer Telegram peer advice over official university guidance when you need quick academic answers? | `1` (Not at all) to `5` (Completely) |

---

## Section E: Academic Decisions Affected

### E1. Decision Areas Influenced (Checklist)

**Prompt:** *Which of the following academic decisions have been influenced by advice you received in AAU Telegram groups? (Select all that apply)*

| Item ID | Variable | Decision Area | Response Format |
| :--- | :--- | :--- | :--- |
| `E1_1` | `dec_reg` | Course registration / course load selection | `0` = Not selected, `1` = Selected |
| `E1_2` | `dec_drop` | Dropping or adding a course | `0` = Not selected, `1` = Selected |
| `E1_3` | `dec_inst` | Choosing an instructor or preferred class | `0` = Not selected, `1` = Selected |
| `E1_4` | `dec_dept` | Department preference / Freshman placement ranking | `0` = Not selected, `1` = Selected |
| `E1_5` | `dec_sect` | Section assignment or section transfer | `0` = Not selected, `1` = Selected |
| `E1_6` | `dec_mat` | Choosing study materials (past exams, handouts, reference books) | `0` = Not selected, `1` = Selected |
| `E1_7` | `dec_none` | None of the above | `0` = Not selected, `1` = Selected |

### E2. Degree of Influence per Decision Area

**Prompt:** *For each academic decision area below, please rate how much Telegram peer advice influenced your choice.*

**Response Scale:** `1 = Not at all influenced` | `2 = Slightly influenced` | `3 = Moderately influenced` | `4 = Strongly influenced` | `5 = Very strongly influenced` *(Optional `99 = Not applicable / Have not made this decision yet`)*

| Item ID | Variable | Decision Area |
| :--- | :--- | :--- |
| `E2_1` | `inf_reg` | Course registration / course load selection |
| `E2_2` | `inf_drop` | Dropping or adding a course |
| `E2_3` | `inf_inst` | Instructor choice |
| `E2_4` | `inf_dept` | Department preference (Freshman placement) |
| `E2_5` | `inf_sect` | Section assignment |
| `E2_6` | `inf_mat` | Study materials selection |

---

## Section F: Negative Outcomes & Open-Ended Experiences

### F1. Experienced Negative Outcomes (Checklist)

**Prompt:** *Have you ever experienced any of the following problems after following academic advice from AAU Telegram groups? (Select all that apply)*

| Item ID | Variable | Negative Outcome | Response Format |
| :--- | :--- | :--- | :--- |
| `F1_1` | `neg_course` | Registered for or dropped the wrong course | `0` = Not selected, `1` = Selected |
| `F1_2` | `neg_inst` | Ended up with an unsuitable or overly difficult instructor | `0` = Not selected, `1` = Selected |
| `F1_3` | `neg_dead` | Missed an official registration, add/drop, or academic deadline | `0` = Not selected, `1` = Selected |
| `F1_4` | `neg_dept` | Made a poor department preference / placement choice | `0` = Not selected, `1` = Selected |
| `F1_5` | `neg_time` | Wasted time studying outdated or irrelevant materials | `0` = Not selected, `1` = Selected |
| `F1_6` | `neg_none` | None — I have not experienced negative outcomes from Telegram advice | `0` = Not selected, `1` = Selected |

### F2 & F3. Open-Ended Questions (Qualitative Incidents)

**Prompt:** *If you have ever followed peer advice on Telegram that turned out to be wrong or unhelpful, please briefly share your experience below. Do not include any real names or student IDs.*

| Item ID | Variable | Open-Ended Question | Format |
| :--- | :--- | :--- | :--- |
| `F2` | `oe_wrong_advice` | **Describe a time peer advice turned out wrong. What happened?** | Long-answer text (optional if `neg_none = 1`, encouraged for all who experienced issues) |
| `F3` | `oe_afterwards` | **What did you do afterwards?** | Long-answer text |
