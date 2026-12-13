"""
Survey Data Cleaning, Recoding & De-identification Script.

Reads a raw Google Forms CSV export (e.g., from data/raw/), filters to
consented respondents, maps Likert text labels to numeric codes (1-5) per
analysis/spss_coding_sheet.md, reverse-codes rely_2, computes composite scale
means, reverses Q20/Q21 for their reversed presented anchors, preserves the five Section E influence ratings, scrubs accidental PII (emails,
@handles, AAU IDs) from open-ended responses, prints a year/department quota
summary, and optionally writes the cleaned CSV to data/processed/.

Usage:
    python3 data/clean_survey_data.py data/raw/survey_export.csv
    python3 data/clean_survey_data.py data/raw/survey_export.csv --summary-only
"""

from __future__ import annotations

import argparse
import csv
import re
import statistics
from collections import Counter
from pathlib import Path

LIKERT_MAP: dict[str, int] = {
    "strongly disagree": 1,
    "disagree": 2,
    "neutral": 3,
    "neutral / undecided": 3,
    "undecided": 3,
    "agree": 4,
    "strongly agree": 5,
    "never": 1,
    "rarely": 2,
    "sometimes": 3,
    "often": 4,
    "always": 5,
    "not at all": 1,
    "not at all influenced": 1,
    "slightly": 2,
    "slightly influenced": 2,
    "moderately": 3,
    "moderately influenced": 3,
    "very much": 4,
    "strongly influenced": 4,
    "completely": 5,
    "very strongly influenced": 5,
}

HEADER_PATTERNS: dict[str, str] = {
    "consent": "Do you agree to participate in this survey",
    "year_study": "current year of study at AAU",
    "department": "college or academic area",
    "tg_groups": "types of AAU Telegram groups",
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
    "inf_reg": "course registration",
    "inf_drop": "dropping or adding a course",
    "inf_inst": "instructor choice",
    "inf_dept": "department preference",
    "inf_mat": "study materials selection",
    "neg_list": "experienced any of the following problems",
    "oe_wrong_advice": "Describe a time peer advice turned out wrong",
    "oe_afterwards": "What did you do afterwards",
}

LIKERT_VARS = [
    "trust_snr_1", "trust_snr_2", "trust_snr_3",
    "trust_frn_1", "trust_frn_2", "trust_frn_3",
    "trust_ano_1", "trust_ano_2", "trust_ano_3",
    "qual_1", "qual_2", "qual_3", "qual_4", "qual_5", "qual_6",
    "rely_1", "rely_2", "rely_3", "rely_4",
]

INFLUENCE_VARS = ["inf_reg", "inf_drop", "inf_inst", "inf_dept", "inf_mat"]

REQUIRED_VARS = [
    "consent",
    "year_study",
    "department",
    "tg_groups",
    *LIKERT_VARS,
    *INFLUENCE_VARS,
    "neg_list",
    "oe_wrong_advice",
    "oe_afterwards",
]

PII_PATTERNS = [
    (re.compile(r"\bUGR/\d+/\d+\b", re.IGNORECASE), "[REDACTED_ID]"),
    (re.compile(r"@[A-Za-z0-9_]{3,}"), "[REDACTED_HANDLE]"),
    (re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"), "[REDACTED_EMAIL]"),
]


def resolve_headers(fieldnames: list[str]) -> dict[str, str]:
    """Map Google Forms headers or coded column names to standard variable names."""
    mapping: dict[str, str] = {}
    for var, pattern in HEADER_PATTERNS.items():
        if var in fieldnames:
            mapping[var] = var
            continue
        for header in fieldnames:
            if pattern.lower() in header.lower():
                mapping[var] = header
                break
    return mapping


def parse_likert(raw: str) -> int | None:
    """Convert text or numeric Likert response into integer 1-5."""
    text = (raw or "").strip()
    if not text:
        return None
    low = text.lower()
    if low in LIKERT_MAP:
        return LIKERT_MAP[low]
    token = text.split()[0].rstrip(".")
    try:
        val = int(float(token))
        return val if 1 <= val <= 5 else None
    except ValueError:
        return None


def scrub_pii(text: str) -> str:
    """Redact accidental student IDs, @handles, or emails from open-ended text."""
    cleaned = (text or "").strip()
    for regex, replacement in PII_PATTERNS:
        cleaned = regex.sub(replacement, cleaned)
    return cleaned


def clean_dataset(input_csv: Path, output_csv: Path | None, summary_only: bool) -> None:
    """Clean raw survey CSV, print quota summary, and optionally write processed CSV."""
    with input_csv.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("Input CSV has no header row.")
        col_map = resolve_headers(reader.fieldnames)
        missing_vars = sorted(set(REQUIRED_VARS) - set(col_map))
        if missing_vars:
            raise ValueError(
                "Input CSV is missing required survey columns for: "
                + ", ".join(missing_vars)
            )
        raw_rows = list(reader)

    cleaned_rows: list[dict[str, object]] = []
    year_counts: Counter[str] = Counter()
    dept_counts: Counter[str] = Counter()
    rejected_consent = 0
    incomplete_likert = 0

    for idx, row in enumerate(raw_rows, start=1):
        consent_raw = row.get(col_map.get("consent", ""), "").strip().lower()
        if not (consent_raw.startswith("yes") or consent_raw == "1"):
            rejected_consent += 1
            continue

        year_val = row.get(col_map.get("year_study", ""), "").strip() or "Unspecified"
        dept_val = row.get(col_map.get("department", ""), "").strip() or "Unspecified"

        scores: dict[str, int] = {}
        missing_any = False
        for var in LIKERT_VARS:
            if var not in col_map:
                missing_any = True
                break
            parsed = parse_likert(row.get(col_map[var], ""))
            if parsed is None:
                missing_any = True
                break
            scores[var] = parsed

        if missing_any:
            incomplete_likert += 1
            continue

        year_counts[year_val] += 1
        dept_counts[dept_val] += 1

        # Q20 and Q21 were presented with 1=Always and 5=Never.
        # Reverse both raw responses so the coded variables follow the
        # intended 1=Never, 5=Always anchors before any composite is built.
        scores["rely_1"] = 6 - scores["rely_1"]
        scores["rely_2"] = 6 - scores["rely_2"]

        rely_2_rev = 6 - scores["rely_2"]
        trust_snr_mean = round(statistics.mean([scores["trust_snr_1"], scores["trust_snr_2"], scores["trust_snr_3"]]), 3)
        trust_frn_mean = round(statistics.mean([scores["trust_frn_1"], scores["trust_frn_2"], scores["trust_frn_3"]]), 3)
        trust_ano_mean = round(statistics.mean([scores["trust_ano_1"], scores["trust_ano_2"], scores["trust_ano_3"]]), 3)
        qual_mean = round(statistics.mean([scores[f"qual_{i}"] for i in range(1, 7)]), 3)
        rely_mean = round(statistics.mean([scores["rely_1"], rely_2_rev, scores["rely_3"], scores["rely_4"]]), 3)
        rely_3item_mean = round(statistics.mean([scores["rely_1"], scores["rely_3"], scores["rely_4"]]), 3)

        out_row: dict[str, object] = {
            "resp_id": len(cleaned_rows) + 1,
            "consent": 1,
            "year_study": year_val,
            "department": dept_val,
            "tg_groups": row.get(col_map.get("tg_groups", ""), "").strip(),
            **scores,
            "rely_2_rev": rely_2_rev,
            "trust_snr_mean": trust_snr_mean,
            "trust_frn_mean": trust_frn_mean,
            "trust_ano_mean": trust_ano_mean,
            "qual_mean": qual_mean,
            "rely_mean": rely_mean,
            "rely_3item_mean": rely_3item_mean,
            **{
                var: parse_likert(row.get(col_map[var], ""))
                for var in INFLUENCE_VARS
            },
            "neg_list": row.get(col_map.get("neg_list", ""), "").strip(),
            "oe_wrong_advice": scrub_pii(row.get(col_map.get("oe_wrong_advice", ""), "")),
            "oe_afterwards": scrub_pii(row.get(col_map.get("oe_afterwards", ""), "")),
        }
        cleaned_rows.append(out_row)

    print(f"Input file:          {input_csv}")
    print(f"Total raw rows:      {len(raw_rows)}")
    print(f"Declined consent:    {rejected_consent}")
    print(f"Incomplete Likert:   {incomplete_likert}")
    print(f"Valid clean cases:   {len(cleaned_rows)}")
    print("\nYear of Study Breakdown:")
    for k, v in year_counts.most_common():
        pct = (v / len(cleaned_rows) * 100) if cleaned_rows else 0.0
        print(f"  - {k}: {v} ({pct:.1f}%)")
    print("\nCollege / Academic Area Breakdown:")
    for k, v in dept_counts.most_common():
        pct = (v / len(cleaned_rows) * 100) if cleaned_rows else 0.0
        print(f"  - {k}: {v} ({pct:.1f}%)")

    if not summary_only and output_csv is not None and cleaned_rows:
        output_csv.parent.mkdir(parents=True, exist_ok=True)
        with output_csv.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(cleaned_rows[0].keys()))
            writer.writeheader()
            writer.writerows(cleaned_rows)
        print(f"\nSaved cleaned dataset to: {output_csv}")


def main() -> None:
    default_out = Path(__file__).resolve().parent / "processed" / "cleaned_survey_data.csv"
    parser = argparse.ArgumentParser(description="Clean and de-identify raw Google Forms survey CSV.")
    parser.add_argument("input_csv", type=Path, help="Path to raw Google Forms CSV export")
    parser.add_argument("-o", "--output", type=Path, default=default_out, help="Output path for cleaned CSV")
    parser.add_argument("--summary-only", action="store_true", help="Print counts/quota breakdown without writing file")
    args = parser.parse_args()
    clean_dataset(args.input_csv, args.output, args.summary_only)


if __name__ == "__main__":
    main()
