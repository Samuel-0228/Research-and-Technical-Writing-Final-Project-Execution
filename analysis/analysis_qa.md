# Analysis QA and Technical Review

**Review date:** December 9, 2026  
**Frozen export:** `data/raw/final-survey-responses.csv`  
**Analysis input:** `data/processed/cleaned_survey_data.csv`

## Reproducibility checks

- The raw export contains 116 rows. The cleaning script reports 0 declined-consent rows, 0 incomplete Likert records, and 116 complete cases.
- All required survey variables are mapped from the frozen export. The cleaner now preserves the five Section E2 influence ratings, rejects missing consent, and fails clearly if required headers are absent.
- Regenerating the cleaned file matches the prior file on all shared fields. The prior file included an empty `dec_list` column that was not present in the raw export; it is no longer emitted.
- The raw export was not modified.
- Automated text redaction covers AAU ID, email, and @handle patterns only; manually review open-ended responses for names or other identifying details before publishing.
- The analysis pipeline ran successfully in the project virtual environment and regenerated the summary, tables, and figures for **N = 116**.
- The pipeline’s chi-square output reports one expected cell below 5 for the wasted-time outcome by year group; interpret that test cautiously.

To reproduce from the repository root:

```bash
source venv/bin/activate
python data/clean_survey_data.py data/raw/final-survey-responses.csv
python analysis/analysis_pipeline.py
```

## Provisional report text

**Analysis methods.** The 116 consented records with complete Likert items were processed using the documented cleaning script and analyzed in Python. Internal consistency was assessed with Cronbach’s alpha. Trust ratings for senior students, close friends, and anonymous posters were compared using repeated-measures ANOVA; because sphericity was rejected, Greenhouse–Geisser-corrected results are reported. A Friedman test was used as a non-parametric sensitivity check, and paired comparisons used Bonferroni adjustment. The planned reliance-composite regression was calculated for technical review, but its outcome measure had negative internal consistency and the model is therefore treated as exploratory, not confirmatory.

**Trust comparison results.** Mean trust was higher for close friends (M = 3.77, SD = 0.81) and senior students (M = 3.57, SD = 0.95) than for anonymous posters (M = 2.59, SD = 0.60). The Greenhouse–Geisser-corrected repeated-measures test showed differences across sources, F(1.59, 182.67) = 86.25, p < .001, generalized η² = .297. The Friedman test was consistent with this result, Q(2) = 70.98, p < .001. Bonferroni-adjusted comparisons showed a difference between friends and seniors (p = .014); anonymous posters received lower trust ratings than friends and seniors (both adjusted p-values < .001). Interpret the anonymous-source comparison cautiously because that scale had low internal consistency (α = .477).

## RQ1: Trust comparisons

Mean trust was highest for close friends (**M = 3.77, SD = 0.81**), followed by senior students (**M = 3.57, SD = 0.95**) and anonymous posters (**M = 2.59, SD = 0.60**), on the 1–5 scale.

The repeated-measures comparison indicates differences among sources, Greenhouse–Geisser-corrected **F**(1.59, 182.67) = 86.25, *p* < .001, generalized η² = .297 (ε = .794). The Friedman check also indicates differences (**Q** = 70.98, *p* < .001). Bonferroni-adjusted pairwise comparisons show that trust in friends differs from trust in seniors (*p* = .014), while anonymous posters score below both (*p* < .001 for each comparison).

## Measurement and model cautions

- Trust in anonymous posters has low internal consistency (**α = .477**); conclusions based on its three-item mean should be qualified.
- Both reliance composites have **negative Cronbach’s alpha**: α = −1.525 for the four-item score and α = −.583 for the three-item score. The reverse-coded official-source-check item is negatively correlated with the three-item score (**r = −.434**), and the three included reliance items also show inconsistent inter-item relationships.
- The pipeline computes an OLS model using the three-item reliance mean (R² = .272, adjusted R² = .232, **F**(6, 109) = 6.77, *p* < .001). Because the outcome scale is not internally consistent, these estimates are **exploratory only** and should not be presented as validated confirmatory evidence that trust predicts reliance. Do not silently drop, reverse, or reweight items after seeing the results. The group should inspect the wording and response mapping and agree on a defensible analysis before making an RQ1 reliance claim.
- Basic residual diagnostics did not flag strong non-normality or heteroscedasticity (Shapiro–Wilk *p* = .179; Breusch–Pagan *p* = .269). The largest Cook’s distance was .145, above the 4/N screening value (.034); review influence before interpreting the exploratory model. Passing these diagnostics does not remedy the unreliable outcome measure.
- Very small p-values are displayed as *p* < .001 in the Markdown summary; they are not zero.

## RQ2: Decisions and reported outcomes

- Among valid ratings, study-material selection had the highest proportion rated at least 3 (**82/110, 74.5%**). Valid denominators differ by item because “Not Applicable” answers are not treated as ratings.
- The final raw export includes the five Section E2 influence-rating fields. It does not include the separate E1 decision checklist described in the instrument, so E1 selection frequencies are not available from this export.
- Reported adverse outcomes in the export include wrong course (**28/116, 24.1%**), missed deadline (**16/116, 13.8%**), poor department preference (**16/116, 13.8%**), and wasted time on materials (**27/116, 23.3%**). At least one of these was reported by **73/116 (62.9%)**.
- The instrument documentation lists an unsuitable-instructor outcome, but that option does not appear in the final export. The analysis no longer reports it as zero; the team should confirm the final form wording and describe this as an unmeasured outcome if unresolved.
- Six respondents selected “None” together with at least one adverse outcome. The options are therefore not mutually exclusive in the observed data; explain the overlap and do not treat the “None” count as the exact complement of the adverse-outcome count.

## Limits and handoffs

- The sample is Telegram-recruited and non-probability-based; findings should not be generalized to all AAU undergraduates or framed causally.
- The year-of-study counts are 23, 34, 39, 15, and 5 for years 1 through 5+. First-year respondents are **19.8%** of the sample, slightly below the tracker’s 20% soft-quota marker.
- Samuel Yeshambel’s reproducibility and technical QA work is complete for this run. Before report submission, Temesgen should reconcile the final response tracker with the validated dataset; Yabtsega should finish open-ended coding and the independent coding check; and the group should decide how to handle the unreliable RQ1 reliance measure.
