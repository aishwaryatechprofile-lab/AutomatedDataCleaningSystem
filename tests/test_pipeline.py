
import json
import subprocess
import sys
import unittest
import io
import runpy
from contextlib import redirect_stdout
from unittest.mock import patch
from pathlib import Path


# Find the main project folder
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

    def test_profiling_error_handling(self):

        # Capture the output from main.py
        output = io.StringIO()

        # Simulate a profiling failure
        with patch(
            "subprocess.run",
            side_effect=subprocess.CalledProcessError(1, "profiling")
        ):
            with redirect_stdout(output):
                with self.assertRaises(SystemExit) as error:
                    runpy.run_path(str(PROJECT_FOLDER / "main.py"))

        # Check whether the error was handled
        self.assertEqual(error.exception.code, 1)
        self.assertIn("Dataset profiling failed.", output.getvalue())
        self.assertIn("Exit code: 1", output.getvalue())

    def test_cleaning_error_handling(self):

        # Capture the output from main.py
        output = io.StringIO()

        # Allow profiling, but simulate cleaning failure
        with patch(
            "subprocess.run",
            side_effect=[
                None,
                subprocess.CalledProcessError(1, "cleaning")
            ]
        ):
            with redirect_stdout(output):
                with self.assertRaises(SystemExit) as error:
                    runpy.run_path(str(PROJECT_FOLDER / "main.py"))

        # Check whether the cleaning error was handled
        self.assertEqual(error.exception.code, 1)
        self.assertIn("Data cleaning failed.", output.getvalue())
        self.assertIn("Exit code: 1", output.getvalue())

    def test_validation_error_handling(self):

        # Capture the output from main.py
        output = io.StringIO()

        # Allow profiling and cleaning, but simulate validation failure
        with patch(
            "subprocess.run",
            side_effect=[
                None,
                None,
                subprocess.CalledProcessError(1, "validation")
            ]
        ):
            with redirect_stdout(output):
                with self.assertRaises(SystemExit) as error:
                    runpy.run_path(str(PROJECT_FOLDER / "main.py"))

        # Check whether the validation error was handled
        self.assertEqual(error.exception.code, 1)
        self.assertIn("Data validation failed.", output.getvalue())
        self.assertIn("Exit code: 1", output.getvalue())


if __name__ == "__main__":
    unittest.main()
