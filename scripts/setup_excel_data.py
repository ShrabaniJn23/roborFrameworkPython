"""
Helper script to create or verify testdata.xlsx structure
Run this to validate or create the Excel file with proper structure
"""

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill
import os


def create_testdata_xlsx():
    """Create testdata.xlsx with proper structure and sample data"""
    file_path = os.path.join('data', 'testdata.xlsx')
    
    # Create workbook
    wb = Workbook()
    ws = wb.active
    ws.title = "TestData"
    
    # Define headers
    headers = ['username', 'password', 'expected_result']
    
    # Style headers
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")
    
    # Write headers
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col)
        cell.value = header
        cell.fill = header_fill
        cell.font = header_font
    
    # Sample test data
    test_data = [
        ['standard_user', 'secret_sauce', 'Success'],
        ['locked_user', 'secret_sauce', 'Failure'],
        ['problem_user', 'secret_sauce', 'Success'],
        ['performance_glitch_user', 'secret_sauce', 'Success'],
        ['invalid_user', 'wrong_password', 'Failure'],
    ]
    
    # Write test data
    for row_idx, row_data in enumerate(test_data, 2):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx).value = value
    
    # Adjust column widths
    ws.column_dimensions['A'].width = 20
    ws.column_dimensions['B'].width = 20
    ws.column_dimensions['C'].width = 20
    
    # Save workbook
    wb.save(file_path)
    print(f"✓ Created: {file_path}")
    print(f"✓ Total test cases: {len(test_data)}")
    print(f"\nTest data:")
    print("-" * 60)
    print(f"{'Username':<20} {'Password':<20} {'Expected Result':<20}")
    print("-" * 60)
    for row in test_data:
        print(f"{row[0]:<20} {row[1]:<20} {row[2]:<20}")
    print("-" * 60)


def verify_testdata_xlsx():
    """Verify existing testdata.xlsx has correct structure"""
    file_path = os.path.join('data', 'testdata.xlsx')
    
    if not os.path.exists(file_path):
        print(f"✗ File not found: {file_path}")
        return False
    
    try:
        wb = load_workbook(file_path)
        
        # Check for TestData sheet
        if "TestData" not in wb.sheetnames:
            print(f"✗ Sheet 'TestData' not found. Available sheets: {wb.sheetnames}")
            return False
        
        ws = wb["TestData"]
        
        # Check headers
        expected_headers = ['username', 'password', 'expected_result']
        actual_headers = [cell.value for cell in ws[1]]
        actual_headers = [h for h in actual_headers if h is not None]
        
        if actual_headers != expected_headers:
            print(f"✗ Headers mismatch!")
            print(f"  Expected: {expected_headers}")
            print(f"  Actual: {actual_headers}")
            return False
        
        # Count data rows
        data_rows = ws.max_row - 1  # Exclude header
        print(f"✓ File is valid: {file_path}")
        print(f"✓ Sheet: 'TestData'")
        print(f"✓ Headers: {actual_headers}")
        print(f"✓ Test cases: {data_rows}")
        
        print(f"\nTest data:")
        print("-" * 60)
        print(f"{'Row':<5} {'Username':<20} {'Password':<20} {'Expected Result':<15}")
        print("-" * 60)
        
        for idx, row in enumerate(ws.iter_rows(min_row=2, max_row=ws.max_row, values_only=True), 1):
            if row[0] is None:  # Stop at empty rows
                break
            print(f"{idx:<5} {str(row[0]):<20} {str(row[1]):<20} {str(row[2]):<15}")
        
        print("-" * 60)
        return True
        
    except Exception as e:
        print(f"✗ Error reading file: {e}")
        return False


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == 'create':
        print("Creating testdata.xlsx with sample data...\n")
        create_testdata_xlsx()
    else:
        print("Verifying testdata.xlsx...\n")
        verify_testdata_xlsx()
        print("\nTo create a new file with sample data, run:")
        print("  python scripts/setup_excel_data.py create")
