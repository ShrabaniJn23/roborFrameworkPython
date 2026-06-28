# Excel Data Handling Guide

## Installation

```bash
pip install openpyxl
```

## Framework Components

### 1. **Excel Reader Library** (`libraries/excel_reader.py`)
- `Read Excel Test Data` - Read all rows from Excel
- `Get Excel Row Count` - Count data rows
- Handles file paths automatically
- Error handling for missing files/sheets

### 2. **Keywords**

```robot
# Read test data
${data}=    Read Excel Test Data    login_test_data.xlsx    TestData

# Get row count
${count}=    Get Excel Row Count    login_test_data.xlsx    TestData
```

## Creating Excel Test Data Files

### Option A: Manual (Using Excel/LibreOffice)

1. Create file: `data/login_test_data.xlsx`
2. Create sheet: `TestData` (or custom name)
3. Add headers in first row: `username`, `password`, `expected_result`
4. Add test data rows:

| username      | password      | expected_result |
|---------------|---------------|-----------------|
| standard_user | secret_sauce  | Login Success   |
| locked_user   | secret_sauce  | Account Locked  |

### Option B: Programmatic (Python)

```python
from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "TestData"

# Headers
ws['A1'] = 'username'
ws['B1'] = 'password'
ws['C1'] = 'expected_result'

# Data rows
ws['A2'] = 'standard_user'
ws['B2'] = 'secret_sauce'
ws['C2'] = 'Login Success'

ws['A3'] = 'locked_user'
ws['B3'] = 'secret_sauce'
ws['C3'] = 'Account Locked'

wb.save('data/login_test_data.xlsx')
```

## Using in Tests

### Example 1: Simple Loop Through Data

```robot
*** Test Cases ***
Login With Multiple Users
    ${test_data}=    Read Excel Test Data    login_test_data.xlsx
    
    FOR    ${row}    IN    @{test_data}
        Input Text    ${USERNAME_FIELD}    ${row}[username]
        Input Text    ${PASSWORD_FIELD}    ${row}[password]
        Click Button    ${LOGIN_BUTTON}
        Sleep    1s
    END
```

### Example 2: With Enumeration (Get Row Index)

```robot
*** Test Cases ***
Login Test With Index
    ${test_data}=    Read Excel Test Data    login_test_data.xlsx
    
    FOR    ${index}    ${row}    IN ENUMERATE    @{test_data}
        Log    Test case ${index + 1}: ${row}[username]
        # Test logic here
    END
```

### Example 3: Multiple Sheets

```robot
*** Test Cases ***
Test Success Scenarios
    ${success_data}=    Read Excel Test Data    test_data.xlsx    SuccessScenarios
    FOR    ${row}    IN    @{success_data}
        # Test logic
    END

Test Failure Scenarios
    ${failure_data}=    Read Excel Test Data    test_data.xlsx    FailureScenarios
    FOR    ${row}    IN    @{failure_data}
        # Test logic
    END
```

## Best Practices

### 1. **Organize by Sheet**
```
login_test_data.xlsx
├─ Sheet: SuccessScenarios
├─ Sheet: FailureScenarios
├─ Sheet: EdgeCases
└─ Sheet: PerformanceTests
```

### 2. **Use Descriptive Column Names**
```
username | password | expected_result | test_priority | browser
```

### 3. **Keep Data Separate from Tests**
- Excel files in: `data/` directory
- Tests in: `tests/` directory
- Keeps data management separate

### 4. **Use Constants for Sheet Names**

```robot
*** Variables ***
${EXCEL_FILE}    test_data.xlsx
${SHEET_SUCCESS}    SuccessScenarios
${SHEET_FAILURE}    FailureScenarios
```

## Complete Example

**data/login_test_data.xlsx:**
```
Sheet: TestData
┌──────────────┬──────────────┬─────────────────┐
│ username     │ password     │ expected_result │
├──────────────┼──────────────┼─────────────────┤
│ standard_user│ secret_sauce │ Login Success   │
│ locked_user  │ secret_sauce │ Account Locked  │
│ invalid_user │ wrong_pass   │ Invalid Creds   │
└──────────────┴──────────────┴─────────────────┘
```

**tests/data_driven_tests.robot:**
```robot
*** Test Cases ***
Parameterized Login Test
    ${data}=    Read Excel Test Data    login_test_data.xlsx    TestData
    
    FOR    ${row}    IN    @{data}
        Go To    ${APP_URL}
        Input Text    ${USERNAME_FIELD}    ${row}[username]
        Input Text    ${PASSWORD_FIELD}    ${row}[password]
        Click Button    ${LOGIN_BUTTON}
        Sleep    1s
        Log    Tested: ${row}[username]
    END
```

## Data Types in Excel

Robot Framework reads Excel values as-is:
- **Text**: `standard_user` → `"standard_user"`
- **Numbers**: `123` → `123` (integer)
- **Decimals**: `3.14` → `3.14` (float)
- **Booleans**: `TRUE` / `FALSE` → boolean
- **Dates**: `2024-01-15` → date object

Convert if needed:
```robot
${count}=    Convert To Integer    ${row}[count]
${price}=    Convert To Number    ${row}[price]
${active}=    Convert To Boolean    ${row}[active]
```

## Troubleshooting

### File Not Found
```
FileNotFoundError: Excel file not found: data/test_data.xlsx
```
**Solution:** Ensure file exists in `data/` directory

### Sheet Not Found
```
ValueError: Sheet 'TestData' not found
```
**Solution:** Check sheet name matches exactly (case-sensitive)

### Library Not Installed
```
ImportError: openpyxl not installed
```
**Solution:** 
```bash
pip install openpyxl
```

## Advanced: Custom Data Processing

```python
# libraries/excel_reader.py - Add custom method

@keyword('Filter Excel Data')
def filter_excel_data(self, file_name, sheet_name, column, value):
    """Filter Excel data by column value"""
    from openpyxl import load_workbook
    
    # Read data
    data = self.read_excel_test_data(file_name, sheet_name)
    
    # Filter
    filtered = [row for row in data if row[column] == value]
    
    return filtered
```

Usage:
```robot
${priority_high}=    Filter Excel Data    data.xlsx    TestData    priority    High
```

## Running Tests

```bash
# Run specific data-driven test file
robot tests/data_driven_tests.robot

# Run with specific tags
robot --include data-driven tests/

# Run with verbose output
robot -v LOGLEVEL:DEBUG tests/data_driven_tests.robot
```

## Benefits

✅ **Easy test data management** - Change data without modifying tests
✅ **Scalable** - Add hundreds of test cases by adding rows
✅ **Maintainable** - Non-technical team members can update data
✅ **Reusable** - Same data file used by multiple tests
✅ **Flexible** - Multiple sheets for different scenarios

See [data_driven_tests.robot](../tests/data_driven_tests.robot) for complete examples!
