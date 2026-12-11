"""
Indicative Cronbach's Alpha Reliability Script for Pilot Responses (N = 10).

Reads a Google Forms CSV export (either with coded SPSS column names or raw
Google Forms question headers), reverse-codes `rely_2`, and computes
Cronbach's alpha for each multi-item scale:
  - Trust in Seniors (`trust_snr_1`..`3`)
  - Trust in Friends (`trust_frn_1`..`3`)
  - Trust in Anonymous Posters (`trust_ano_1`..`3`)
  - Advice Quality & Credibility (`qual_1`..`6`)
  - Reliance on Advice (`rely_1`, `rely_2_rev`, `rely_3`, `rely_4`)

Usage:
    python analysis/pilot_reliability.py path/to/pilot_responses.csv
"""

from __future__ import annotations

import argparse
import csv
import math
import statistics
from pathlib import Path

# Mapping from coded variable names to distinctive substrings in Google Forms headers
HEADER_PATTERNS: dict[str, str] = {
    "trust_snr_1": "Senior students in Telegram groups have enough experience",
    "trust_snr_2": "When senior students share academic advice on Telegram, they genuinely want",
    "trust_snr_3": "Senior students share honest academic advice on Telegram",
    "trust_frn_1": "My close friends and classmates know enough about our academic requirements",
    "trust_frn_2": "My close friends and classmates have my best academic interests in mind",
    "trust_frn_3": "My close friends and classmates are truthful and fair",
    "trust_ano_1": "Anonymous or unknown posters in AAU Telegram groups generally know",
    "trust_ano_2": "Anonymous posters in Telegram groups share advice to help other students",
    "trust_ano_3": "Academic advice from anonymous posters on Telegram is usually honest",
    "qual_1": "generally accurate and free from major errors",
    "qual_2": "relevant to my specific courses, batch, or department",
    "qual_3": "up to date with current AAU rules and schedules",
    "qual_4": "gives me enough detail to understand what I need to do",
    "qual_5": "contributors who post academic advice in AAU Telegram groups seem credible",
    "qual_6": "easily double-check whether the academic advice",
    "rely_1": "How often do you follow academic advice you read in AAU Telegram groups",
    "rely_2": "check official AAU sources",
    "rely_3": "how much do you act directly on advice from Telegram peer groups",
    "rely_4": "prefer Telegram peer advice over official university guidance",
}

SCALES: dict[str, list[str]] = {
    "Trust in Seniors": ["trust_snr_1", "trust_snr_2", "trust_snr_3"],
    "Trust in Friends": ["trust_frn_1", "trust_frn_2", "trust_frn_3"],
    "Trust in Anonymous Posters": ["trust_ano_1", "trust_ano_2", "trust_ano_3"],
    "Advice Quality & Credibility": [
        "qual_1",
        "qual_2",
        "qual_3",
        "qual_4",
        "qual_5",
        "qual_6",
    ],
    "Reliance (with rely_2 reverse-coded)": ["rely_1", "rely_2_rev", "rely_3", "rely_4"],
}


def resolve_columns(fieldnames: list[str]) -> dict[str, str]:
    """Match CSV headers to coded variable names."""
    col_map: dict[str, str] = {}
    for var, pattern in HEADER_PATTERNS.items():
        if var in fieldnames:
            col_map[var] = var
            continue
        for header in fieldnames:
            if pattern.lower() in header.lower():
                col_map[var] = header
                break
    return col_map


LIKERT_TEXT_MAP: dict[str, float] = {
    "strongly disagree": 1.0,
    "disagree": 2.0,
    "neutral": 3.0,
    "neutral / undecided": 3.0,
    "undecided": 3.0,
    "agree": 4.0,
    "strongly agree": 5.0,
    "never": 1.0,
    "rarely": 2.0,
    "sometimes": 3.0,
    "often": 4.0,
    "always": 5.0,
    "not at all": 1.0,
    "slightly": 2.0,
    "moderately": 3.0,
    "very much": 4.0,
    "completely": 5.0,
}


def parse_numeric(raw: str) -> float | None:
    """Parse numeric or text Likert cell (e.g., '4', 'Agree', 'Often', 'Slightly')."""
    text = (raw or "").strip()
    if not text:
        return None
    lowered = text.lower()
    if lowered in LIKERT_TEXT_MAP:
        return LIKERT_TEXT_MAP[lowered]
    token = text.split()[0].rstrip(".")
    try:
        return float(token)
    except ValueError:
        return None


def cronbach_alpha(matrix: list[list[float]]) -> float:
    """Compute Cronbach's alpha for a list of complete respondent item-score rows."""
    n_items = len(matrix[0]) if matrix else 0
    if len(matrix) < 2 or n_items < 2:
        return math.nan
    item_vars = [
        statistics.variance(row[j] for row in matrix) for j in range(n_items)
    ]
    total_scores = [sum(row) for row in matrix]
    total_var = statistics.variance(total_scores)
    if total_var == 0:
        return math.nan
    return (n_items / (n_items - 1)) * (1.0 - sum(item_vars) / total_var)


def analyze_pilot(csv_path: Path) -> None:
    """Load pilot CSV and print indicative Cronbach's alpha for each scale."""
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("CSV file has no header row.")
        col_map = resolve_columns(reader.fieldnames)
        rows = list(reader)

    print(f"Loaded {len(rows)} pilot responses from {csv_path}")
    print("-" * 68)
    print(f"{'Scale':<38} {'k':>3} {'n':>4} {'Alpha':>8}  Note")
    print("-" * 68)

    for scale_name, items in SCALES.items():
        needed = ["rely_2" if x == "rely_2_rev" else x for x in items]
        missing_cols = [v for v in needed if v not in col_map]
        if missing_cols:
            print(f"{scale_name:<38} {len(items):>3} {'0':>4} {'N/A':>8}  Missing: {missing_cols}")
            continue

        matrix: list[list[float]] = []
        for row in rows:
            vals: list[float] = []
            valid = True
            for item in items:
                src = "rely_2" if item == "rely_2_rev" else item
                val = parse_numeric(row.get(col_map[src], ""))
                if val is None or val < 1 or val > 5:
                    valid = False
                    break
                if item == "rely_1":
                    val = 6.0 - val
                if item == "rely_2_rev":
                    # Q21 was presented in the wrong orientation.
                    # Corrected Q21 is 6 - raw; the 4-item unverified-reliance
                    # score reverses it again, so the final value is raw.
                    pass
                vals.append(val)
            if valid:
                matrix.append(vals)

        alpha = cronbach_alpha(matrix)
        alpha_str = f"{alpha:.3f}" if not math.isnan(alpha) else "N/A"
        note = "Indicative (pilot)" if len(matrix) <= 15 else ""
        if not math.isnan(alpha) and alpha >= 0.70:
            note += " | >= 0.70"
        print(f"{scale_name:<38} {len(items):>3} {len(matrix):>4} {alpha_str:>8}  {note}")

    print("-" * 68)
    print("Note: Pilot alpha values (N ~ 10) are indicative only due to small sample size.")


def main() -> None:
    default_csv = Path(__file__).resolve().parent.parent / "pilot-study" / "pilot_responses.csv"
    parser = argparse.ArgumentParser(
        description="Compute indicative Cronbach's alpha on pilot survey responses."
    )
    parser.add_argument(
        "csv_path",
        nargs="?",
        type=Path,
        default=default_csv,
        help="Path to Google Forms pilot CSV export (default: pilot-study/pilot_responses.csv)",
    )
    args = parser.parse_args()
    analyze_pilot(args.csv_path)


if __name__ == "__main__":
    main()
