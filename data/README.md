# Data Directory & Management Protocols

This directory contains data management protocols, codebook mappings, and segregated storage for raw and cleaned research data.

---

## Directory Organization

```
data/
├── raw/ # Raw, unmodified survey export files (CSV/Excel) - Phase 3
├── processed/ # Cleaned, validated, and coded data files - Phase 3/4
├── codebook.md # Comprehensive data dictionary and coding schema (Phase 3)
└── README.md # Data management plan, ethics, and anonymization guide
```

---

## Data Protection & Anonymization Standards

1. **No Personally Identifiable Information (PII):** The survey does not collect names, email addresses, student identification numbers, phone numbers, or IP addresses.
2. **De-identification of Open-Ended Responses:** `data/clean_survey_data.py` redacts patterns matching AAU student IDs, email addresses, and @handles. It does not reliably detect personal names or every identifying detail; review free-text responses manually and replace identifying details before publishing any processed data or quotations.
3. **Immutability of Raw Data:** Files inside `raw/` remain unaltered as the single source of truth. Consent filtering, Likert recoding, reverse coding, composite scores, Section E influence ratings, and text redaction are performed by `data/clean_survey_data.py`. The analysis pipeline reads the resulting processed dataset and writes statistical outputs to `analysis/outputs/`.
4. **Public Archiving Ethics:** In accordance with course guidelines and the Institutional Ethics Statement, only anonymized datasets are published to the repository.
