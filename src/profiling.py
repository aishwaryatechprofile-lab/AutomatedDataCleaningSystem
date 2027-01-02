
from pathlib import Path
import pandas as pd

# Find the project folder
project_folder = Path(__file__).resolve().parent.parent

# Find the sample CSV file
file_path = project_folder / "data" / "sample_data.csv"

# Check whether the CSV file exists
if not file_path.exists():
    print("Error: Sample dataset file not found.")
    print("Expected location:", file_path)
    raise SystemExit(1)

# Check whether the CSV file is empty
if file_path.stat().st_size == 0:
    print("Error: Sample dataset file is empty.")
    raise SystemExit(1)

# Read the CSV file
try:
    data = pd.read_csv(file_path)
except UnicodeDecodeError:
    print("Error: Sample dataset has an invalid text encoding.")
    raise SystemExit(1)
except pd.errors.EmptyDataError:
    print("Error: Sample dataset has no column headers.")
    raise SystemExit(1)
except pd.errors.ParserError:
    print("Error: Sample dataset has an invalid CSV format.")
    raise SystemExit(1)
# Check whether the dataset contains any records
if data.empty:
    print("Error: Sample dataset contains no records.")
    raise SystemExit(1)
# Check whether all required columns are available
required_columns = [
    "student_id",
    "name",
    "age",
    "course",
    "marks"
]

missing_columns = [
    column for column in required_columns
    if column not in data.columns
]

if missing_columns:
    print("Error: Required columns are missing.")
    print("Missing columns:", missing_columns)
    raise SystemExit(1)
# Define expected data types for each column
expected_data_types = {
    "student_id": "integer",
    "name": "text",
    "age": "numeric",
    "course": "text",
    "marks": "numeric"
}
# Check actual data types against expected data types
data_type_validation = {}

for column, expected_type in expected_data_types.items():
    actual_type = data[column].dtype
    # Check whether the actual type matches the expected type
    if expected_type == "integer":
        is_valid = pd.api.types.is_integer_dtype(data[column])

    elif expected_type == "numeric":
        is_valid = pd.api.types.is_numeric_dtype(data[column])

    elif expected_type == "text":
        is_valid = pd.api.types.is_string_dtype(data[column])

    else:
        is_valid = False


    data_type_validation[column] = {
        "expected": expected_type,
        "actual": str(actual_type),
        "is_valid": bool(is_valid)
    }
# Display the data
print("Sample Data:")
print(data)

# Display basic information
print("\nDataset Shape:")
print(data.shape)

print("\nColumn Names:")
print(data.columns.tolist())

# Count missing values in each column
print("\nMissing Values:")
print(data.isnull().sum())


# Count duplicate rows
print("\nDuplicate Rows:")
print(data.duplicated().sum())

print("\nChecking duplicate rows:")
print(data[data["name"] == "Asha"])

print("\nAre rows duplicated?")
print(data.duplicated())

# Check duplicate records while ignoring student_id
print("\nDuplicate student details:")
print(data.duplicated(subset=["name", "age", "course", "marks"]).sum())
# Check which age values are not numeric
age_numbers = pd.to_numeric(data["age"], errors="coerce")

# Find invalid age values
invalid_age_values = data.loc[
    age_numbers.isna() & data["age"].notna(),
    "age"
].tolist()

# Count invalid age values
invalid_age_count = len(invalid_age_values)
# Calculate invalid age percentage
invalid_age_percentage = round(
    (invalid_age_count / len(data)) * 100, 2
)

print("\nInvalid age values:")
print(invalid_age_values)
import json

# Count missing values in each column
missing_values = data.isnull().sum().to_dict()
# Count duplicate values in each column
column_duplicate_counts = {
    column: int(data[column].duplicated().sum())
    for column in data.columns
}
# Calculate missing value percentage for each column
column_missing_percentage = {
    column: round((count / len(data)) * 100, 2)
    for column, count in missing_values.items()
}

# Count potential duplicate records
duplicate_count = int(
    data.duplicated(
        subset=["name", "age", "course", "marks"]
    ).sum()
)
# Calculate data quality score
total_cells = data.shape[0] * data.shape[1]

total_missing_values = int(data.isnull().sum().sum())

missing_percentage = (
    (total_missing_values / total_cells) * 100
    if total_cells > 0 else 0
)

total_duplicate_rows = int(data.duplicated().sum())

duplicate_percentage = (
    (total_duplicate_rows / len(data)) * 100
    if len(data) > 0 else 0
)

data_quality_score = round(
    max(0, 100 - missing_percentage - duplicate_percentage),
    2
)
# Assign data quality grade
if data_quality_score >= 90:
    data_quality_grade = "Excellent"
elif data_quality_score >= 75:
    data_quality_grade = "Good"
elif data_quality_score >= 50:
    data_quality_grade = "Average"
else:
    data_quality_grade = "Poor"
    # Create data quality summary
data_quality_summary = (
    f"{data_quality_grade} quality - {data_quality_score}/100"
)
# Store quality grades for each column
column_quality_grade = {}
# Calculate completeness score for each column
column_completeness_score = {}

for column in data.columns:
    missing_count = data[column].isnull().sum()

    completeness_score = round(
        ((len(data) - missing_count) / len(data)) * 100,
        2
    )

    column_completeness_score[column] = completeness_score
    # Assign a quality grade
    if completeness_score >= 90:
        grade = "Excellent"
    elif completeness_score >= 75:
        grade = "Good"
    elif completeness_score >= 50:
        grade = "Average"
    else:
        grade = "Poor"

    column_quality_grade[column] = grade
# Prepare the profiling report

report = {
    "total_rows": int(data.shape[0]),
    "total_columns": int(data.shape[1]),
    "total_missing_values": total_missing_values,
    "data_quality_score": data_quality_score,
    "data_quality_grade": data_quality_grade,
    "data_quality_summary": data_quality_summary,
    "column_completeness_score": column_completeness_score,
    "column_quality_grade": column_quality_grade,
    "column_names": data.columns.tolist(),
    "column_data_types": {
        column: str(data[column].dtype)
        for column in data.columns
    },
    "data_type_validation": data_type_validation,
    "unique_values": {
        column: int(data[column].nunique())
        for column in data.columns
    },
    "unique_value_percentage": {
        column: round((data[column].nunique() / len(data)) * 100, 2)
        for column in data.columns
    },
    "most_frequent_value": {
        column: str(data[column].mode().iloc[0])
        for column in data.columns
    },
    "constant_columns": [
        column
        for column in data.columns
        if data[column].nunique() == 1
    ],
    "numerical_statistics": {
        column: {
            "minimum": float(data[column].min()),
            "maximum": float(data[column].max()),
            "mean": float(data[column].mean()),
            "median": float(data[column].median())
        }
        for column in data.select_dtypes(include="number").columns
    },
    "categorical_statistics": {
        column: {
            "most_frequent": str(data[column].mode()[0]),
            "frequency": int(data[column].value_counts().iloc[0])
        }
        for column in data.select_dtypes(include=["object", "str"]).columns
        if not data[column].mode().empty
    },
    "data_types": {
        column: str(data[column].dtype)
        for column in data.columns
    },
    "invalid_age_values": invalid_age_values,
    "invalid_age_count": invalid_age_count,
    "invalid_age_percentage": invalid_age_percentage,
    "missing_values": {
        key: int(value)
        for key, value in missing_values.items()
    },
    "column_missing_percentage": column_missing_percentage,
    "column_duplicate_counts": column_duplicate_counts,
    "missing_value_percentage": {
        column: round(
            (data[column].isnull().sum() / len(data)) * 100, 2
        )
        for column in data.columns
    },
    "missing_values_per_row": [
        int(value)
        for value in data.isnull().sum(axis=1)
    ],
    "duplicate_rows": [
        bool(value)
        for value in data.duplicated()
    ],
    "total_duplicate_rows": int(data.duplicated().sum()),
    "duplicate_percentage": round(
        (data.duplicated().sum() / len(data)) * 100, 2
    ),
    "duplicate_status": (
        "DUPLICATES FOUND"
        if data.duplicated().sum() > 0
        else "NO DUPLICATES"
    ),
    "potential_duplicates": duplicate_count
}

# Create the reports folder if needed
reports_folder = project_folder / "reports"
reports_folder.mkdir(exist_ok=True)

# Save the report as a JSON file
report_path = reports_folder / "profiling_report.json"

with open(report_path, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=4)

print("\nProfiling report saved to:")
print(report_path)
