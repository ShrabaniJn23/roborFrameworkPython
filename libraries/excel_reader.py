"""
Excel Data Reader Library for Robot Framework
Handles reading test data from Excel files
"""
from robot.api.deco import keyword
import os


class ExcelDataReader:
    """Read test data from Excel files"""
    
    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    
    def __init__(self):
        """Initialize Excel reader library"""
        pass
    
    @keyword
    def read_excel_test_data(self, file_name, sheet_name="TestData"):
        """
        Read test data from Excel file
        
        Args:
            file_name: Name of Excel file in data directory (e.g., 'test_data.xlsx')
            sheet_name: Name of sheet to read (default: 'TestData')
        
        Returns:
            List of dictionaries, one per row
        
        Example:
            ${data}=    Read Excel Test Data    login_data.xlsx
            FOR    ${row}    IN    @{data}
                Log    ${row}[username]
            END
        """
        try:
            from openpyxl import load_workbook
        except ImportError:
            raise ImportError("openpyxl not installed. Run: pip install openpyxl")
        
        # Build file path
        data_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
        file_path = os.path.join(data_dir, file_name)
        
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Excel file not found: {file_path}")
        
        # Read workbook
        workbook = load_workbook(file_path)
        
        if sheet_name not in workbook.sheetnames:
            raise ValueError(
                f"Sheet '{sheet_name}' not found. Available sheets: {workbook.sheetnames}"
            )
        
        sheet = workbook[sheet_name]
        
        # Get headers from first row
        headers = []
        for cell in sheet[1]:
            if cell.value is None:
                break
            headers.append(cell.value)
        
        # Get data rows
        data = []
        for row in sheet.iter_rows(min_row=2, values_only=True):
            if row[0] is None:  # Stop at empty rows
                break
            
            row_data = {}
            for idx, header in enumerate(headers):
                row_data[header] = row[idx]
            data.append(row_data)
        
        workbook.close()
        return data
    
    @keyword
    def get_excel_row_count(self, file_name, sheet_name="TestData"):
        """Get number of data rows in Excel sheet (excluding header)"""
        from openpyxl import load_workbook
        
        data_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
        file_path = os.path.join(data_dir, file_name)
        
        workbook = load_workbook(file_path)
        sheet = workbook[sheet_name]
        
        row_count = sheet.max_row - 1  # Exclude header
        workbook.close()
        
        return row_count
