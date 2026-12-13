"""Run from repository root: python -m unittest discover -s scripts -p 'test_*.py'"""
import unittest
import pandas as pd
from data_validation import validate_cases


def case(**changes):
    item = {
        "case_id": "TEST-001", "report_received_date": "2026-01-02",
        "event_onset_date": "2026-01-01", "age": "45",
        "suspect_product": "Fictional Product A", "adverse_event": "Nausea",
        "reported_seriousness": "Unknown", "reporter_type": "Patient",
        "narrative": "Synthetic test case."
    }
    item.update(changes)
    return item


class DataValidationTests(unittest.TestCase):
    def test_valid_record(self):
        checked, _ = validate_cases(pd.DataFrame([case()]))
        self.assertEqual(checked.loc[0, "quality_issue_count"], 0)

    def test_missing_product(self):
        checked, _ = validate_cases(pd.DataFrame([case(suspect_product="")]))
        self.assertIn("missing_suspect_product", checked.loc[0, "quality_issues"])

    def test_onset_after_receipt(self):
        checked, _ = validate_cases(pd.DataFrame([case(event_onset_date="2026-02-01")]))
        self.assertIn("onset_after_received", checked.loc[0, "quality_issues"])

    def test_invalid_age_and_date(self):
        checked, _ = validate_cases(pd.DataFrame([case(age="-1", event_onset_date="not a date")]))
        self.assertEqual(checked.loc[0, "quality_issue_count"], 2)

    def test_duplicate_case_id(self):
        checked, _ = validate_cases(pd.DataFrame([case(), case()]))
        self.assertTrue(checked["quality_issues"].str.contains("duplicate_case_id").all())

    def test_unknown_seriousness_is_not_missing(self):
        checked, _ = validate_cases(pd.DataFrame([case(reported_seriousness="Unknown")]))
        self.assertEqual(checked.loc[0, "quality_issue_count"], 0)

    def test_raw_data_unchanged(self):
        source = pd.DataFrame([case(age="")])
        original = source.copy(deep=True)
        validate_cases(source)
        pd.testing.assert_frame_equal(source, original)

    def test_missing_column(self):
        with self.assertRaises(ValueError):
            validate_cases(pd.DataFrame([case()]).drop(columns=["narrative"]))


if __name__ == "__main__":
    unittest.main()
