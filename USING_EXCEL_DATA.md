# Using testdata.xlsx in Robot Tests

## File Structure

Your Excel file should have this structure:

**File:** `data/testdata.xlsx`
**Sheet:** `TestData`

| username          | password      | expected_result |
|-------------------|---------------|-----------------|
| standard_user     | secret_sauce  | Success         |
| locked_user       | secret_sauce  | Failure         |
| problem_user      | secret_sauce  | Success         |
| performance_glitch| secret_sauce  | Success         |
| invalid_user      | wrong_pass    | Failure         |

### Column Meanings:
- **username**: Username to enter in login form
- **password**: Password to enter in login form
- **expected_result**: Either "Success" or "Failure"

---

## How Tests Use the Excel Data

### Test File: `tests/ui_tests.robot`

```robot
*** Settings ***
Library    ../libraries/excel_reader.py

*** Variables ***
${EXCEL_FILE}    testdata.xlsx
${SHEET_NAME}    TestData

*** Test Cases ***
Login Tests From Excel
    [Documentation]    Parameterized login test using data from testdata.xlsx
    
    # Read all data from Excel
    ${test_data}=    Read Excel Test Data    ${EXCEL_FILE}    ${SHEET_NAME}
    
    # Loop through each row
    FOR    ${index}    ${row}    IN ENUMERATE    @{test_data}
        # Get values from current Excel row
        ${username}=    Set Variable    ${row}[username]
        ${password}=    Set Variable    ${row}[password]
        ${expected_result}=    Set Variable    ${row}[expected_result]
        
        # Perform login
        Input Text    ${USERNAME_FIELD}    ${username}
        Input Text    ${PASSWORD_FIELD}    ${password}
        Click Button    ${LOGIN_BUTTON}
        Sleep    2s
        
        # Verify result matches expected_result column
        IF    "${expected_result}" == "Success"
            Page Should Contain    Products    # Verify login success
        ELSE IF    "${expected_result}" == "Failure"
            Element Should Be Visible    ${ERROR_CONTAINER}    # Verify error shown
        END
    END
```

---

## Workflow

```
1. Read testdata.xlsx
   └─ Get all rows from "TestData" sheet
   
2. For Each Row
   ├─ Extract: username, password, expected_result
   ├─ Input credentials
   ├─ Click login button
   ├─ Wait for result
   └─ Verify: actual result matches expected_result
   
3. Generate Report
   └─ Show: PASS/FAIL for each test case
```

---

## Running the Tests

### Verify Excel File First
```bash
cd d:\ShrabaniAutomationWorkspace\robotFrameworkPython

# Verify testdata.xlsx structure
python scripts/setup_excel_data.py

# Output shows:
# ✓ File is valid: data/testdata.xlsx
# ✓ Sheet: 'TestData'
# ✓ Headers: ['username', 'password', 'expected_result']
# ✓ Test cases: 5
```

### Run the Tests
```bash
# Run all tests
robot tests/ui_tests.robot

# Run with verbose output
robot -v LOGLEVEL:DEBUG tests/ui_tests.robot

# Run specific test
robot -t "Login Tests From Excel" tests/ui_tests.robot
```

### Expected Output
```
Login Tests From Excel                                         PASS
├─ Reads testdata.xlsx
├─ Runs Test Case 1: standard_user
│  └─ Login: Success ✓
├─ Runs Test Case 2: locked_user
│  └─ Login: Failure ✓
├─ Runs Test Case 3: problem_user
│  └─ Login: Success ✓
├─ Runs Test Case 4: performance_glitch_user
│  └─ Login: Success ✓
└─ Runs Test Case 5: invalid_user
   └─ Login: Failure ✓
```

---

## Adding More Test Data

### Option 1: Edit Excel Manually
1. Open `data/testdata.xlsx` in Excel
2. Add new rows with: username, password, expected_result
3. Save file
4. Run tests - new rows will be automatically included!

### Option 2: Add Programmatically
```python
# scripts/add_test_data.py
from openpyxl import load_workbook

wb = load_workbook('data/testdata.xlsx')
ws = wb['TestData']

# Add new row
new_row = ws.max_row + 1
ws[f'A{new_row}'] = 'new_user'
ws[f'B{new_row}'] = 'new_pass'
ws[f'C{new_row}'] = 'Success'

wb.save('data/testdata.xlsx')
```

Run: `python scripts/add_test_data.py`

---

## Excel File Validation Script

Use this script to verify your testdata.xlsx has the correct structure:

**File:** `scripts/setup_excel_data.py`

```bash
# Verify existing file
python scripts/setup_excel_data.py

# Create new file with sample data
python scripts/setup_excel_data.py create
```

---

## Data Types Supported

Excel cells can contain:
- **Text**: `standard_user` → String
- **Numbers**: `123` → Integer/Float
- **Boolean**: `TRUE` / `FALSE` → Boolean
- **Dates**: `2024-01-15` → Date

Example with multiple data types:
```
| username     | count | price  | active | test_date  |
|--------------|-------|--------|--------|------------|
| user1        | 5     | 99.99  | TRUE   | 2024-01-15 |
| user2        | 10    | 149.99 | FALSE  | 2024-01-16 |
```

Use in test:
```robot
${count}=    Convert To Integer    ${row}[count]
${price}=    Convert To Number    ${row}[price]
${active}=    Convert To Boolean    ${row}[active]
```

---

## Benefits of Excel-Based Testing

✅ **Non-Technical Team Can Update Data**
- QA team can add test cases without coding
- Testers can modify data without touching tests

✅ **Easy Test Case Management**
- 5 test cases now? Add a row
- 100 test cases later? Just add more rows
- Scales without code changes

✅ **Clear Test Data Separation**
- Tests: `tests/ui_tests.robot` (logic)
- Data: `data/testdata.xlsx` (data)
- Config: `configs/config.py` (settings)

✅ **Version Control Friendly**
- Excel file tracked in git
- History of test data changes
- Rollback to previous test data

✅ **Reporting**
- Report shows all test cases from Excel
- Clear traceability: Test Case X from Row Y
- Easy to track coverage

---

## Troubleshooting

### Error: "FileNotFoundError: Excel file not found"
**Problem:** testdata.xlsx not in `data/` folder

**Solution:**
```bash
# Create sample file
python scripts/setup_excel_data.py create

# Or copy your file to data/ folder
```

### Error: "ValueError: Sheet 'TestData' not found"
**Problem:** Sheet name is wrong

**Solution:**
```bash
# Check sheet names
python scripts/setup_excel_data.py

# Edit sheet name in ui_tests.robot if needed
${SHEET_NAME}    YourActualSheetName
```

### Error: "KeyError: 'username'"
**Problem:** Column name doesn't match

**Solution:**
Verify headers match exactly:
- `username` (not Username, USER_NAME, etc.)
- `password` (not PASSWORD, passwd, etc.)
- `expected_result` (not result, expected, etc.)

---

## Complete Example

**testdata.xlsx:**
```
Sheet: TestData

Row 1 (Header):  username | password | expected_result
Row 2:           standard_user | secret_sauce | Success
Row 3:           locked_user | secret_sauce | Failure
Row 4:           invalid_user | wrong_pass | Failure
```

**ui_tests.robot:**
```robot
*** Test Cases ***
Login Tests From Excel
    ${test_data}=    Read Excel Test Data    testdata.xlsx    TestData
    
    FOR    ${row}    IN    @{test_data}
        Go To    ${APP_URL}
        
        Input Text    ${LOGIN_USERNAME}    ${row}[username]
        Input Text    ${LOGIN_PASSWORD}    ${row}[password]
        Click Button    ${LOGIN_BUTTON}
        
        IF    "${row}[expected_result]" == "Success"
            Page Should Contain    Products
        ELSE
            Element Should Be Visible    ${ERROR_CONTAINER}
        END
    END
```

**Result:**
- Test Case 1: standard_user → Success ✓
- Test Case 2: locked_user → Failure ✓
- Test Case 3: invalid_user → Failure ✓

---

## Next Steps

1. ✅ Verify testdata.xlsx exists: `python scripts/setup_excel_data.py`
2. ✅ Run tests: `robot tests/ui_tests.robot`
3. ✅ Check test results in `reports/` folder
4. ✅ Add more test data to Excel as needed
5. ✅ Re-run tests - they'll automatically use new data!

Your tests are now fully data-driven! 🎉
