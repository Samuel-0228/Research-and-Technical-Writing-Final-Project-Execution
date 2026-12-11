# Social Media as an Unofficial Advisory System: Trust and Reliance on Crowdsourced Academic Advice Among AAU Undergraduate Students

## 1. Title Page

**Institution:** Addis Ababa University, College of Natural and Computational Sciences, Department of Information Systems

**Course:** Research and Technical Writing for Information Systems (INSY 3061), Section 2, Group 11

**Advisor:** Dr. Ermias Abebe

**Working draft:** December 11, 2026

---

## 2. Abstract

[PLACEHOLDER — 150–200 words. To be drafted after the final Introduction, Results, and Discussion are complete.]

**Keywords:** [PLACEHOLDER]

---

## 3. Introduction

### 3.1 Background

[PLACEHOLDER — Draft from the approved proposal and documented literature matrix.]

### 3.2 Problem Statement

[PLACEHOLDER — Use the approved proposal problem statement without adding unsupported claims.]

### 3.3 Research Questions

- **RQ1:** Which advice givers (seniors, friends, or anonymous posters) do students trust most, and is this trust related to how much they rely on their academic advice on social media?
- **RQ2:** Which academic decisions are influenced by this advice, and what problems do students face after following it?

### 3.4 Research Objectives

[PLACEHOLDER — Draft from the approved proposal objectives.]

---

## 4. Research Methodology

### 4.1 Research Design

The study used a quantitative, cross-sectional survey design with supplementary open-ended items. The cross-sectional design was suitable for describing trust, reliance, advice quality, and reported academic decisions among a large group of AAU undergraduate students at a single time point. It directly supported RQ1 by permitting comparisons of trust ratings across seniors, close friends or classmates, and anonymous posters and by estimating associations between trust measures and reliance. It supported RQ2 by describing the academic decision areas influenced and the adverse outcomes and incidents reported after following Telegram advice. The open-ended prompts provided brief incident detail for RQ2 but did not change the core quantitative design.

Findings are reported as associations rather than causal effects. Because the survey used self-reported recall and was administered at one point in time, the data do not establish that peer trust or advice caused changes in academic decisions.

### 4.2 Study Population, Recruitment, and Sampling

The target population was undergraduate students at Addis Ababa University who had used peer-led Telegram groups to seek or encounter academic advice. The final survey was administered online through a Google Form and distributed through batch-wide, department-specific, section-level, freshman placement or advisory, and informal senior-student or general AAU Telegram groups.

The project used convenience or availability-based recruitment and soft quota monitoring across year of study and college or academic area. Because no complete list of eligible students was available and participation depended on channel access and willingness to respond, the sample was non-probability-based; it was not a random or representative sample of the AAU undergraduate population. The team had set a target of 150–200 valid responses. The final frozen export contained 116 raw rows, of which 116 indicated consent and 116 were complete on the required Likert items. Consequently, no consent exclusions or incomplete-Likert exclusions were made in the final analysis dataset.

The project records confirm that data collection ended on December 9, 2026.

### 4.3 Questionnaire and Constructs

The questionnaire contained consent and demographic items followed by five substantive sections:

- **Section A:** Mandatory informed consent and demographic or usage profile. It recorded year of study, college or academic area, and types of AAU Telegram groups used.
- **Section B:** Trust in three advice-source types—seniors, close friends or classmates, and anonymous or pseudonymous posters. Each source was measured with three 5-point Likert items adapted from perceived ability or competence, benevolence, and integrity (Mayer et al., 1995). Section B used `1 = Strongly Disagree`, `2 = Disagree`, `3 = Neutral`, `4 = Agree`, and `5 = Strongly Agree`.
- **Section C:** Perceived advice quality and source credibility. Six Likert items measured accuracy, relevance, timeliness, completeness, source credibility, and verifiability, using the same 5-point strongly-disagree-to-strongly-agree scale. These items drew on the Information Adoption Model and online credibility heuristics (Sussman & Siegal, 2003; Metzger & Flanagin, 2013).
- **Section D:** Reliance on Telegram academic advice. Items assessed frequency of following advice, checking official sources, acting directly on Telegram advice, and preferring Telegram advice over official guidance. Two items used Never-to-Always response options and two used Not-at-all-to-Completely options, all coded from 1 to 5. The official-source-check item was reverse-coded as `rely_2_rev = 6 - rely_2` so that higher scores would represent greater unverified reliance.
- **Section E:** Academic decisions affected. Section E1 was a multiple-choice checklist asking respondents to select each academic decision that Telegram advice had influenced: course registration or course load, dropping or adding a course, instructor choice when adding a course, department or freshman placement preference, study-material selection, or none. Section E2 separately asked respondents to rate the degree of influence for each applicable decision area on a 1–5 scale from “Not at all influenced” to “Very strongly influenced,” with “Not applicable” treated as 99. The final raw export contains the E2 influence ratings but not the separate E1 checklist, so the report does not use E1 selection frequencies.
- **Section F:** Negative outcomes and open-ended incident capture. The final outcome export used for analysis includes wrong course choices, missed deadlines, poor department or placement choices, and wasted time on outdated or irrelevant materials. Although the instrument lists an unsuitable-instructor outcome, that option is absent from the final export and is not analyzed. Two optional prompts asked respondents to describe incorrect peer advice and actions taken afterwards. Open-ended text was intended to supplement, not replace, the quantitative RQ2 results.

Demographic and checklist items used categorical or binary coding. The trust, quality, reliance, and influence items used five-point ordinal scales.

### 4.4 Consent, Privacy, and Data Handling

The first page contained the participation and informed-consent statement. Consent was a required gate: respondents who did not consent were to end the survey. Participation was voluntary, and the questionnaire was administered anonymously; the project states that it did not collect names, student IDs, telephone numbers, email addresses, Telegram handles, or IP addresses, and respondents were instructed not to enter real names or IDs in open-ended items.

The frozen raw export remained unmodified as the source of truth. The documented cleaning script first identified the consent and required variable fields, then retained only consented rows and rows with complete required Likert responses. It mapped text Likert labels to numeric values from 1 to 5, reverse-coded `rely_2`, and calculated the source-trust, advice-quality, four-item reliance, and three-item reliance composite means. Open-ended fields were screened for patterns matching AAU student IDs, email addresses, and Telegram-style @handles. The project cautions that automated redaction does not detect every personal name or identifying detail, so manual review is required before publication of respondent-level text or quotations.

For the final frozen export, the complete-case criterion was consent plus valid responses on every required Likert variable in Sections B, C, and D. The 116 consented cases also had complete required Likert responses, producing an analysis sample of N = 116.

### 4.5 Pilot Study

A pilot was conducted with 10 AAU undergraduate students. Five respondents participated synchronously in a cognitive walk-through and five completed the survey independently before providing structured feedback. The pilot objective was to assess item clarity, construct differentiation, mobile usability, and completion feasibility. The mean completion time was 6 minutes 45 seconds, with a reported range of 5.2–9.1 minutes.

The pilot findings led to documented changes in Section E before main collection:

1. The “Section assignment or section transfer” decision and influence items were removed because pilot respondents considered them generally not applicable to regular AAU course enrollment.
2. The instructor-choice wording was clarified to specify “Choosing an instructor when adding a course (ADD),” reflecting pilot feedback that regular students usually receive a section assignment rather than choosing an instructor.

The pilot README also records clarification of anonymous posters to include pseudonymous usernames or hidden-author channels, relevance to freshman department placement, and standardization of 5-point anchors. Small-sample pilot reliability estimates were indicative only. They included low or moderate trust and quality consistency and a low pilot reliance alpha (alpha = .048) after correction of the reversed response anchors. The final instrument was therefore retained with the documented revisions and was re-assessed on the main sample.

### 4.6 Data Analysis Plan

The 116 consented, complete cases were analyzed using the documented Python data-cleaning and analysis pipeline. Internal consistency was assessed with Cronbach’s alpha. Trust in seniors, friends or classmates, and anonymous posters was compared across respondents using repeated-measures ANOVA. Because sphericity was rejected, Greenhouse–Geisser-corrected results were reported. A Friedman test served as a non-parametric sensitivity check, and Bonferroni-adjusted paired comparisons were used for post hoc source comparisons.

Multiple linear regression was planned to examine whether the three trust means and advice-quality mean predicted reliance, with year of study and a STEM/non-STEM control included. An OLS model was calculated using the three-item reliance mean. After the instrument’s reversed-presentation anchors were corrected during data cleaning, both reliance composites remained below acceptable internal consistency: the four-item composite had Cronbach’s alpha α = .364 and the three-item composite had α = .435. The corrected official-source-check item was not significantly correlated with the three-item reliance mean (`r = .081, p = .388`). Item scoring was corrected before analysis and was not changed after inspecting the regression results. The regression result is therefore exploratory and inconclusive; it does not establish a reliable trust–reliance relationship.

RQ2 analysis consisted of frequency distributions for influence ratings and reported adverse outcomes, cross-tabulations, and chi-square tests for associations with year and college groupings where applicable. Open-ended F2 and F3 responses were coded separately by one primary theme per response. A 22-response random subset was independently reviewed. Any disagreements were resolved and documented before the final theme counts were calculated.

### 4.7 Limitations

The study had 116 raw and valid complete responses, below the approved target range of 150–200. The under-recruitment reduced precision and statistical power, and the first-year sample was 23 of 116 (19.8%), slightly below the tracker’s 20% soft-quota marker. The Telegram-recruited convenience sample was not based on a probability frame and may overrepresent students active in particular channels or motivated to participate. Quota counts describe the achieved sample and do not establish representativeness.

The data are cross-sectional and self-reported, so they support associations rather than causal conclusions and may be affected by recall or social-desirability bias. The survey did not collect an institutional ethics approval identifier or an exact data collection start date, and neither is asserted in this report. The low internal consistency of the reliance composites (α = .364 for four items; α = .435 for three items) and anonymous-poster trust (α = .477) further limit interpretation of scaled measures. The main reliance result is inconclusive, and conclusions should not be generalized beyond the Telegram-recruited AAU student sample represented in the data.

---

## 5. Results

### 5.1 Reliability and Descriptive Statistics

[PLACEHOLDER — Add full reliability table and verified sample descriptives.]

### 5.2 RQ1: Trust Comparisons and Reliance

Mean trust was highest for close friends (**M = 3.77, SD = 0.81**), followed by senior students (**M = 3.57, SD = 0.95**) and anonymous posters (**M = 2.59, SD = 0.60**), on the 1–5 scale.

The repeated-measures comparison indicates differences among sources, Greenhouse–Geisser-corrected **F**(1.59, 182.67) = 86.25, *p* < .001, generalized η² = .297 (ε = .794). The Friedman check also indicates differences (**Q** = 70.98, *p* < .001). Bonferroni-adjusted pairwise comparisons show that trust in friends differs from trust in seniors (*p* = .014), while anonymous posters score below both (*p* < .001 for each comparison).

**Measurement and reliance caution:** After correction of the reversed-presentation anchors, the reliance composites remain below acceptable internal consistency (α = .364 for the four-item score and α = .435 for the three-item score). The OLS regression using the three-item mean is therefore **exploratory and inconclusive**, and no reliable trust–reliance relationship can be confirmed. Results for trust in anonymous posters should also be qualified because that scale had low internal consistency (α = .477).

[PLACEHOLDER — Insert the final regression table and residual or influence diagnostics if required by the course template.]

### 5.3 RQ2: Decisions and Reported Outcomes

Influence ratings of 3 or higher (moderate to very strong influence) varied by decision area. Study materials had the highest share of such ratings (82/110, 74.5%), followed by course registration or load selection (61/115, 53.0%), instructor choice when adding a course (46/112, 41.1%), dropping or adding a course (40/113, 35.4%), and department preference (38/109, 34.9%). Denominators are the valid ratings for each item and differ because of item-level missing or not-applicable responses.

Among 116 valid responses, 28 (24.1%) reported registering for or dropping the wrong course, 16 (13.8%) missing an official deadline, 16 (13.8%) a poor department preference or placement choice, and 27 (23.3%) wasting time on outdated or irrelevant materials. In total, 73 respondents (62.9%) reported at least one of these outcomes. The final outcome export does not include the instructor-related negative-outcome option listed in the instrument, so no instructor-outcome estimate is reported.

The two open-ended items were coded separately. Of 107 records with at least one text response, 105 had nonblank F2 responses. These included outdated or inaccurate administrative or deadline information (23, 21.9%), wrong or outdated study materials (17, 16.2%), flawed department placement advice (6, 5.7%), misleading course or instructor evaluations (1, 1.0%), and rumors, jokes, or unverified anonymous claims (1, 1.0%). The other 57 responses (54.3%) received code 99. For F3, 73 responses were nonblank: 19 (26.0%) described seeking official verification or remediation, 16 (21.9%) adopting cross-checking or verification habits, 1 (1.4%) reduced trust or disengagement, 2 (2.7%) absorbing the academic cost and adjusting plans, and 2 (2.7%) warning peers or correcting the group. The other 33 responses (45.2%) received code 99. For both items, percentages use the nonblank responses for that item as the denominator. Code 99 combines no incident/action and unclassifiable responses; it is not a substantive theme.

The coding captures self-reported examples and actions; it does not estimate prevalence in the broader AAU population. A random 22 of the 107 response records (20.6%) were independently coded. One initial disagreement was resolved through discussion, and the final F2 and F3 codes agreed for all 22 records.

In exploratory subgroup chi-square analyses, influence ratings for add/drop, instructor choice, and department preference were associated with both year and college group; course-registration influence was not statistically significant in either grouping. Study-material influence and reporting any negative outcome were not statistically significant by year or college. These tests are exploratory across multiple outcomes, and the available output does not document a multiple-comparison adjustment; results should therefore be interpreted cautiously as sample-specific associations. One expected cell was below five for wasted study time by year, further limiting that test's interpretation. Full test statistics are provided in Appendix A.

---

## 6. Discussion

[PLACEHOLDER — Interpret only the final verified findings. Link to the theoretical framework and practical context without overstating causality or generalizability.]

---

## 7. Conclusion and Recommendations

[PLACEHOLDER — Draft concise conclusions and recommendations after final Discussion review.]

---

## 8. References

Mayer, R. C., Davis, J. H., & Schoorman, F. D. (1995). An integrative model of organizational trust. *Academy of Management Review, 20*(3), 709–734. https://doi.org/10.5465/amr.1995.9508080332

Metzger, M. J., & Flanagin, A. J. (2013). Credibility and trust of information in online environments: The use of cognitive heuristics. *Journal of Pragmatics, 59*, 210–220. https://doi.org/10.1016/j.pragma.2013.07.012

Sussman, S. W., & Siegal, W. S. (2003). Informational influence in organizations: An integrated approach to knowledge adoption. *Information Systems Research, 14*(1), 47–65. https://doi.org/10.1287/isre.14.1.47.14767

---

## Appendices

### Appendix A: Additional Statistical Tables

[PLACEHOLDER — Add reliability details, pairwise comparisons, and regression output as required.]

**Table A1. RQ2 subgroup chi-square tests**

| Outcome | Grouping | χ² (df = 2) | p | Expected cells < 5 |
|---|---|---:|---:|---:|
| Course registration influenced (≥3) | Year | 5.684 | .0583 | 0 |
| Course registration influenced (≥3) | College | 5.060 | .0797 | 0 |
| Add/drop influenced (≥3) | Year | 15.212 | .0005 | 0 |
| Add/drop influenced (≥3) | College | 14.690 | .0006 | 0 |
| Instructor choice influenced (≥3) | Year | 19.654 | .0001 | 0 |
| Instructor choice influenced (≥3) | College | 13.774 | .0010 | 0 |
| Department preference influenced (≥3) | Year | 15.713 | .0004 | 0 |
| Department preference influenced (≥3) | College | 9.258 | .0098 | 0 |
| Study materials influenced (≥3) | Year | 0.217 | .8970 | 0 |
| Study materials influenced (≥3) | College | 1.077 | .5837 | 0 |
| Any negative outcome | Year | 0.692 | .7077 | 0 |
| Any negative outcome | College | 0.337 | .8448 | 0 |
| Wasted time on outdated materials | Year | 0.229 | .8920 | 1 |
| Wasted time on outdated materials | College | 0.044 | .9782 | 0 |

*Note.* Tests are exploratory; no multiple-comparison adjustment is documented in the output. The wasted-time-by-year result includes one expected cell below five.

### Appendix B: Ethics Statement

[PLACEHOLDER — Team-owned ethics statement is to be completed separately in `ethics_statement.md`. This report should refer only to documented consent and anonymity practices and not claim an ethics approval that is not recorded.]
