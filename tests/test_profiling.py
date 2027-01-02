import io
import json
import runpy
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import pandas as pd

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


    def test_missing_required_columns(self):

        # Create a test dataset with missing columns
        test_data = pd.DataFrame({
            "student_id": [101],
            "name": ["Asha"]
        })

        output = io.StringIO()

        # Replace the real CSV data with our test dataset
        with patch(
            "pandas.read_csv",
            return_value=test_data
        ):
            with redirect_stdout(output):
                with self.assertRaises(SystemExit) as error:
                    runpy.run_path(
                        str(PROJECT_FOLDER / "src" / "profiling.py")
                    )

        # Check whether the program stopped with exit code 1
        self.assertEqual(error.exception.code, 1)

        # Check the error messages
        self.assertIn(
            "Error: Required columns are missing.",
            output.getvalue()
        )
        self.assertIn(
            "Missing columns:",
            output.getvalue()
        )
    def test_empty_dataset_file(self):

        output = io.StringIO()

        # Keep the original Path.stat method
        original_stat = Path.stat

        # Simulate an empty sample CSV file
        def fake_stat(path, *args, **kwargs):
            sample_file = PROJECT_FOLDER / "data" / "sample_data.csv"

            if path == sample_file:
                return SimpleNamespace(st_size=0)

            return original_stat(path, *args, **kwargs)

        # Run profiling with the sample file size set to zero
        with patch.object(
            Path,
            "stat",
            autospec=True,
            side_effect=fake_stat
        ):
            with redirect_stdout(output):
                with self.assertRaises(SystemExit) as error:
                    runpy.run_path(
                        str(PROJECT_FOLDER / "src" / "profiling.py")
                    )

        # Check whether the program stopped with exit code 1
        self.assertEqual(error.exception.code, 1)

        # Check the empty file error message
        self.assertIn(
            "Error: Sample dataset file is empty.",
            output.getvalue()
        )
    def test_empty_dataset_records(self):

        # Create a dataset with column names but no records
        test_data = pd.DataFrame(columns=[
            "student_id",
            "name",
            "age",
            "course",
            "marks",
            "admission_date",
            "email",
            "phone",
            "pincode",
            "address"
        ])

        output = io.StringIO()

        # Replace the real CSV data with our empty dataset
        with patch(
            "pandas.read_csv",
            return_value=test_data
        ):
            with redirect_stdout(output):
                with self.assertRaises(SystemExit) as error:
                    runpy.run_path(
                        str(PROJECT_FOLDER / "src" / "profiling.py")
                    )

        # Check whether the program stopped with exit code 1
        self.assertEqual(error.exception.code, 1)

        # Check the empty dataset error message
        self.assertIn(
            "Error: Sample dataset contains no records.",
            output.getvalue()
        )
    def test_missing_dataset_file(self):

        output = io.StringIO()

        # Keep the original Path.exists method
        original_exists = Path.exists

        # Simulate the sample CSV file not existing
        def fake_exists(path, *args, **kwargs):
            sample_file = PROJECT_FOLDER / "data" / "sample_data.csv"

            if path == sample_file:
                return False

            return original_exists(path, *args, **kwargs)

        with patch.object(
            Path,
            "exists",
            autospec=True,
            side_effect=fake_exists
        ):
            with redirect_stdout(output):
                with self.assertRaises(SystemExit) as error:
                    runpy.run_path(
                        str(PROJECT_FOLDER / "src" / "profiling.py")
                    )

        # Check whether the program stopped with exit code 1
        self.assertEqual(error.exception.code, 1)

        # Check the missing dataset error message
        self.assertIn(
            "Error: Sample dataset file not found.",
            output.getvalue()
        )

        self.assertIn(
            "Expected location:",
            output.getvalue()
        )
    def test_invalid_csv_format(self):

        output = io.StringIO()

        # Simulate an invalid CSV format
        with patch(
            "pandas.read_csv",
            side_effect=pd.errors.ParserError("Invalid CSV format")
        ):
            with redirect_stdout(output):
                with self.assertRaises(SystemExit) as error:
                    runpy.run_path(
                        str(PROJECT_FOLDER / "src" / "profiling.py")
                    )

        # Check whether the program stopped with exit code 1
        self.assertEqual(error.exception.code, 1)

        # Check the CSV format error message
        self.assertIn(
            "Error: Sample dataset has an invalid CSV format.",
            output.getvalue()
        )
    def test_empty_csv_no_headers(self):

        output = io.StringIO()

        # Simulate a CSV file with no column headers
        with patch(
            "pandas.read_csv",
            side_effect=pd.errors.EmptyDataError("No columns to parse")
        ):
            with redirect_stdout(output):
                with self.assertRaises(SystemExit) as error:
                    runpy.run_path(
                        str(PROJECT_FOLDER / "src" / "profiling.py")
                    )

        # Check whether the program stopped with exit code 1
        self.assertEqual(error.exception.code, 1)

        # Check the empty CSV error message
        self.assertIn(
            "Error: Sample dataset has no column headers.",
            output.getvalue()
        )
    def test_invalid_text_encoding(self):

        output = io.StringIO()

        # Simulate a CSV file with invalid text encoding
        encoding_error = UnicodeDecodeError(
            "utf-8",
            b"\xff",
            0,
            1,
            "invalid start byte"
        )

        with patch(
            "pandas.read_csv",
            side_effect=encoding_error
        ):
            with redirect_stdout(output):
                with self.assertRaises(SystemExit) as error:
                    runpy.run_path(
                        str(PROJECT_FOLDER / "src" / "profiling.py")
                    )

        # Check whether the program stopped with exit code 1
        self.assertEqual(error.exception.code, 1)

        # Check the invalid encoding error message
        self.assertIn(
            "Error: Sample dataset has an invalid text encoding.",
            output.getvalue()
        )
if __name__ == "__main__":
    unittest.main()
