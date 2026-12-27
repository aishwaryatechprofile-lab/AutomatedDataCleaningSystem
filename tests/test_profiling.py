
import json
import subprocess
import sys
import unittest
from pathlib import Path


# Find the main project folder
PROJECT_FOLDER = Path(__file__).resolve().parent.parent


class TestProfiling(unittest.TestCase):

    def test_profiling_process(self):

        # Run the profiling module
        result = subprocess.run(
            [sys.executable, "-m", "src.profiling"],
            cwd=PROJECT_FOLDER,
            capture_output=True,
            text=True
        )

        # Check whether profiling ran successfully
        self.assertEqual(result.returncode, 0)

        # Check whether the profiling report exists
        report_file = (
            PROJECT_FOLDER / "reports" / "profiling_report.json"
        )
        self.assertTrue(report_file.exists())

        # Read the profiling report
        with open(report_file, "r", encoding="utf-8") as file:
            report = json.load(file)

        # Check the dataset dimensions
        self.assertEqual(report["total_rows"], 6)
        self.assertEqual(report["total_columns"], 10)

        # Check missing values
        self.assertEqual(report["missing_values"]["age"], 1)
        self.assertEqual(report["missing_values"]["marks"], 1)

        # Check invalid age detection
        self.assertEqual(report["invalid_age_count"], 1)

        # Check whether the report contains column names
        self.assertIn("column_names", report)
        # Check data type validation
        self.assertTrue(
            report["data_type_validation"]["student_id"]["is_valid"]
        )
        self.assertTrue(
            report["data_type_validation"]["name"]["is_valid"]
        )
        self.assertFalse(
            report["data_type_validation"]["age"]["is_valid"]
        )
        self.assertTrue(
            report["data_type_validation"]["course"]["is_valid"]
        )
        self.assertTrue(
            report["data_type_validation"]["marks"]["is_valid"]
        )
        # Check total missing values
        self.assertEqual(report["total_missing_values"], 2)

        # Check potential duplicate student records
        self.assertEqual(report["potential_duplicates"], 1)

        # Check actual duplicate rows
        self.assertEqual(report["total_duplicate_rows"], 0)

        # Check duplicate status
        self.assertEqual(report["duplicate_status"], "NO DUPLICATES")



if __name__ == "__main__":
    unittest.main()
