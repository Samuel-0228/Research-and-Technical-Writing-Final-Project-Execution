# Statistical Analysis Summary (N = 116)

## 1. Scale Reliability (Cronbach's Alpha)
| Scale                                                          |   Items |   N |   Cronbach_Alpha |   CI_95_Low |   CI_95_High |
|:---------------------------------------------------------------|--------:|----:|-----------------:|------------:|-------------:|
| Trust in Seniors                                               |       3 | 116 |            0.839 |       0.781 |        0.884 |
| Trust in Friends                                               |       3 | 116 |            0.76  |       0.674 |        0.827 |
| Trust in Anonymous Posters                                     |       3 | 116 |            0.477 |       0.288 |        0.623 |
| Advice Quality & Credibility                                   |       6 | 116 |            0.755 |       0.679 |        0.818 |
| Reliance (4-item, with rely_2_rev)                             |       4 | 116 |           -1.525 |      -2.369 |       -0.85  |
| Reliance (3-item, excl. rely_2_rev)                            |       3 | 116 |           -0.583 |      -1.157 |       -0.143 |
| Diagnostic: rely_2_rev vs 3-item Reliance (r=-0.434, p=0.0000) |       1 | 116 |          nan     |     nan     |      nan     |

> **Measurement limitation:** The reliance composites have negative Cronbach's alpha, and trust in anonymous posters has low internal consistency (α = .477). The three-item reliance regression is treated as exploratory and does not establish a reliable trust–reliance relationship; the RQ1 reliance finding is inconclusive with this measure.

## 2. Descriptive Statistics
| Variable        | Label                                        |   N |   Mean |    SD |   Median |   IQR |   Min |   Max |
|:----------------|:---------------------------------------------|----:|-------:|------:|---------:|------:|------:|------:|
| trust_snr_mean  | Trust in Seniors (1-5)                       | 116 |  3.572 | 0.946 |    4     | 1.333 | 1.333 | 5     |
| trust_frn_mean  | Trust in Friends (1-5)                       | 116 |  3.767 | 0.813 |    4     | 1.333 | 1.333 | 5     |
| trust_ano_mean  | Trust in Anonymous Posters (1-5)             | 116 |  2.586 | 0.6   |    2.667 | 0.75  | 1.333 | 4.333 |
| qual_mean       | Perceived Advice Quality & Credibility (1-5) | 116 |  3.336 | 0.616 |    3.333 | 0.833 | 1.833 | 4.667 |
| rely_mean       | Reliance 4-Item Composite (1-5)              | 116 |  3.006 | 0.353 |    3     | 0.5   | 1.75  | 4     |
| rely_3item_mean | Reliance 3-Item Composite (1-5)              | 116 |  2.842 | 0.49  |    3     | 0.333 | 1.667 | 4     |
| rely_2          | Official Source Verification (rely_2, 1-5)   | 116 |  2.5   | 1.123 |    2     | 1     | 1     | 5     |

## 3. RQ1: Repeated-Measures Trust Comparison
### Repeated-Measures ANOVA
> Sphericity was rejected; use the Greenhouse–Geisser-corrected p-value (ε = .794), not the uncorrected test.

| Source   |       SS |   DF |      MS |        F | p_unc   | p_GG_corr   |      ng2 |      eps |   sphericity |   W_spher | p_spher   |
|:---------|---------:|-----:|--------:|---------:|:--------|:------------|---------:|---------:|-------------:|----------:|:----------|
| Source   |  92.9828 |    2 | 46.4914 |  86.2452 | < .001  | < .001      |   0.2968 |   0.7942 |            0 |    0.7408 | < .001    |
| Error    | 123.984  |  230 |  0.5391 | nan      | —       | —           | nan      | nan      |          nan |  nan      | —         |

### Friedman Test (Non-Parametric Check)
| Source   |      W |   ddof1 |       Q | p_unc   |
|:---------|-------:|--------:|--------:|:--------|
| Source   | 0.3059 |       2 | 70.9769 | < .001  |

### Pairwise Comparisons (Bonferroni)
| Contrast   | A                 | B               | Paired   | Parametric   |        T |   dof | alternative   | p_unc   | p_corr   | p_adjust   |      BF10 |   hedges |
|:-----------|:------------------|:----------------|:---------|:-------------|---------:|------:|:--------------|:--------|:---------|:-----------|----------:|---------:|
| Source     | Anonymous Posters | Close Friends   | True     | True         | -10.8728 |   115 | two-sided     | < .001  | < .001   | bonf       | 2.25e+16  |  -1.6469 |
| Source     | Anonymous Posters | Senior Students | True     | True         |  -9.1847 |   115 | two-sided     | < .001  | < .001   | bonf       | 3.112e+12 |  -1.2403 |
| Source     | Close Friends     | Senior Students | True     | True         |   2.8919 |   115 | two-sided     | 0.005   | 0.014    | bonf       | 5.326     |   0.2208 |

## 4. RQ1: Multiple Linear Regression (Predicting 3-Item Reliance)
- **Model Fit (3-item Reliance):** $N = 116$, $R^2 = 0.2716$, Adj. $R^2 = 0.2315$, $F = 6.774$, $p < .001$
- **Sensitivity Check (4-item Reliance incl. `rely_2_rev`):** $R^2 = 0.0625$, $p = 0.306$

| Predictor      |       B |     SE |   Beta_Std |      t | p_value   |     VIF |
|:---------------|--------:|-------:|-----------:|-------:|:----------|--------:|
| const          |  3.1854 | 0.3354 |   nan      |  9.497 | < .001    | nan     |
| trust_snr_mean | -0.1867 | 0.0722 |    -0.36   | -2.586 | 0.011     |   2.901 |
| trust_frn_mean |  0.0425 | 0.0748 |     0.0704 |  0.568 | 0.572     |   2.304 |
| trust_ano_mean |  0.2081 | 0.0752 |     0.2549 |  2.767 | 0.007     |   1.269 |
| qual_mean      | -0.04   | 0.1013 |    -0.0502 | -0.395 | 0.694     |   2.42  |
| year_num       | -0.0906 | 0.0422 |    -0.2001 | -2.147 | 0.034     |   1.299 |
| is_stem        | -0.0277 | 0.0874 |    -0.0282 | -0.316 | 0.752     |   1.191 |

## 5. RQ2: Decisions Affected & Negative Outcomes
| Category                 | Item                                    |   Valid_N |   Count_or_ModHigh |   Percent |   Mean |     SD |
|:-------------------------|:----------------------------------------|----------:|-------------------:|----------:|-------:|-------:|
| Decision Influence (1-5) | Course Registration / Load              |       115 |                 61 |      53   |   2.55 |   1.33 |
| Decision Influence (1-5) | Dropping or Adding a Course             |       113 |                 40 |      35.4 |   2.13 |   1.11 |
| Decision Influence (1-5) | Instructor Choice (ADD)                 |       112 |                 46 |      41.1 |   2.36 |   1.31 |
| Decision Influence (1-5) | Department Preference (Placement)       |       109 |                 38 |      34.9 |   2.26 |   1.44 |
| Decision Influence (1-5) | Study Materials Selection               |       110 |                 82 |      74.5 |   3.31 |   1.36 |
| Negative Outcome         | Registered/dropped wrong course         |       116 |                 28 |      24.1 | nan    | nan    |
| Negative Outcome         | Missed official deadline                |       116 |                 16 |      13.8 | nan    | nan    |
| Negative Outcome         | Poor department preference              |       116 |                 16 |      13.8 | nan    | nan    |
| Negative Outcome         | Wasted time on wrong/outdated materials |       116 |                 27 |      23.3 | nan    | nan    |
| Negative Outcome         | No negative outcomes experienced        |       116 |                 49 |      42.2 | nan    | nan    |
| Negative Outcome         | Experienced at least 1 negative outcome |       116 |                 73 |      62.9 | nan    | nan    |

## 6. RQ2: Chi-Square Tests by Year & College Group
| Outcome                                  | Grouping      |   Chi2 |   df | p_value   |   Cells_Expected_Lt5 |
|:-----------------------------------------|:--------------|-------:|-----:|:----------|---------------------:|
| Course Registration Influenced (>=3)     | Year Group    |  5.684 |    2 | 0.058     |                    0 |
| Course Registration Influenced (>=3)     | College Group |  5.06  |    2 | 0.080     |                    0 |
| Add/Drop Influenced (>=3)                | Year Group    | 15.212 |    2 | < .001    |                    0 |
| Add/Drop Influenced (>=3)                | College Group | 14.69  |    2 | < .001    |                    0 |
| Instructor Choice (ADD) Influenced (>=3) | Year Group    | 19.654 |    2 | < .001    |                    0 |
| Instructor Choice (ADD) Influenced (>=3) | College Group | 13.774 |    2 | 0.001     |                    0 |
| Department Preference Influenced (>=3)   | Year Group    | 15.713 |    2 | < .001    |                    0 |
| Department Preference Influenced (>=3)   | College Group |  9.258 |    2 | 0.010     |                    0 |
| Study Materials Influenced (>=3)         | Year Group    |  0.217 |    2 | 0.897     |                    0 |
| Study Materials Influenced (>=3)         | College Group |  1.077 |    2 | 0.584     |                    0 |
| Any Negative Outcome                     | Year Group    |  0.692 |    2 | 0.708     |                    0 |
| Any Negative Outcome                     | College Group |  0.337 |    2 | 0.845     |                    0 |
| Wasted Time on Outdated Materials        | Year Group    |  0.229 |    2 | 0.892     |                    1 |
| Wasted Time on Outdated Materials        | College Group |  0.044 |    2 | 0.978     |                    0 |

> The final export contains E2 influence ratings but no instructor-related negative-outcome option. That outcome is therefore not estimated as zero or included in the negative-outcome summary.