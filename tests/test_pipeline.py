import json
import subprocess
import sys
import unittest
from pathlib import Path


PROJECT_FOLDER = Path(__file__).resolve().parent.parent


class TestPipeline(unittest.TestCase):

    def test_complete_pipeline(self):

        # Run the complete data cleaning pipeline
        result = subprocess.run(
            [sys.executable, "main.py"],
            cwd=PROJECT_FOLDER,
            capture_output=True,
            text=True
        )

        # Check whether the pipeline executed successfully
        self.assertEqual(result.returncode, 0, result.stderr)

        # Check whether all three steps were completed
        self.assertIn("Dataset profiling completed.", result.stdout)
        self.assertIn("Data cleaning completed.", result.stdout)
        self.assertIn("Data validation completed.", result.stdout)
        self.assertIn(
            "ALL STEPS COMPLETED SUCCESSFULLY",
            result.stdout
        )

        # Check whether the cleaned dataset exists
        cleaned_file = PROJECT_FOLDER / "data" / "cleaned_data.csv"
        self.assertTrue(cleaned_file.exists())

        # Check whether all three reports exist
        report_files = [
            "profiling_report.json",
            "cleaning_log.json",
            "validation_report.json"
        ]

        for report_name in report_files:
            report_file = PROJECT_FOLDER / "reports" / report_name
            self.assertTrue(report_file.exists())

            # Verify that each report contains valid JSON
            with open(report_file, "r", encoding="utf-8") as file:
                report = json.load(file)

            self.assertIsInstance(report, dict)


if __name__ == "__main__":
    unittest.main()