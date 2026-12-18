import json
from pathlib import Path
import pandas as pd

# Find the project folder
project_folder = Path(__file__).resolve().parent.parent
# Find the configuration file
config_path = project_folder / "config.json"

# Read the configuration
with open(config_path, "r") as file:
    config = json.load(file)

rules = config["validation_rules"]
min_age = rules["min_age"]
max_age = rules["max_age"]
min_marks = rules["min_marks"]
max_marks = rules["max_marks"]
allowed_courses = rules["allowed_courses"]
date_column = rules["date_column"]
date_format = rules["date_format"]
email_column = rules["email_column"]
duplicate_email_check = rules["duplicate_email_check"]
duplicate_phone_check = rules["duplicate_phone_check"]
duplicate_address_check = rules["duplicate_address_check"]
duplicate_pincode_check = rules["duplicate_pincode_check"]
phone_column = rules["phone_column"]
pincode_column = rules["pincode_column"]
address_column = rules["address_column"]
name_column = rules["name_column"]
# Find the cleaned CSV file
file_path = project_folder / "data" / "cleaned_data.csv"

# Read the cleaned data
data = pd.read_csv(file_path)
# Remove unnecessary spaces from dates
data[date_column] = data[date_column].astype("string").str.strip()
# Convert dates using the configured date format
converted_dates = pd.to_datetime(
    data[date_column],
    format=date_format,
    errors="coerce"
)

# Find invalid or incorrectly formatted dates
invalid_dates = data[
    converted_dates.isna()
]
# Remove unnecessary spaces from email addresses
data[email_column] = data[email_column].str.strip()

# Find invalid email addresses
invalid_emails = data[
    ~data[email_column].str.match(
        r"^[\w\.-]+@[\w\.-]+\.\w+$",
        na=False
    )
]
# Remove unnecessary spaces from phone numbers
data[phone_column] = data[phone_column].astype(str).str.strip()

# Find invalid phone numbers
invalid_phones = data[
    ~data[phone_column].str.match(
        r"^\d{10}$",
        na=False
    )
]
# Remove unnecessary spaces from PIN codes
data[pincode_column] = data[pincode_column].astype(str).str.strip()

# Find invalid PIN codes
invalid_pincodes = data[
    ~data[pincode_column].str.match(
        r"^\d{6}$",
        na=False
    )
]
# Remove unnecessary spaces from addresses
data[address_column] = data[address_column].astype("string").str.strip()

# Find invalid addresses
invalid_addresses = data[
    data[address_column].isna() |
    (data[address_column] == "") |
    data[address_column].str.match(
        r"^\d+$",
        na=False
    )
]
# Find invalid names
# Remove unnecessary spaces from names
data[name_column] = data[name_column].astype("string").str.strip()

# Find invalid names
invalid_names = data[
    data[name_column].isna() |
    (data[name_column] == "") |
    ~data[name_column].str.match(
        r"^[A-Za-z ]+$",
        na=False
    )
]
# Find course values that are not in the allowed list
invalid_courses = data[
    ~data["course"].isin(allowed_courses)
]



# Display the cleaned data
print("Cleaned Data:")
print(data)

# Check for missing values
print("\nMissing Values:")
print(data.isnull().sum())


# Check whether ages are within a reasonable range
invalid_ages = data[
    (data["age"] < min_age) | (data["age"] > max_age)
]


print("\nInvalid Ages:")
print(invalid_ages)
# Prepare age range validation details
age_range_validation = {
    "minimum_allowed": min_age,
    "maximum_allowed": max_age,
    "invalid_records": int(len(invalid_ages)),
    "status": "PASSED" if invalid_ages.empty else "FAILED"
}
# Check whether marks are within the configured range
invalid_marks = data[
    (data["marks"] < min_marks) | (data["marks"] > max_marks)
]
print("\nInvalid Marks:")
print(invalid_marks)
# Prepare marks range validation details
marks_range_validation = {
    "minimum_allowed": min_marks,
    "maximum_allowed": max_marks,
    "invalid_records": int(len(invalid_marks)),
    "status": "PASSED" if invalid_marks.empty else "FAILED"
}
# Prepare course validation details
course_validation = {
    "allowed_values": allowed_courses,
    "invalid_records": int(len(invalid_courses)),
    "invalid_values": invalid_courses["course"].unique().tolist(),
    "status": "PASSED" if invalid_courses.empty else "FAILED"
}
# Prepare date validation details
date_validation = {
    "expected_format": date_format,
    "invalid_records": int(len(invalid_dates)),
    "invalid_values": invalid_dates[date_column].tolist(),
    "status": "PASSED" if invalid_dates.empty else "FAILED"
}
# Prepare email validation details
email_validation = {
    "invalid_records": int(len(invalid_emails)),
    "invalid_values": invalid_emails[email_column].tolist(),
    "status": "PASSED" if invalid_emails.empty else "FAILED"
}
# Find duplicate email addresses
if duplicate_email_check:
    duplicate_emails = data[
        data[email_column].duplicated(keep=False)
        & data[email_column].notna()
    ]
else:
    duplicate_emails = data.iloc[0:0]
duplicate_email_validation = {
    "enabled": duplicate_email_check,
    "duplicate_records": int(len(duplicate_emails)),
    "duplicate_values": duplicate_emails[email_column].tolist(),
    "status": "PASSED" if duplicate_emails.empty else "FAILED"
}
# Find duplicate phone numbers
if duplicate_phone_check:
    duplicate_phones = data[
        data[phone_column].duplicated(keep=False)
        & data[phone_column].notna()
    ]
else:
    duplicate_phones = data.iloc[0:0]
# Prepare duplicate phone validation details
duplicate_phone_validation = {
    "enabled": duplicate_phone_check,
    "duplicate_records": int(len(duplicate_phones)),
    "duplicate_values": duplicate_phones[phone_column].tolist(),
    "status": "PASSED" if duplicate_phones.empty else "FAILED"
}
# Find duplicate addresses
if duplicate_address_check:
    duplicate_addresses = data[
        data[address_column].duplicated(keep=False)
        & data[address_column].notna()
    ]
else:
    duplicate_addresses = data.iloc[0:0]

# Prepare duplicate address validation details
duplicate_address_validation = {
    "enabled": duplicate_address_check,
    "duplicate_records": int(len(duplicate_addresses)),
    "duplicate_values": duplicate_addresses[address_column].tolist(),
    "status": "PASSED" if duplicate_addresses.empty else "FAILED"
}
# Find duplicate PIN codes
if duplicate_pincode_check:
    duplicate_pincodes = data[
        data[pincode_column].duplicated(keep=False)
        & data[pincode_column].notna()
    ]
else:
    duplicate_pincodes = data.iloc[0:0]

# Prepare duplicate PIN code validation details
duplicate_pincode_validation = {
    "enabled": duplicate_pincode_check,
    "duplicate_records": int(len(duplicate_pincodes)),
    "duplicate_values": duplicate_pincodes[pincode_column].tolist(),
    "status": "PASSED" if duplicate_pincodes.empty else "FAILED"
}
# Prepare phone validation details
phone_validation = {
    "expected_format": "10 digits",
    "invalid_records": int(len(invalid_phones)),
    "invalid_values": invalid_phones[phone_column].tolist(),
    "status": "PASSED" if invalid_phones.empty else "FAILED"
}
# Prepare PIN code validation details
pincode_validation = {
    "expected_format": "6 digits",
    "invalid_records": int(len(invalid_pincodes)),
    "invalid_values": invalid_pincodes[pincode_column].tolist(),
    "status": "PASSED" if invalid_pincodes.empty else "FAILED"
}
# Prepare address validation details
address_validation = {
    "expected_format": "Valid address (not empty or numeric only)",
    "invalid_records": int(len(invalid_addresses)),
    "invalid_values": invalid_addresses[address_column].tolist(),
    "status": "PASSED" if invalid_addresses.empty else "FAILED"
}
# Prepare name validation details
name_validation = {
    "expected_format": "Letters and spaces only",
    "invalid_records": int(len(invalid_names)),
    "invalid_values": invalid_names[name_column].tolist(),
    "status": "PASSED" if invalid_names.empty else "FAILED"
}
# Check for duplicate student records
duplicate_records = data.duplicated(
    subset=["name", "age", "course", "marks"]
)

print("\nDuplicate Records:")
print(data[duplicate_records])

print("\nNumber of Duplicate Records:")
print(int(duplicate_records.sum()))

# Prepare the validation report
validation_report = {
    "total_rows": int(len(data)),
    "total_columns": int(len(data.columns)),
    "age_range_validation": age_range_validation,
    "marks_range_validation": marks_range_validation,
    "course_validation": course_validation,
    "date_validation": date_validation,
    "email_validation": email_validation,
    "duplicate_email_validation": duplicate_email_validation,
    "duplicate_phone_validation": duplicate_phone_validation,
    "duplicate_address_validation": duplicate_address_validation,
    "duplicate_pincode_validation": duplicate_pincode_validation,
    "phone_validation": phone_validation,
    "pincode_validation": pincode_validation,
    "address_validation": address_validation,
    "name_validation": name_validation,
    "missing_values": int(data.isnull().sum().sum()),
    "invalid_age_records": int(len(invalid_ages)),
    "invalid_marks_records": int(len(invalid_marks)),
    "duplicate_records": int(duplicate_records.sum()),
    "validation_status": (
        "PASSED WITH WARNINGS"
        if invalid_ages.empty
           and invalid_marks.empty
           and invalid_courses.empty
           and invalid_dates.empty
           and invalid_emails.empty
           and invalid_phones.empty
           and invalid_pincodes.empty
           and invalid_addresses.empty
           and invalid_names.empty
           and (duplicate_emails.empty or not duplicate_email_check)
           and (duplicate_phones.empty or not duplicate_phone_check)
           and (duplicate_addresses.empty or not duplicate_address_check)
           and (duplicate_pincodes.empty or not duplicate_pincode_check)
           and data.isnull().sum().sum() == 0
           and duplicate_records.sum() > 0
        else "PASSED"
        if invalid_ages.empty
           and invalid_marks.empty
           and invalid_courses.empty
           and invalid_dates.empty
           and invalid_emails.empty
           and invalid_phones.empty
           and invalid_pincodes.empty
           and invalid_addresses.empty
           and invalid_names.empty
           and (duplicate_emails.empty or not duplicate_email_check)
           and (duplicate_phones.empty or not duplicate_phone_check)
           and (duplicate_addresses.empty or not duplicate_address_check)
           and (duplicate_pincodes.empty or not duplicate_pincode_check)
           and data.isnull().sum().sum() == 0
        else "FAILED"
    )
}
# Explain the overall validation status
if validation_report["validation_status"] == "PASSED":
    validation_status_explanation = "All validation checks passed successfully."

elif validation_report["validation_status"] == "PASSED WITH WARNINGS":
    validation_status_explanation = "Validation passed, but duplicate records were detected."

else:
    validation_status_explanation = "One or more validation checks failed."

# Add status explanation to validation report
validation_report["validation_status_explanation"] = validation_status_explanation

# Generate validation recommendations
validation_recommendations = []
if not invalid_ages.empty:
    validation_recommendations.append(
        "Check invalid age values and enter valid ages."
    )

if not invalid_marks.empty:
    validation_recommendations.append(
        "Check invalid marks and enter values between 0 and 100."
    )

if not invalid_courses.empty:
    validation_recommendations.append(
        "Use only the allowed course names."
    )

if not invalid_dates.empty:
    validation_recommendations.append(
        "Correct invalid dates using the configured date format."
    )

if not invalid_emails.empty:
    validation_recommendations.append(
        "Enter valid email addresses."
    )

if not invalid_phones.empty:
    validation_recommendations.append(
        "Enter valid 10-digit phone numbers."
    )

if not invalid_pincodes.empty:
    validation_recommendations.append(
        "Enter valid 6-digit PIN codes."
    )

if not invalid_addresses.empty:
    validation_recommendations.append(
        "Check invalid address values."
    )

if not invalid_names.empty:
    validation_recommendations.append(
        "Remove numbers and invalid characters from names."
    )
if not duplicate_emails.empty:
    validation_recommendations.append(
        "Remove or correct duplicate email addresses."
    )

if not duplicate_phones.empty:
    validation_recommendations.append(
        "Remove or correct duplicate phone numbers."
    )

if not duplicate_addresses.empty:
    validation_recommendations.append(
        "Review and correct duplicate addresses."
    )

if not duplicate_pincodes.empty:
    validation_recommendations.append(
        "Review and correct duplicate PIN codes."
    )
# Add recommendations to validation report
validation_report["validation_recommendations"] = validation_recommendations
# Collect all validation checks
validation_checks = [
    check
    for check in validation_report.values()
    if isinstance(check, dict)
    and "status" in check
    and check.get("enabled", True)
]

# Count passed validation checks
passed_checks = sum(
    check["status"] == "PASSED"
    for check in validation_checks
)

# Calculate validation health score
total_checks = len(validation_checks)
# Count failed validation checks
failed_checks = sum(
    check["status"] == "FAILED"
    for check in validation_checks
)

# Add validation check summary to report
validation_report["total_validation_checks"] = total_checks
validation_report["passed_validation_checks"] = passed_checks
validation_report["failed_validation_checks"] = failed_checks

validation_health_score = round(
    (passed_checks / total_checks) * 100,
    2
) if total_checks > 0 else 0

# Add health score to validation report
validation_report["validation_health_score"] = validation_health_score
# Classify validation health grade
if validation_health_score >= 90:
    validation_health_grade = "Excellent"
elif validation_health_score >= 75:
    validation_health_grade = "Good"
elif validation_health_score >= 50:
    validation_health_grade = "Needs Improvement"
else:
    validation_health_grade = "Poor"

# Add health grade to validation report
validation_report["validation_health_grade"] = validation_health_grade
# Classify validation severity
if validation_report["validation_status"] == "FAILED":
    validation_severity = "CRITICAL"
elif validation_report["validation_status"] == "PASSED WITH WARNINGS":
    validation_severity = "WARNING"
else:
    validation_severity = "INFO"

# Add severity to validation report
validation_report["validation_severity"] = validation_severity
# Create the reports folder
reports_folder = project_folder / "reports"
reports_folder.mkdir(exist_ok=True)

# Save the validation report
report_path = reports_folder / "validation_report.json"

with open(report_path, "w", encoding="utf-8") as file:
    json.dump(validation_report, file, indent=4)

print("\nValidation report saved to:")
print(report_path)
print("\nValidation Status:", validation_report["validation_status"])