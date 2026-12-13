"""Rule-based data quality checks for fictional SafePulse safety reports.

Run from the repository root: python scripts/data_validation.py
The checks identify data problems, not clinical diagnoses, causality, or
confirmed safety signals. Raw input is preserved.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "synthetic_adverse_events.csv"
REPORTS = ROOT / "reports"

REQUIRED_FIELDS = [
    "case_id", "report_received_date", "event_onset_date", "age",
    "suspect_product", "adverse_event", "reported_seriousness",
    "reporter_type", "narrative"
]
EXPECTED_SERIOUSNESS = ["Serious", "Non-serious", "Unknown"]


def validate_cases(df):
    """Return an annotated copy and a table of rule failure counts."""
    missing_columns = set(REQUIRED_FIELDS) - set(df.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    # Preserve original values. Treat blank/whitespace as missing.
    text = df[REQUIRED_FIELDS].astype("string").fillna("").apply(
        lambda col: col.str.strip()
    )
    flags = pd.DataFrame(index=df.index)
    for field in REQUIRED_FIELDS:
        flags[f"missing_{field}"] = text[field].eq("")

    # Date format and chronology checks.
    received = pd.to_datetime(text["report_received_date"], format="%Y-%m-%d", errors="coerce")
    onset = pd.to_datetime(text["event_onset_date"], format="%Y-%m-%d", errors="coerce")
    flags["invalid_received_date"] = text["report_received_date"].ne("") & received.isna()
    flags["invalid_onset_date"] = text["event_onset_date"].ne("") & onset.isna()
    flags["onset_after_received"] = onset.notna() & received.notna() & (onset > received)

    # Basic demographic, identifier and permitted-category validation.
    age = pd.to_numeric(text["age"], errors="coerce")
    flags["invalid_age"] = text["age"].ne("") & (
        age.isna() | age.lt(0) | age.gt(120) | (age % 1 != 0)
    )
    flags["duplicate_case_id"] = text["case_id"].ne("") & text["case_id"].duplicated(keep=False)
    flags["invalid_seriousness_value"] = text["reported_seriousness"].ne("") & (
        ~text["reported_seriousness"].isin(EXPECTED_SERIOUSNESS)
    )
    flags = flags.astype(bool)

    result = df.copy()
    result["quality_issue_count"] = flags.sum(axis=1)
    result["quality_status"] = result["quality_issue_count"].map(
        lambda count: "Needs review" if count else "No issues detected"
    )
    result["quality_issues"] = flags.apply(
        lambda row: "; ".join(row.index[row].tolist()), axis=1
    )
    # Keep all checks visible, including zero failures, for transparency.
    summary = flags.sum().rename("affected_rows").rename_axis("check").reset_index()
    return result, summary


def main():
    df = pd.read_csv(SOURCE, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    result, summary = validate_cases(df)
    REPORTS.mkdir(parents=True, exist_ok=True)
    result.to_csv(REPORTS / "data_quality_results.csv", index=False, encoding="utf-8-sig")
    summary.to_csv(REPORTS / "data_quality_summary.csv", index=False, encoding="utf-8-sig")
    flagged = result["quality_status"].eq("Needs review").sum()
    print(f"Reports checked: {len(result)}")
    print(f"Reports with data-quality issues: {flagged}")
    print(f"Reports with no issues detected: {len(result) - flagged}")
    print(f"Total rule failures: {result['quality_issue_count'].sum()}")
    print(summary.loc[summary["affected_rows"] > 0].to_string(index=False))
    print("Reports saved to:", REPORTS)
    print("Educational simulation only; human review remains required.")


if __name__ == "__main__":
    main()
