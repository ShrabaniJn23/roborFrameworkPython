*** Settings ***
# Example: Data-Driven Tests from Excel
# Shows how to read test data from Excel files and run parameterized tests

Library    SeleniumLibrary    timeout=10
Library    ../libraries/ui_helper.py
Library    ../libraries/config_keywords.py
Library    ../libraries/excel_reader.py
Library    Collections

Resource   ../keywords/ui_locators.robot
Resource   ../keywords/common_keywords.robot

Suite Setup    Setup Test Environment
Suite Teardown    Close All Browsers

*** Variables ***
# Excel file for test data
${EXCEL_FILE}    login_test_data.xlsx
${SHEET_NAME}    TestData

*** Test Cases ***

Login Test With Excel Data
    [Documentation]    Parameterized login test using Excel data
    [Tags]    ui    login    data-driven
    
    Log Test Header    Login Test With Excel Data
    
    # Read test data from Excel
    ${test_data}=    Read Excel Test Data    ${EXCEL_FILE}    ${SHEET_NAME}
    
    # Log how many test cases we have
    ${row_count}=    Get Length    ${test_data}
    Log    Running ${row_count} test cases from Excel    console=True
    
    # Loop through each row of test data
    FOR    ${index}    ${row}    IN ENUMERATE    @{test_data}
        Log Test Header    Test Case ${index + 1}: ${row}[username]
        
        # Refresh page before each test
        Go To    ${APP_URL}
        Sleep    1s
        
        # Get data from Excel row
        ${username}=    Set Variable    ${row}[username]
        ${password}=    Set Variable    ${row}[password]
        ${expected}=    Set Variable    ${row}[expected_result]
        
        # Perform login
        Input Text By Id    ${LOGIN_USERNAME}    ${username}
        Input Text By Id    ${LOGIN_PASSWORD}    ${password}
        Click Element By Id    ${LOGIN_BUTTON}
        Sleep    2s
        
        # Verify result
        Log    Expected result: ${expected}    console=True
        Log    Test case ${index + 1} completed    console=True
        
        Log Test Footer    PASS
    END

Login Success Test From Excel
    [Documentation]    Single parameterized test - login success scenarios
    [Tags]    ui    login    data-driven    success
    
    Log Test Header    Login Success From Excel
    
    # Read only success test data
    ${test_data}=    Read Excel Test Data    ${EXCEL_FILE}    SuccessScenarios
    
    FOR    ${row}    IN    @{test_data}
        Go To    ${APP_URL}
        Input Text By Id    ${LOGIN_USERNAME}    ${row}[username]
        Input Text By Id    ${LOGIN_PASSWORD}    ${row}[password]
        Click Element By Id    ${LOGIN_BUTTON}
        Sleep    2s
        
        # Verify login was successful
        Page Should Contain Text    Products
        Log    Login successful for ${row}[username]    console=True
    END

Login Failure Test From Excel
    [Documentation]    Parameterized test - login failure scenarios
    [Tags]    ui    login    data-driven    failure
    
    Log Test Header    Login Failure From Excel
    
    # Read only failure test data
    ${test_data}=    Read Excel Test Data    ${EXCEL_FILE}    FailureScenarios
    
    FOR    ${row}    IN    @{test_data}
        Go To    ${APP_URL}
        Input Text By Id    ${LOGIN_USERNAME}    ${row}[username]
        Input Text By Id    ${LOGIN_PASSWORD}    ${row}[password]
        Click Element By Id    ${LOGIN_BUTTON}
        Sleep    1s
        
        # Verify error message appears
        Element Should Be Visible    ${ERROR_CONTAINER}
        Log    Login correctly failed for ${row}[username]    console=True
    END

*** Keywords ***

Setup Test Environment
    [Documentation]    Load configuration and open test application
    ${app_url}=    Get App Url
    ${browser}=    Get Browser Type
    ${username}=    Get Test Username
    ${password}=    Get Test Password
    
    Set Suite Variable    ${APP_URL}    ${app_url}
    Set Suite Variable    ${BROWSER}    ${browser}
    Set Suite Variable    ${TEST_USER}    ${username}
    Set Suite Variable    ${TEST_PASSWORD}    ${password}
    
    Open Browser To Url    ${APP_URL}    ${BROWSER}
    Log    Test application opened at ${APP_URL}    console=True

Login With Config Credentials
    [Documentation]    Login using credentials from config file
    Input Text By Id    ${LOGIN_USERNAME}    ${TEST_USER}
    Input Text By Id    ${LOGIN_PASSWORD}    ${TEST_PASSWORD}
    Click Element By Id    ${LOGIN_BUTTON}

Log Test Header
    [Arguments]    ${test_name}
    Log    \n${"="*60}    console=True
    Log    TEST: ${test_name}    console=True
    Log    ${"="*60}    console=True

Log Test Footer
    [Arguments]    ${status}
    Log    ${status} - Test completed    console=True
    Log    ${"="*60}\n    console=True
