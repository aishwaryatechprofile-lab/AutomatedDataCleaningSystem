import json
import subprocess
import sys
import unittest
from pathlib import Path


PROJECT_FOLDER = Path(__file__).resolve().parent.parent


class TestValidation(unittest.TestCase):

    def test_validation_process(self):

        # Run the validation module
        result = subprocess.run(
            [sys.executable, "-m", "src.validation"],
            cwd=PROJECT_FOLDER,
            capture_output=True,
            text=True
        )

        # Check whether the module executed successfully
        self.assertEqual(result.returncode, 0)

        # Check whether the validation report exists
        report_file = (
            PROJECT_FOLDER / "reports" / "validation_report.json"
        )
        self.assertTrue(report_file.exists())

        # Read the validation report
        with open(report_file, "r", encoding="utf-8") as file:
            report = json.load(file)

        # Check basic dataset details
        self.assertEqual(report["total_rows"], 6)
        self.assertEqual(report["total_columns"], 10)

        # Check validation report sections
        self.assertIn("age_range_validation", report)
        self.assertIn("marks_range_validation", report)
        self.assertIn("email_validation", report)
        self.assertIn("phone_validation", report)
        self.assertIn("pincode_validation", report)
        self.assertIn("address_validation", report)
        self.assertIn("name_validation", report)

        # Check validation summary
        self.assertIn("validation_status", report)
        self.assertIn("validation_health_score", report)
        self.assertIn("validation_health_grade", report)
        self.assertIn("validation_severity", report)
        self.assertIn("validation_recommendations", report)
        # Check overall validation status
        self.assertEqual(report["validation_status"], "FAILED")

        # Check age and marks validation
        self.assertEqual(report["age_range_validation"]["status"], "PASSED")
        self.assertEqual(report["marks_range_validation"]["status"], "PASSED")

        # Check invalid records
        self.assertEqual(report["date_validation"]["invalid_records"], 2)
        self.assertEqual(report["email_validation"]["invalid_records"], 1)
        self.assertEqual(report["phone_validation"]["invalid_records"], 1)
        self.assertEqual(report["pincode_validation"]["invalid_records"], 1)
        self.assertEqual(report["address_validation"]["invalid_records"], 1)
        self.assertEqual(report["name_validation"]["invalid_records"], 1)

        # Check duplicate student records
        self.assertEqual(report["duplicate_records"], 1)


if __name__ == "__main__":
    unittest.main()