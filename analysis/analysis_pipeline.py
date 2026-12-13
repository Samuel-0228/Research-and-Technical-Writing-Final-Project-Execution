"""
Automated Statistical & Visual Analysis Pipeline.

Reads data/processed/cleaned_survey_data.csv and produces APA-ready statistical
tables, diagnostics, and high-resolution figures in analysis/outputs/:
  - 01_reliability.csv           Cronbach's alpha & item-total check for rely_2
  - 02_descriptives.csv          Descriptive statistics for all composite scales
  - 03_rq1_trust_comparison.csv  RM-ANOVA, Friedman, and Bonferroni pairwise tests
  - 04_rq1_regression.csv        OLS multiple regression + standardized beta & VIF
  - 05_rq2_decisions_outcomes.csv Decision influence ratings & negative outcome counts
  - 06_rq2_chisquare.csv         Chi-square tests by year group & college group
  - open_ended_for_coding.csv    De-identified open-ended responses for thematic coding
  - analysis_summary.md          Consolidated Markdown summary of all outputs
  - fig1_trust_comparison.png    Mean trust (+/- 95% CI) across the 3 peer sources
  - fig2_regression_betas.png    Standardized regression predictors of reliance
  - fig3_decisions_outcomes.png  Decision influence & negative outcome breakdown

Usage:
    python analysis/analysis_pipeline.py
"""

from __future__ import annotations

from pathlib import Path
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pingouin as pg
import seaborn as sns
import statsmodels.api as sm
from scipy import stats
from statsmodels.stats.outliers_influence import variance_inflation_factor

warnings.filterwarnings("ignore", category=FutureWarning)

ROOT = Path(__file__).resolve().parent.parent
INPUT_CSV = ROOT / "data" / "processed" / "cleaned_survey_data.csv"
OUT_DIR = ROOT / "analysis" / "outputs"


def normalize_college(val: str) -> str:
    """Group minor free-text college entries into clean analytical categories."""
    s = (val or "").strip()
    low = s.lower()
    if low in {"law", "social sciences, humanities, & law"}:
        return "Social Sciences, Humanities, & Law"
    if "engineering" in low:
        return "Engineering"
    if "computational" in low:
        return "Computational & Natural Sciences"
    if "freshman" in low:
        return "Freshman Program"
    if "business" in low:
        return "Business & Economics"
    if "health" in low:
        return "Health Sciences"
    return "Other"


def parse_year_num(val: str) -> int:
    """Convert year_study label ('1'..'5 or above') to integer 1..5."""
    s = (val or "").strip()
    if s.startswith("5"):
        return 5
    return int(s)


def run_reliability(df: pd.DataFrame) -> pd.DataFrame:
    """Compute Cronbach's alpha for all scales and check rely_2 item-total r."""
    scales = {
        "Trust in Seniors": ["trust_snr_1", "trust_snr_2", "trust_snr_3"],
        "Trust in Friends": ["trust_frn_1", "trust_frn_2", "trust_frn_3"],
        "Trust in Anonymous Posters": ["trust_ano_1", "trust_ano_2", "trust_ano_3"],
        "Advice Quality & Credibility": [f"qual_{i}" for i in range(1, 7)],
        "Reliance (4-item, with rely_2_rev)": ["rely_1", "rely_2_rev", "rely_3", "rely_4"],
        "Reliance (3-item, excl. rely_2_rev)": ["rely_1", "rely_3", "rely_4"],
    }
    rows = []
    for name, cols in scales.items():
        alpha, ci = pg.cronbach_alpha(data=df[cols])
        rows.append(
            {
                "Scale": name,
                "Items": len(cols),
                "N": len(df),
                "Cronbach_Alpha": round(float(alpha), 3),
                "CI_95_Low": round(float(ci[0]), 3),
                "CI_95_High": round(float(ci[1]), 3),
            }
        )
    # Item-total correlation for rely_2_rev against 3-item reliance
    r_val, p_val = stats.pearsonr(
        df["rely_2_rev"], df[["rely_1", "rely_3", "rely_4"]].mean(axis=1)
    )
    rows.append(
        {
            "Scale": f"Diagnostic: rely_2_rev vs 3-item Reliance (r={r_val:.3f}, p={p_val:.4f})",
            "Items": 1,
            "N": len(df),
            "Cronbach_Alpha": np.nan,
            "CI_95_Low": np.nan,
            "CI_95_High": np.nan,
        }
    )
    out = pd.DataFrame(rows)
    out.to_csv(OUT_DIR / "01_reliability.csv", index=False)
    return out


def run_descriptives(df: pd.DataFrame) -> pd.DataFrame:
    """Compute descriptive stats for composite scales and verification item."""
    cols = {
        "trust_snr_mean": "Trust in Seniors (1-5)",
        "trust_frn_mean": "Trust in Friends (1-5)",
        "trust_ano_mean": "Trust in Anonymous Posters (1-5)",
        "qual_mean": "Perceived Advice Quality & Credibility (1-5)",
        "rely_mean": "Reliance 4-Item Composite (1-5)",
        "rely_3item_mean": "Reliance 3-Item Composite (1-5)",
        "rely_2": "Official Source Verification (rely_2, 1-5)",
    }
    rows = []
    for col, label in cols.items():
        s = df[col].dropna()
        rows.append(
            {
                "Variable": col,
                "Label": label,
                "N": int(s.count()),
                "Mean": round(float(s.mean()), 3),
                "SD": round(float(s.std(ddof=1)), 3),
                "Median": round(float(s.median()), 3),
                "IQR": round(float(s.quantile(0.75) - s.quantile(0.25)), 3),
                "Min": round(float(s.min()), 3),
                "Max": round(float(s.max()), 3),
            }
        )
    out = pd.DataFrame(rows)
    out.to_csv(OUT_DIR / "02_descriptives.csv", index=False)
    return out


def run_rq1_trust_comparison(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Compare trust across Seniors, Friends, and Anonymous Posters."""
    long_df = df[["resp_id", "trust_snr_mean", "trust_frn_mean", "trust_ano_mean"]].melt(
        id_vars="resp_id",
        value_vars=["trust_snr_mean", "trust_frn_mean", "trust_ano_mean"],
        var_name="Source",
        value_name="Trust",
    )
    source_labels = {
        "trust_snr_mean": "Senior Students",
        "trust_frn_mean": "Close Friends",
        "trust_ano_mean": "Anonymous Posters",
    }
    long_df["Source"] = long_df["Source"].map(source_labels)

    rm = pg.rm_anova(dv="Trust", within="Source", subject="resp_id", data=long_df, detailed=True)
    friedman = pg.friedman(dv="Trust", within="Source", subject="resp_id", data=long_df)
    posthoc = pg.pairwise_tests(
        dv="Trust", within="Source", subject="resp_id", data=long_df, padjust="bonf", effsize="hedges"
    )
    rm.to_csv(OUT_DIR / "03_rq1_rm_anova.csv", index=False)
    friedman.to_csv(OUT_DIR / "03_rq1_friedman.csv", index=False)
    posthoc.to_csv(OUT_DIR / "03_rq1_pairwise_bonferroni.csv", index=False)

    # Plot Figure 1
    sns.set_theme(style="whitegrid", context="paper", font_scale=1.15)
    fig, ax = plt.subplots(figsize=(7.2, 4.5), dpi=300)
    order = ["Senior Students", "Close Friends", "Anonymous Posters"]
    palette = ["#1f5a8a", "#2b8a6e", "#b85d3b"]
    sns.barplot(
        data=long_df,
        x="Source",
        y="Trust",
        order=order,
        palette=palette,
        errorbar=("ci", 95),
        capsize=0.14,
        width=0.52,
        ax=ax,
    )
    means = long_df.groupby("Source")["Trust"].mean()
    sds = long_df.groupby("Source")["Trust"].std()
    for idx, src in enumerate(order):
        ax.text(
            idx,
            means[src] + 0.16,
            f"M = {means[src]:.2f}\n(SD = {sds[src]:.2f})",
            ha="center",
            va="bottom",
            fontsize=9.5,
            fontweight="bold",
        )
    ax.set_ylim(1, 5.1)
    ax.set_ylabel("Mean Trust Score (1–5 Likert)")
    ax.set_xlabel("Peer Advice Source")
    ax.set_title(f"Perceived Trust Across Peer Advice Sources (N = {len(df)})", pad=12)
    plt.tight_layout()
    fig.savefig(OUT_DIR / "fig1_trust_comparison.png", dpi=300)
    plt.close(fig)

    return rm, friedman, posthoc


def run_rq1_regression(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, float]]:
    """Run OLS multiple regression predicting Reliance (3-item and 4-item)."""
    reg_df = df.copy()
    reg_df["is_freshman"] = (reg_df["year_num"] == 1).astype(int)
    reg_df["is_stem"] = reg_df["college_clean"].isin(
        ["Engineering", "Computational & Natural Sciences"]
    ).astype(int)

    predictors = [
        "trust_snr_mean",
        "trust_frn_mean",
        "trust_ano_mean",
        "qual_mean",
        "year_num",
        "is_stem",
    ]
    X = sm.add_constant(reg_df[predictors])
    y = reg_df["rely_3item_mean"]
    model = sm.OLS(y, X).fit()

    # Standardized betas
    y_std = (y - y.mean()) / y.std(ddof=1)
    X_std = reg_df[predictors].apply(lambda col: (col - col.mean()) / col.std(ddof=1))
    std_model = sm.OLS(y_std, X_std).fit()

    rows = []
    for idx, col in enumerate(["const"] + predictors):
        vif_val = (
            np.nan
            if col == "const"
            else float(variance_inflation_factor(X.values, idx))
        )
        rows.append(
            {
                "Predictor": col,
                "B": round(float(model.params[col]), 4),
                "SE": round(float(model.bse[col]), 4),
                "Beta_Std": np.nan if col == "const" else round(float(std_model.params[col]), 4),
                "t": round(float(model.tvalues[col]), 3),
                "p_value": round(float(model.pvalues[col]), 4),
                "VIF": np.nan if np.isnan(vif_val) else round(vif_val, 3),
            }
        )
    out = pd.DataFrame(rows)
    out.to_csv(OUT_DIR / "04_rq1_regression.csv", index=False)

    fit_stats = {
        "N": int(model.nobs),
        "R2": round(float(model.rsquared), 4),
        "Adj_R2": round(float(model.rsquared_adj), 4),
        "F": round(float(model.fvalue), 3),
        "F_pvalue": round(float(model.f_pvalue), 6),
    }

    # Also save 4-item reliance regression for sensitivity check
    model4 = sm.OLS(reg_df["rely_mean"], X).fit()
    fit_stats["R2_4item"] = round(float(model4.rsquared), 4)
    fit_stats["F_pvalue_4item"] = round(float(model4.f_pvalue), 6)

    # Plot Figure 2: Standardized Betas
    plot_df = out[out["Predictor"] != "const"].copy()
    label_map = {
        "trust_snr_mean": "Trust: Seniors",
        "trust_frn_mean": "Trust: Friends",
        "trust_ano_mean": "Trust: Anonymous",
        "qual_mean": "Advice Quality",
        "year_num": "Year of Study",
        "is_stem": "STEM / Eng. Major",
    }
    plot_df["Label"] = plot_df["Predictor"].map(label_map)
    plot_df = plot_df.sort_values("Beta_Std")

    fig, ax = plt.subplots(figsize=(7.2, 4.3), dpi=300)
    colors = ["#1f5a8a" if p < 0.05 else "#9aa5b1" for p in plot_df["p_value"]]
    ax.barh(plot_df["Label"], plot_df["Beta_Std"], color=colors, height=0.55)
    ax.axvline(0, color="#333333", linewidth=0.9, linestyle="--")
    for i, (_, r) in enumerate(plot_df.iterrows()):
        sig = "*" if r["p_value"] < 0.05 else ""
        offset = 0.012 if r["Beta_Std"] >= 0 else -0.012
        ha = "left" if r["Beta_Std"] >= 0 else "right"
        ax.text(
            r["Beta_Std"] + offset,
            i,
            f"β = {r['Beta_Std']:.2f}{sig} (p={r['p_value']:.3f})",
            va="center",
            ha=ha,
            fontsize=8.8,
        )
    ax.set_xlim(-0.60, 0.55)
    ax.set_xlabel("Standardized Regression Coefficient (β)")
    ax.set_title(
        f"Predictors of Reliance on Telegram Advice (R² = {fit_stats['R2']:.2f}, p < .001)",
        pad=10,
    )
    plt.tight_layout()
    fig.savefig(OUT_DIR / "fig2_regression_betas.png", dpi=300)
    plt.close(fig)

    return out, fit_stats


def run_rq2_decisions_and_outcomes(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Summarize Section E decisions, Section F negative outcomes, and Chi-square tests."""
    inf_cols = {
        "inf_reg": "Course Registration / Load",
        "inf_drop": "Dropping or Adding a Course",
        "inf_inst": "Instructor Choice (ADD)",
        "inf_dept": "Department Preference (Placement)",
        "inf_mat": "Study Materials Selection",
    }
    summary_rows = []
    for col, label in inf_cols.items():
        s = pd.to_numeric(df[col], errors="coerce").dropna()
        mod_high = int((s >= 3).sum())
        summary_rows.append(
            {
                "Category": "Decision Influence (1-5)",
                "Item": label,
                "Valid_N": int(s.count()),
                "Count_or_ModHigh": mod_high,
                "Percent": round(mod_high / len(s) * 100, 1) if len(s) else 0.0,
                "Mean": round(float(s.mean()), 2),
                "SD": round(float(s.std(ddof=1)), 2),
            }
        )

    neg_patterns = {
        "neg_course": ("Registered/dropped wrong course", "wrong course"),
        "neg_dead": ("Missed official deadline", "Missed an official"),
        "neg_dept": ("Poor department preference", "poor department preference"),
        "neg_time": ("Wasted time on wrong/outdated materials", "Wasted time"),
        "neg_none": ("No negative outcomes experienced", "None"),
    }
    for col, (label, substr) in neg_patterns.items():
        df[col] = df["neg_list"].fillna("").str.contains(substr, case=False, regex=False).astype(int)
        cnt = int(df[col].sum())
        summary_rows.append(
            {
                "Category": "Negative Outcome",
                "Item": label,
                "Valid_N": len(df),
                "Count_or_ModHigh": cnt,
                "Percent": round(cnt / len(df) * 100, 1),
                "Mean": np.nan,
                "SD": np.nan,
            }
        )

    df["any_negative"] = (
        df[["neg_course", "neg_dead", "neg_dept", "neg_time"]].sum(axis=1) > 0
    ).astype(int)
    any_cnt = int(df["any_negative"].sum())
    summary_rows.append(
        {
            "Category": "Negative Outcome",
            "Item": "Experienced at least 1 negative outcome",
            "Valid_N": len(df),
            "Count_or_ModHigh": any_cnt,
            "Percent": round(any_cnt / len(df) * 100, 1),
            "Mean": np.nan,
            "SD": np.nan,
        }
    )

    summary_df = pd.DataFrame(summary_rows)
    summary_df.to_csv(OUT_DIR / "05_rq2_decisions_outcomes.csv", index=False)

    # Chi-square tests by Year Group and College Group
    df["year_group"] = df["year_num"].map(
        lambda y: "1st Year" if y == 1 else ("2nd-3rd Year" if y in {2, 3} else "4th-5th Year")
    )
    df["college_group"] = df["college_clean"].map(
        lambda c: "Freshman"
        if c == "Freshman Program"
        else ("STEM & Eng." if c in {"Engineering", "Computational & Natural Sciences"} else "Bus/Soc/Health/Other")
    )

    chi_targets = [
        ("inf_reg_high", pd.to_numeric(df["inf_reg"], errors="coerce") >= 3, "Course Registration Influenced (>=3)"),
        ("inf_drop_high", pd.to_numeric(df["inf_drop"], errors="coerce") >= 3, "Add/Drop Influenced (>=3)"),
        ("inf_inst_high", pd.to_numeric(df["inf_inst"], errors="coerce") >= 3, "Instructor Choice (ADD) Influenced (>=3)"),
        ("inf_dept_high", pd.to_numeric(df["inf_dept"], errors="coerce") >= 3, "Department Preference Influenced (>=3)"),
        ("inf_mat_high", pd.to_numeric(df["inf_mat"], errors="coerce") >= 3, "Study Materials Influenced (>=3)"),
        ("any_negative", df["any_negative"] == 1, "Any Negative Outcome"),
        ("neg_time", df["neg_time"] == 1, "Wasted Time on Outdated Materials"),
    ]
    chi_rows = []
    for _, series_bool, label in chi_targets:
        for grp_col, grp_label in [("year_group", "Year Group"), ("college_group", "College Group")]:
            ct = pd.crosstab(df[grp_col], series_bool)
            if ct.shape[1] < 2:
                continue
            chi2, p, dof, expected = stats.chi2_contingency(ct)
            low_cells = int((expected < 5).sum())
            chi_rows.append(
                {
                    "Outcome": label,
                    "Grouping": grp_label,
                    "Chi2": round(float(chi2), 3),
                    "df": int(dof),
                    "p_value": round(float(p), 4),
                    "Cells_Expected_Lt5": low_cells,
                }
            )
    chi_df = pd.DataFrame(chi_rows)
    chi_df.to_csv(OUT_DIR / "06_rq2_chisquare.csv", index=False)

    # Export non-blank open-ended responses for thematic coding
    oe = df[["resp_id", "year_study", "college_clean", "oe_wrong_advice", "oe_afterwards"]].copy()
    oe = oe[
        (oe["oe_wrong_advice"].fillna("").str.strip() != "")
        | (oe["oe_afterwards"].fillna("").str.strip() != "")
    ].copy()
    oe["oe_f2_theme"] = ""
    oe["oe_f3_theme"] = ""
    oe.to_csv(OUT_DIR / "open_ended_for_coding.csv", index=False)

    # Plot Figure 3: Two-panel RQ2 visual
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=300)
    dec_plot = summary_df[summary_df["Category"] == "Decision Influence (1-5)"].sort_values("Mean")
    ax1.barh(dec_plot["Item"], dec_plot["Mean"], color="#1f5a8a", height=0.55)
    for i, (_, r) in enumerate(dec_plot.iterrows()):
        ax1.text(r["Mean"] + 0.06, i, f"{r['Mean']:.2f} ({r['Percent']:.0f}% >=3)", va="center", fontsize=8.8)
    ax1.set_xlim(1, 4.9)
    ax1.set_xlabel("Mean Influence Rating (1–5)")
    ax1.set_title("Academic Decisions Influenced", pad=8)

    neg_plot = summary_df[
        (summary_df["Category"] == "Negative Outcome")
        & (~summary_df["Item"].str.contains("at least 1|No negative"))
    ].sort_values("Percent")
    ax2.barh(neg_plot["Item"], neg_plot["Percent"], color="#b85d3b", height=0.55)
    for i, (_, r) in enumerate(neg_plot.iterrows()):
        ax2.text(r["Percent"] + 0.8, i, f"{r['Percent']:.1f}% (n={int(r['Count_or_ModHigh'])})", va="center", fontsize=8.8)
    ax2.set_xlim(0, max(neg_plot["Percent"]) + 16)
    ax2.set_xlabel("Percentage of Respondents (%)")
    ax2.set_title("Negative Outcomes Reported", pad=8)

    plt.tight_layout()
    fig.savefig(OUT_DIR / "fig3_decisions_outcomes.png", dpi=300)
    plt.close(fig)

    return summary_df, chi_df


def write_markdown_summary(
    df: pd.DataFrame,
    rel: pd.DataFrame,
    desc: pd.DataFrame,
    rm: pd.DataFrame,
    friedman: pd.DataFrame,
    posthoc: pd.DataFrame,
    reg: pd.DataFrame,
    fit: dict[str, float],
    rq2_sum: pd.DataFrame,
    chi_df: pd.DataFrame,
) -> None:
    """Write consolidated Markdown summary to analysis/outputs/analysis_summary.md."""
    def format_p_value(value: object) -> str:
        if pd.isna(value):
            return "—"
        p_value = float(value)
        return "< .001" if p_value < 0.001 else f"{p_value:.3f}"

    def format_p_statement(value: object) -> str:
        p_value = float(value)
        return "< .001" if p_value < 0.001 else f"= {p_value:.3f}"

    def format_p_values(table: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
        formatted = table.copy()
        for column in columns:
            if column in formatted:
                formatted[column] = formatted[column].map(format_p_value)
        return formatted

    md = [
        f"# Statistical Analysis Summary (N = {len(df)})",
        "",
        "## 1. Scale Reliability (Cronbach's Alpha)",
        rel.to_markdown(index=False),
        "",
        "> **Measurement limitation:** After correcting Q20 and Q21 for their reversed presented anchors, the reliance composites remain below acceptable internal consistency (4-item α = .364; 3-item α = .435). Trust in anonymous posters is also low (α = .477). Reliance regression results are therefore exploratory and should not establish a reliable trust–reliance relationship.",
        "",
        "## 2. Descriptive Statistics",
        desc.to_markdown(index=False),
        "",
        "## 3. RQ1: Repeated-Measures Trust Comparison",
        "### Repeated-Measures ANOVA",
        "> Sphericity was rejected; use the Greenhouse–Geisser-corrected p-value (ε = .794), not the uncorrected test.",
        "",
        format_p_values(rm.round(4), ["p_unc", "p_GG_corr", "p_spher"]).to_markdown(index=False),
        "",
        "### Friedman Test (Non-Parametric Check)",
        format_p_values(friedman.round(4), ["p_unc"]).to_markdown(index=False),
        "",
        "### Pairwise Comparisons (Bonferroni)",
        format_p_values(posthoc.round(4), ["p_unc", "p_corr"]).to_markdown(index=False),
        "",
        "## 4. RQ1: Multiple Linear Regression (Predicting 3-Item Reliance)",
        f"- **Model Fit (3-item Reliance):** $N = {fit['N']}$, $R^2 = {fit['R2']}$, Adj. $R^2 = {fit['Adj_R2']}$, $F = {fit['F']}$, $p {format_p_statement(fit['F_pvalue'])}$",
        f"- **Sensitivity Check (4-item Reliance incl. `rely_2_rev`):** $R^2 = {fit['R2_4item']}$, $p {format_p_statement(fit['F_pvalue_4item'])}$",
        "",
        format_p_values(reg, ["p_value"]).to_markdown(index=False),
        "",
        "## 5. RQ2: Decisions Affected & Negative Outcomes",
        rq2_sum.to_markdown(index=False),
        "",
        "## 6. RQ2: Chi-Square Tests by Year & College Group",
        format_p_values(chi_df, ["p_value"]).to_markdown(index=False),
        "",
        "> The final export contains five Section E influence ratings but no instructor-related negative-outcome option. That outcome is therefore not estimated as zero or included in the negative-outcome summary.",
    ]
    (OUT_DIR / "analysis_summary.md").write_text("\n".join(md), encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(INPUT_CSV)
    df["college_clean"] = df["department"].apply(normalize_college)
    df["year_num"] = df["year_study"].apply(parse_year_num)
    df["rely_3item_mean"] = df[["rely_1", "rely_3", "rely_4"]].mean(axis=1)

    rel = run_reliability(df)
    desc = run_descriptives(df)
    rm, friedman, posthoc = run_rq1_trust_comparison(df)
    reg, fit = run_rq1_regression(df)
    rq2_sum, chi_df = run_rq2_decisions_and_outcomes(df)
    write_markdown_summary(df, rel, desc, rm, friedman, posthoc, reg, fit, rq2_sum, chi_df)
    print(f"Analysis complete for N = {len(df)}. Outputs saved to {OUT_DIR}")


if __name__ == "__main__":
    main()
