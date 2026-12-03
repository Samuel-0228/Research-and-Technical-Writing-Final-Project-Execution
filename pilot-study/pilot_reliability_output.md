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
| **Reliance** (`rely_1`, `rely_2_rev`, `rely_3`, `rely_4`) | 4 | 10 | `-1.479` | Negative covariance after reverse-coding `rely_2` |

---

## Methodological Notes

- **Small-Sample Sensitivity:** With $N = 10$, Cronbach's $\alpha$ estimates are unstable and purely indicative; formal reliability thresholds ($\alpha \ge 0.70$) will be evaluated on the main survey sample ($N = 150\text{--}200$).
- **Note on `rely_2` (Checking Official Sources):** In the pilot sample, reverse-coding `rely_2` produced a negative $\alpha$ (`-1.479`), indicating that students who frequently follow or act on Telegram advice may *also* frequently check official AAU sources rather than treating the two behaviors as opposites. During main-study analysis, `rely_2` should be checked via item-total correlation and, if needed, reported separately as a verification-behavior indicator while computing the reliance composite from `rely_1`, `rely_3`, and `rely_4`.
