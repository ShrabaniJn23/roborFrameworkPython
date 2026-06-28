# UI & API Test Framework with Robot Framework

A comprehensive test automation framework built with Robot Framework and Python for testing both REST APIs and web user interfaces.

## 🏗️ Project Structure

```
robotFrameworkPython/
├── tests/                           # Test suites
│   ├── api_tests.robot             # API test cases
│   ├── ui_tests.robot              # UI test cases
│   └── smoke_tests.robot           # Quick sanity tests
├── keywords/                        # Reusable Robot Framework keywords
│   ├── api_keywords.robot          # API-specific keywords
│   ├── ui_keywords.robot           # UI-specific keywords
│   └── common_keywords.robot       # Shared keywords
├── libraries/                       # Custom Python libraries
│   ├── api_client.py               # API testing library
│   └── ui_helper.py                # UI testing library
├── configs/                         # Configuration files
│   └── config.py                   # Test environment configuration
├── data/                            # Test data
│   ├── api_test_data.json          # API test data
│   └── locators.py                 # UI element locators
├── reports/                         # Test execution reports (generated)
├── robot.yaml                       # Robot Framework configuration
├── requirements.txt                 # Python dependencies
├── .env.example                     # Environment variables template
└── run_*.bat / run_*.sh            # Test execution scripts
```

## 📦 Core Components Explained

### 1. **Custom Libraries** (`libraries/`)

#### **api_client.py** - API Testing Library
Provides high-level keywords for REST API testing.

**Key Features:**
- **HTTP Methods**: GET, POST, PUT, DELETE, PATCH
- **Request Management**: Set base URL, headers, authorization
- **Response Handling**: Status validation, JSON parsing, assertions
- **Error Handling**: Comprehensive exception handling with logging

**Main Keywords:**
```
Set Base Url(url)                      # Set API base URL
Set Request Headers(headers_dict)      # Set request headers
Set Authorization Header(auth_type, token)  # Set auth header
Get Request(endpoint, params)          # Perform GET request
Post Request(endpoint, json_data)      # Perform POST request
Put Request(endpoint, json_data)       # Perform PUT request
Delete Request(endpoint)               # Perform DELETE request
Patch Request(endpoint, json_data)     # Perform PATCH request
Response Status Should Be(expected_status)  # Verify status code
Get Response Json()                    # Parse response as JSON
Json Response Should Contain Key(key)  # Verify JSON contains key
Get Json Response Value(key)           # Extract value by key
```

**How it works:**
1. Maintains a session object with default headers
2. Constructs URLs from base_url + endpoint
3. Stores last response for validation
4. Logs all requests and responses for debugging
5. Validates HTTP status codes and response content

---

#### **ui_helper.py** - UI Testing Library
Provides high-level keywords for web UI automation with Selenium.

**Key Features:**
- **Browser Control**: Open, close, manage browser instances
- **Element Interaction**: Click, input text, select dropdowns
- **Wait Strategies**: Implicit waits, element visibility checks
- **Verification**: Text content, element visibility, page properties
- **Reporting**: Screenshots, logging, element tracking

**Main Keywords:**
```
Open Browser To Url(url, browser)         # Open browser and navigate
Close All Browsers()                      # Close all browser instances
Click Element By Xpath/Id/Css(locator)    # Click elements
Input Text By Xpath/Id(locator, text)     # Input text in fields
Clear Input Field(locator)                # Clear input field
Get Element Text(locator)                 # Retrieve element text
Element Should Be Visible(locator)        # Verify element visible
Wait Until Element Is Visible(locator)    # Wait for element
Wait Until Element Is Enabled(locator)    # Wait for element enabled
Select From List By Value/Label(...)      # Select dropdown options
Page Should Contain/Not Contain Text(...) # Verify page content
Get Page Title()                          # Get page title
Get Current Url()                         # Get current URL
Screenshot(filename)                      # Capture screenshot
```

**How it works:**
1. Wraps SeleniumLibrary for browser automation
2. Supports multiple locator strategies (XPath, ID, CSS)
3. Implements wait strategies to handle dynamic content
4. Logs all actions for detailed test reports
5. Handles element waits before interaction to avoid StaleElementException

---

### 2. **Keyword Libraries** (`keywords/`)

#### **api_keywords.robot** - High-level API Keywords
Combines ApiClient library keywords into business-level operations.

**Example Keywords:**
```
Setup API Testing(base_url)              # Initialize API testing
Perform Get Request And Verify(...)      # GET with validation
Perform Post Request And Verify(...)     # POST with validation
Verify Json Key Exists(key)              # Check JSON structure
Get Json Value By Key(key)               # Extract JSON value
Set Auth Header For Api(token, auth_type) # Setup authentication
```

**Use Case**: Simplifies test cases by providing domain-specific keywords

---

#### **ui_keywords.robot** - High-level UI Keywords
Combines UiHelper library keywords into user workflows.

**Example Keywords:**
```
Setup Browser Session(url, browser)      # Open browser with logging
Login To Application(...)                # Complete login workflow
Verify Element Contains Text(...)        # Text verification
Search For Item(...)                     # Search workflow
Navigate To Page Section(...)            # Navigation workflow
```

**Use Case**: Reduces test complexity by creating reusable user scenarios

---

#### **common_keywords.robot** - Shared Keywords
Generic keywords used by both API and UI tests.

**Example Keywords:**
```
Log Test Header(test_name)               # Format test output
Log Test Footer(status)                  # Format test footer
Wait And Click Element(...)              # Combined wait + click
Fill Form Field(locator, value)          # Field filling
```

---

### 3. **Test Suites** (`tests/`)

#### **api_tests.robot** - REST API Test Suite
Comprehensive API testing examples using JSONPlaceholder API.

**Test Cases:**
1. **Test Get All Posts** - Retrieve all posts, verify non-empty response
2. **Test Get Specific User** - Retrieve user, verify structure
3. **Test Create New Post** - POST request, verify creation status
4. **Test Update Post** - PUT request, verify update
5. **Test Delete Post** - DELETE request, verify success
6. **Test Patch Post** - PATCH request for partial update
7. **Test Get Request With Query Parameters** - Filtered GET request
8. **Test Response Validation** - Response content verification

**Key Points:**
- Uses real public API (jsonplaceholder.typicode.com)
- Demonstrates all HTTP methods
- Shows request/response validation patterns
- Includes error handling

---

#### **ui_tests.robot** - Web UI Test Suite
UI automation examples using SauceDemo web application.

**Test Cases:**
1. **Test User Login Success** - Valid login scenario
2. **Test User Login Failure** - Invalid credentials handling
3. **Test Add Product To Cart** - Shopping cart functionality
4. **Test Page Navigation** - Page-to-page navigation
5. **Test Verify Product List** - Product display verification
6. **Test Sort Products** - Dropdown sorting functionality

**Key Points:**
- Uses free public web app (saucedemo.com)
- Demonstrates login workflows
- Shows cart operations
- Includes page navigation patterns
- Multiple locator strategies (ID, XPath)

---

#### **smoke_tests.robot** - Quick Sanity Tests
Fast health checks for both API and UI.

**Test Cases:**
1. **Smoke Test - API Health Check** - API connectivity
2. **Smoke Test - Application Load** - UI app loads

**Use Case**: Quick verification before full test run

---

### 4. **Configuration** (`configs/`)

#### **config.py** - Environment Configuration
Centralized configuration management using environment variables.

**Configuration Properties:**
```python
API_BASE_URL          # Base URL for API requests
API_TIMEOUT           # API request timeout
BROWSER_TYPE          # Browser for UI tests (chrome, firefox, etc.)
HEADLESS_MODE         # Run browser in headless mode
UI_TIMEOUT            # UI element wait timeout
APP_URL               # Application URL for testing
TEST_DATA_PATH        # Path to test data files
REPORT_PATH           # Output directory for reports
TEST_USERNAME         # Default test username
TEST_PASSWORD         # Default test password
API_TOKEN             # API authentication token
```

**Usage:**
```python
from configs.config import TestConfig

config = TestConfig.get_config()
base_url = TestConfig.API_BASE_URL
```

**Benefits:**
- Environment-specific settings
- Secure credential management
- Easy CI/CD integration
- No hardcoded values

---

### 5. **Test Data** (`data/`)

#### **api_test_data.json**
Contains test data payloads for API requests.

**Structure:**
```json
{
  "user_creation": {...},
  "user_update": {...},
  "search_params": {...}
}
```

**Usage**: Load and reuse test data across multiple tests

---

#### **locators.py**
Centralized repository of UI element locators.

**Structure:**
```python
UI_LOCATORS = {
  "login_page": {...},
  "dashboard": {...},
  "user_list": {...},
  "common": {...}
}
```

**Benefits:**
- Single point of maintenance
- Easy updates when UI changes
- Organized by page/section
- Reduces duplication

---

### 6. **Execution Scripts**

#### Windows Batch Scripts (.bat)
```bash
run_all_tests.bat          # Run all test suites
run_api_tests.bat          # Run API tests only
run_ui_tests.bat           # Run UI tests only
run_smoke_tests.bat        # Run smoke tests only
```

#### Linux/Mac Scripts (.sh)
```bash
run_all_tests.sh           # Run all test suites
run_api_tests.sh           # Run API tests only
run_ui_tests.sh            # Run UI tests only
run_smoke_tests.sh         # Run smoke tests only
```

---

### 7. **Configuration Files**

#### **robot.yaml**
Robot Framework configuration file.

**Settings:**
- Log level configuration (INFO, DEBUG, TRACE)
- Output and report directories
- Test timeout settings
- Tag documentation and organization
- Screenshot capture settings

---

#### **.env.example**
Environment variables template.

**Copy to .env and update with your values:**
```bash
cp .env.example .env
# Edit .env with your API keys, URLs, credentials
```

---

#### **requirements.txt**
Python package dependencies.

**Packages:**
- `robotframework` - Test framework
- `robotframework-seleniumlibrary` - Browser automation
- `robotframework-requests` - HTTP requests library
- `requests` - Python HTTP library
- `selenium` - WebDriver for Selenium
- `python-dotenv` - Environment variable management
- `PyYAML` - YAML parsing

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Chrome/Firefox/Edge browser (for UI tests)

### Installation

1. **Clone/Create Project**
```bash
cd robotFrameworkPython
```

2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

3. **Setup Environment Variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. **Download WebDriver** (if needed)
- SeleniumLibrary can auto-download WebDriver
- Or manually: https://chromedriver.chromium.org/

### Running Tests

**Windows:**
```bash
# Run all tests
run_all_tests.bat

# Run specific suite
run_api_tests.bat
run_ui_tests.bat
run_smoke_tests.bat
```

**Linux/Mac:**
```bash
# Run all tests
bash run_all_tests.sh

# Run specific suite
bash run_api_tests.sh
bash run_ui_tests.sh
bash run_smoke_tests.sh
```

**Manual Command:**
```bash
robot --outputdir reports tests/
robot --outputdir reports --tag api tests/
robot --outputdir reports --tag ui tests/
```

---

## 📊 Test Reports

After test execution, Robot Framework generates:

- **output.xml** - Detailed test execution data
- **log.html** - Comprehensive test log
- **report.html** - Test summary and statistics

**View Reports:**
```bash
# Open in browser
reports/report.html
reports/log.html
```

---

## 🔧 Customization Guide

### Adding New API Tests

1. **Create test case in tests/api_tests.robot:**
```robot
Test New API Endpoint
    [Documentation]    Test description
    [Tags]    api    smoke
    
    Set Base Url    https://api.example.com
    Get Request    /endpoint
    Response Status Should Be    200
    ${response}=    Get Response Json
    # Add assertions
```

2. **Add custom API keyword in keywords/api_keywords.robot:**
```robot
Custom API Operation
    [Arguments]    ${param}
    Get Request    /endpoint/${param}
    Response Status Should Be    200
```

### Adding New UI Tests

1. **Update locators in data/locators.py:**
```python
"my_page": {
    "element_name": "xpath=//your/xpath"
}
```

2. **Create test case in tests/ui_tests.robot:**
```robot
Test New UI Feature
    [Documentation]    Test description
    [Tags]    ui
    
    Open Browser To Url    ${APP_URL}    chrome
    Click Element By Xpath    ${ELEMENT_XPATH}
    Wait Until Element Is Visible    ${TARGET_ELEMENT}
    # Add assertions
```

### Adding Custom Keywords

1. **Add keyword to keywords/custom_keywords.robot:**
```robot
My Custom Keyword
    [Arguments]    ${arg1}    ${arg2}
    # Keyword implementation
```

2. **Use in test cases:**
```robot
Test Using Custom Keyword
    My Custom Keyword    value1    value2
```

---

## 📝 Best Practices

1. **Maintain Locators Centrally** - Update locators.py, not hardcoded in tests
2. **Use Meaningful Test Names** - Test names should describe what's being tested
3. **Add Documentation** - Include [Documentation] in all test cases
4. **Tag Tests Appropriately** - Use tags for filtering (api, ui, smoke, regression)
5. **Use Wait Strategies** - Wait for elements rather than hard Sleep
6. **Capture Screenshots** - On failure for UI tests
7. **Clean Test Data** - Use Setup/Teardown for test isolation
8. **Log Actions** - Enable comprehensive logging for debugging
9. **Version Control** - Exclude reports/ directory (.gitignore)
10. **Environment Variables** - Never hardcode credentials

---

## 🐛 Troubleshooting

### API Tests Fail
- Verify API base URL is accessible
- Check API request/response format
- Review API documentation
- Check authorization tokens

### UI Tests Fail
- Verify browser and WebDriver versions match
- Check element locators are correct
- Increase wait timeouts for slow applications
- Review browser console errors
- Check screenshot in reports directory

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Verify Robot Framework installation
robot --version
```

---

## 📚 Additional Resources

- [Robot Framework Documentation](https://robotframework.org/docs/)
- [SeleniumLibrary Documentation](https://robotframework.org/SeleniumLibrary/)
- [Requests Library Documentation](https://docs.python-requests.org/)
- [Robot Framework REST API](https://docs.robotframework.org/latest/index.html)

---

## 🤝 Contributing

When adding tests or features:

1. Follow existing naming conventions
2. Add comprehensive documentation
3. Update relevant configuration files
4. Test locally before committing
5. Add to appropriate test suite
6. Include tags for filtering

---

## 📄 License

This project is open source and available under the MIT License.

---

## ✅ Summary

This framework provides:
- ✅ **API Testing** - Complete REST API automation
- ✅ **UI Testing** - Web browser automation
- ✅ **Reusable Keywords** - DRY principle adherence
- ✅ **Custom Libraries** - Python integration
- ✅ **Configuration Management** - Environment-specific settings
- ✅ **Test Reports** - Detailed test results
- ✅ **Scalability** - Easy to extend with new tests
- ✅ **Maintainability** - Centralized data and locators

**Ready to automate your tests!**
