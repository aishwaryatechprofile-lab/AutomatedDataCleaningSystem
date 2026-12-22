# Automated Data Cleaning & Validation System

## Project Overview

The Automated Data Cleaning & Validation System is a Python-based project that automates dataset profiling, data cleaning, and data validation using Pandas.

It helps identify data quality issues, clean datasets, and generate reports automatically.

## Project Objectives

- Identify missing and invalid values.
- Analyze dataset structure and statistics.
- Detect duplicate and potential duplicate records.
- Clean data using suitable methods.
- Validate the cleaned dataset.
- Generate reports in JSON format.

## Features

### 1. Dataset Profiling
- Displays total rows and columns.
- Identifies column names and data types.
- Calculates unique values and unique value percentages.
- Identifies missing values and missing value percentages.
- Calculates numerical and categorical statistics.
- Identifies the most frequent value in each column.
- Detects duplicate and potential duplicate records.

### 2. Data Cleaning
- Handles missing values in numerical columns.
- Converts invalid age values into missing values.
- Fills missing numerical values using median imputation.
- Normalizes text values by removing unnecessary spaces.
- Cleans and standardizes data fields.
- Identifies potential duplicate records.
- Saves the cleaned dataset as a CSV file.
- Records cleaning activities in a JSON cleaning log.

### 3. Data Validation
- Checks for missing and invalid values.
- Validates age and marks ranges.
- Validates course names and admission dates.
- Validates email addresses, phone numbers, and pincodes.
- Checks names and addresses for invalid values.
- Detects duplicate emails, phone numbers, addresses, and pincodes.
- Calculates validation health score and health grade.
- Classifies validation severity.
- Generates configurable recommendations.
- Produces a detailed JSON validation report.

### 4. Workflow Automation
- Executes the complete data processing pipeline through main.py.
- Integrates dataset profiling, data cleaning, and data validation.
- Uses configurable validation rules from config.json.
- Generates profiling, cleaning, and validation reports automatically.
- Saves cleaned datasets and reports in their respective folders.
- Displays the overall validation status after execution.

## System Architecture

The Automated Data Cleaning & Validation System follows a modular pipeline architecture. The main.py file controls the execution of three independent Python modules.

### Workflow

1. **Input Dataset:** The system reads the sample dataset from `data/sample_data.csv`.
2. **Dataset Profiling:** The `src/profiling.py` module analyzes the dataset structure, data types, missing values, statistics, and duplicate records.
3. **Data Cleaning:** The `src/cleaning.py` module handles missing values, converts invalid age values, performs median imputation, and saves the cleaned dataset.
4. **Data Validation:** The `src/validation.py` module checks data quality, identifies invalid and duplicate values, calculates the validation health score, and generates recommendations.
5. **Output Generation:** The system saves the cleaned dataset and JSON reports in the `data/` and `reports/` folders.

### Module Execution

The `main.py` file uses Python's subprocess module to execute the profiling, cleaning, and validation modules in sequence. It also handles execution errors and stops the pipeline if a module fails.
## Technologies Used

- Python
- Pandas
- JSON
- Git
- GitHub

## Project Structure

```text
AutomatedDataCleaningSystem/
|
|-- data/
|   |-- sample_data.csv
|   |-- cleaned_data.csv
|
|-- reports/
|   |-- profiling_report.json
|   |-- cleaning_log.json
|   |-- validation_report.json
|
|-- src/
|   |-- profiling.py
|   |-- cleaning.py
|   |-- validation.py
|
|-- main.py
|-- config.json
|-- requirements.txt
|-- README.md
|-- .gitignore
```

## Data Flow Diagram
The system follows a sequential data flow. The input CSV dataset passes through profiling, cleaning, and validation stages. The final cleaned dataset and JSON reports are saved in their respective folders.
```mermaid
flowchart TD
    A[Input Dataset<br/>sample_data.csv] --> B[Dataset Profiling]
    B --> C[Data Cleaning]
    C --> D[Data Validation]
    D --> E[Cleaned Dataset]
    D --> F[JSON Reports]
```
## Module Description
The project is divided into independent Python modules. Each module performs a specific task in the automated data processing pipeline.
### 1. main.py

- Acts as the main controller of the project.
- Executes profiling, cleaning, and validation modules in sequence.
- Uses Python's subprocess module to run each module.
- Handles errors during module execution.
- Displays the final project execution summary.
### 2. profiling.py

- Reads the input dataset from the CSV file.
- Displays the dataset shape and column names.
- Identifies missing values and duplicate records.
- Detects invalid age values.
- Generates a profiling report in JSON format.
### 3. cleaning.py

- Reads the original dataset.
- Handles missing values in the dataset.
- Converts invalid age values into missing values.
- Uses median imputation to fill missing age and marks.
- Identifies potential duplicate records.
- Saves the cleaned dataset as a CSV file.
- Generates a cleaning log in JSON format.
### 4. validation.py

- Reads the cleaned dataset.
- Checks missing values and invalid data.
- Identifies duplicate records and duplicate field values.
- Calculates the validation health score.
- Assigns a validation health grade and severity level.
- Generates recommendations based on data quality issues.
- Determines the overall validation status.
- Saves the validation report in JSON format.

## Sample Input and Output

### Input Dataset

The system uses `data/sample_data.csv` as the original input dataset.

The sample dataset contains:

- Missing age and marks values.
- Invalid age values.
- Invalid names, email addresses, and phone numbers.
- Invalid pincodes and addresses.
- Duplicate student details.

### Cleaned Dataset

After the cleaning process, the system generates `data/cleaned_data.csv`.

The cleaning process:

- Converts invalid age values into missing values.
- Fills missing age values using the median.
- Fills missing marks using the median.
- Identifies potential duplicate records.

### Validation Results

The validation module checks the cleaned dataset and generates a JSON report containing data quality results, duplicate records, health score, severity, and recommendations.

## How to Run the Project

1. Install Python 3.13.
2. Open the project folder in PowerShell.
3. Create a virtual environment (first-time setup only):

```bash
python -m venv .venv
```

4. Activate the virtual environment:

```bash
.venv\Scripts\Activate.ps1
```

5. Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

6. Run the project:

```bash
python main.py
```




## Output

The system generates:

- A dataset profiling report.
- A data cleaning log.
- A data validation report.
- A cleaned CSV dataset.

All reports are saved in the `reports/` folder, and the cleaned dataset is saved in the `data/` folder.

## Project Status

The core development of the Automated Data Cleaning & Validation System is completed, including dataset profiling, data cleaning, data validation, report generation, and workflow automation.

## Author

Developed as a Python data cleaning and validation project.