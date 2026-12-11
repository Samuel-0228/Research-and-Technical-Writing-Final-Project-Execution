# Pilot Reliability Output (Indicative Only)

**Source Data:** [`pilot-study/pilot_responses.csv`](pilot_responses.csv) ($N = 10$ pilot respondents)  
**Script:** [`analysis/pilot_reliability.py`](../analysis/pilot_reliability.py)

---

## Cronbach's Alpha Results ($N = 10$)

| Scale | Items ($k$) | Valid $n$ | Cronbach's $\alpha$ | Interpretation (Indicative Only) |
| :--- | :---: | :---: | :---: | :--- |
| **Trust in Seniors** (`trust_snr_1`–`3`) | 3 | 10 | `0.443` | Below `0.70` (small-sample pilot; 3-item scale) |
| **Trust in Friends** (`trust_frn_1`–`3`) | 3 | 10 | `0.580` | Moderate for $N = 10$, below `0.70` |
| **Trust in Anonymous Posters** (`trust_ano_1`–`3`) | 3 | 10 | `0.164` | Low consistency in $N = 10$ pilot |
| **Advice Quality & Credibility** (`qual_1`–`6`) | 6 | 10 | `0.616` | Approaching `0.70` even at $N = 10$ |
| **Reliance** (`rely_1`, `rely_2_rev`, `rely_3`, `rely_4`) | 4 | 10 | `0.048` | Low consistency after correcting Q20/Q21 presentation anchors |

---

## Methodological Notes

- **Small-Sample Sensitivity:** With $N = 10$, Cronbach's $\alpha$ estimates are unstable and purely indicative; formal reliability thresholds ($\alpha \ge 0.70$) will be evaluated on the main survey sample ($N = 150\text{--}200$).
- **Note on Q20/Q21 correction:** The survey displayed 1 = Always and 5 = Never for both Q20 and Q21, although the intended anchors were 1 = Never and 5 = Always. The pilot and main-study data cleaning now reverse both raw items before constructing the reliance measures. The corrected pilot four-item reliance alpha was `0.048`, so reliance remains weakly measured and should be interpreted cautiously.
