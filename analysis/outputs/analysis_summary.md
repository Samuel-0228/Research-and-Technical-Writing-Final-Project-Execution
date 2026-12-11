# Statistical Analysis Summary (N = 116)

## 1. Scale Reliability (Cronbach's Alpha)
| Scale                                                         |   Items |   N |   Cronbach_Alpha |   CI_95_Low |   CI_95_High |
|:--------------------------------------------------------------|--------:|----:|-----------------:|------------:|-------------:|
| Trust in Seniors                                              |       3 | 116 |            0.839 |       0.781 |        0.884 |
| Trust in Friends                                              |       3 | 116 |            0.76  |       0.674 |        0.827 |
| Trust in Anonymous Posters                                    |       3 | 116 |            0.477 |       0.288 |        0.623 |
| Advice Quality & Credibility                                  |       6 | 116 |            0.755 |       0.679 |        0.818 |
| Reliance (4-item, with rely_2_rev)                            |       4 | 116 |            0.364 |       0.151 |        0.534 |
| Reliance (3-item, excl. rely_2_rev)                           |       3 | 116 |            0.435 |       0.23  |        0.592 |
| Diagnostic: rely_2_rev vs 3-item Reliance (r=0.081, p=0.3879) |       1 | 116 |          nan     |     nan     |      nan     |

> **Measurement limitation:** After correcting Q20 and Q21 for their reversed presented anchors, the reliance composites remain below acceptable internal consistency (4-item α = .364; 3-item α = .435). Trust in anonymous posters is also low (α = .477). Reliance regression results are therefore exploratory and should not establish a reliable trust–reliance relationship.

## 2. Descriptive Statistics
| Variable        | Label                                        |   N |   Mean |    SD |   Median |   IQR |   Min |   Max |
|:----------------|:---------------------------------------------|----:|-------:|------:|---------:|------:|------:|------:|
| trust_snr_mean  | Trust in Seniors (1-5)                       | 116 |  3.572 | 0.946 |    4     | 1.333 | 1.333 | 5     |
| trust_frn_mean  | Trust in Friends (1-5)                       | 116 |  3.767 | 0.813 |    4     | 1.333 | 1.333 | 5     |
| trust_ano_mean  | Trust in Anonymous Posters (1-5)             | 116 |  2.586 | 0.6   |    2.667 | 0.75  | 1.333 | 4.333 |
| qual_mean       | Perceived Advice Quality & Credibility (1-5) | 116 |  3.336 | 0.616 |    3.333 | 0.833 | 1.833 | 4.667 |
| rely_mean       | Reliance 4-Item Composite (1-5)              | 116 |  2.752 | 0.606 |    2.75  | 0.625 | 1.5   | 4.25  |
| rely_3item_mean | Reliance 3-Item Composite (1-5)              | 116 |  2.836 | 0.686 |    2.833 | 1     | 1.667 | 4.333 |
| rely_2          | Official Source Verification (rely_2, 1-5)   | 116 |  3.5   | 1.123 |    4     | 1     | 1     | 5     |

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
- **Model Fit (3-item Reliance):** $N = 116$, $R^2 = 0.2492$, Adj. $R^2 = 0.2079$, $F = 6.031$, $p < .001$
- **Sensitivity Check (4-item Reliance incl. `rely_2_rev`):** $R^2 = 0.1802$, $p = 0.001$

| Predictor      |       B |     SE |   Beta_Std |      t | p_value   |     VIF |
|:---------------|--------:|-------:|-----------:|-------:|:----------|--------:|
| const          |  2.0568 | 0.4763 |   nan      |  4.318 | < .001    | nan     |
| trust_snr_mean |  0.3642 | 0.1025 |     0.5021 |  3.552 | < .001    |   2.901 |
| trust_frn_mean | -0.0125 | 0.1063 |    -0.0148 | -0.117 | 0.907     |   2.304 |
| trust_ano_mean |  0.0062 | 0.1068 |     0.0055 |  0.058 | 0.954     |   1.269 |
| qual_mean      | -0.0266 | 0.1438 |    -0.0239 | -0.185 | 0.854     |   2.42  |
| year_num       | -0.1475 | 0.0599 |    -0.2329 | -2.462 | 0.015     |   1.299 |
| is_stem        | -0.0641 | 0.1242 |    -0.0468 | -0.517 | 0.607     |   1.191 |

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