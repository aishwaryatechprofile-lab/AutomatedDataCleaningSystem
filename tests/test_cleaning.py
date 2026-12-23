
import json
import subprocess
import sys
import unittest
from pathlib import Path

import pandas as pd


# Find the main project folder
PROJECT_FOLDER = Path(__file__).resolve().parent.parent


class TestCleaning(unittest.TestCase):

    def test_cleaning_process(self):

        # Run the cleaning module
        result = subprocess.run(
            [sys.executable, "-m", "src.cleaning"],
            cwd=PROJECT_FOLDER,
            capture_output=True,
            text=True
        )

        # Check whether cleaning ran successfully
        self.assertEqual(result.returncode, 0)

        # Check whether the cleaned CSV file exists
        cleaned_file = PROJECT_FOLDER / "data" / "cleaned_data.csv"
        self.assertTrue(cleaned_file.exists())

        # Read the cleaned dataset
        cleaned_data = pd.read_csv(cleaned_file)
        # Check the number of rows after cleaning
        self.assertEqual(len(cleaned_data), 6)
        # Check whether invalid age was replaced with the median
        self.assertEqual(cleaned_data.loc[5, "age"], 21)

        # Check whether missing marks were replaced with the median
        self.assertEqual(cleaned_data.loc[3, "marks"], 85)

        # Check that age and marks have no missing values
        self.assertFalse(cleaned_data["age"].isnull().any())
        self.assertFalse(cleaned_data["marks"].isnull().any())

        # Check whether the cleaning log exists
        log_file = PROJECT_FOLDER / "reports" / "cleaning_log.json"
        self.assertTrue(log_file.exists())

        # Read the cleaning log
        with open(log_file, "r", encoding="utf-8") as file:
            cleaning_log = json.load(file)

        # Check that the log contains the expected information
        self.assertIn("missing_ages_filled", cleaning_log)
        self.assertIn("missing_marks_filled", cleaning_log)
        # Check the exact cleaning log values
        self.assertEqual(cleaning_log["missing_ages_filled"], 2)
        self.assertEqual(cleaning_log["missing_marks_filled"], 1)
        self.assertEqual(cleaning_log["potential_duplicates_detected"], 1)
        self.assertEqual(cleaning_log["total_rows_after_cleaning"], 6)


if __name__ == "__main__":
    unittest.main()
