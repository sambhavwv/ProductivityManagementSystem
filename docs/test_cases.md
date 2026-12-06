# Test Cases: Productivity Management System

## 1. Introduction
Testing was performed to verify the functionality, reliability, and data integrity of the Python-Based Productivity Management System.

## 2. Manual Testing

| Test ID | Test Description | Expected Result | Status |
|---|---|---|---|
| TC01 | View all tasks | Display stored tasks | Passed |
| TC02 | Add a valid task | New task is saved | Passed |
| TC03 | Update an existing task | Task details are updated | Passed |
| TC04 | Search for a task | Matching task is displayed | Passed |
| TC05 | Mark a task completed | Task status changes to Completed | Passed |
| TC06 | Delete a task | Selected task is removed | Passed |
| TC07 | Enter an empty task name | Input is rejected | Passed |
| TC08 | Enter negative hours | Input is rejected | Passed |
| TC09 | Enter an invalid category | Input is rejected | Passed |
| TC10 | Enter an invalid priority | Input is rejected | Passed |
| TC11 | Enter an invalid date | Input is rejected | Passed |

## 3. Automated Testing

Automated testing was performed using Python's built-in `unittest` framework.

The test suite checks:
- Dataset is not empty.
- Dataset contains 201 records.
- Required columns are present.
- No missing values exist.
- Hours spent are positive.
- Category analysis returns four groups.
- Priority analysis returns three groups.
- Task IDs are unique.
- Categories, priorities, and statuses contain valid values.

## 4. Dataset Validation

The final dataset was checked using Pandas.

| Validation | Result |
|---|---:|
| Total Records | 201 |
| Missing Values | 0 |
| Duplicate Rows | 0 |

## 5. Test Execution

Command used:

`python -m unittest discover -s tests -v`

Expected result: All 11 automated tests pass successfully.

## 6. Conclusion

Manual and automated testing help verify that the Productivity Management System performs its main operations correctly and maintains valid task data.
