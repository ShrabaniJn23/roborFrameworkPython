*** Settings ***
# UI Test Suite - Example Web Application Tests
# Tests web UI using SeleniumLibrary through custom UiHelper
# Data-driven tests using Excel file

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
${EXCEL_FILE}    testdata.xlsx
${SHEET_NAME}    TestData

*** Test Cases ***

Login Tests From Excel
    [Documentation]    Parameterized login test using data from testdata.xlsx
    [Tags]    ui    login    smoke    data-driven
    
    Log Test Header    Login Tests From Excel
    
    # Read test data from Excel file
    ${test_data}=    Read Excel Test Data    ${EXCEL_FILE}    ${SHEET_NAME}
    
    # Log how many test cases we have
    ${row_count}=    Get Length    ${test_data}
    Log    Running ${row_count} test cases from Excel file    console=True
    
    # Loop through each row of test data
    FOR    ${index}    ${row}    IN ENUMERATE    @{test_data}
        Log Test Header    Excel Test Case ${index + 1}: ${row}[username]
        
        # Refresh page before each test
        Go To    ${APP_URL}
        Sleep    1s
        
        # Get test data from Excel row
        ${username}=    Set Variable    ${row}[username]
        ${password}=    Set Variable    ${row}[password]
        ${expected_result}=    Set Variable    ${row}[expected_result]
        
        # Perform login
        Input Text By Id    ${LOGIN_USERNAME}    ${username}
        Input Text By Id    ${LOGIN_PASSWORD}    ${password}
        Click Element By Id    ${LOGIN_BUTTON}
        Sleep    2s
        
        # Verify result based on expected_result column
        ${result_status}=    Run Keyword And Return Status    Page Should Contain    Products
        
        IF    "${expected_result}" == "Success"
            Should Be True    ${result_status}    Login should succeed for ${username}
            Log    ✓ Login successful for ${username}    console=True
        ELSE IF    "${expected_result}" == "Failure"
            Should Not Be True    ${result_status}    Login should fail for ${username}
            Element Should Be Visible    ${ERROR_CONTAINER}
            Log    ✓ Login correctly failed for ${username}    console=True
        END
        
        Log Test Footer    PASS
    END



*** Keywords ***

Setup Test Environment
    [Documentation]    Load configuration and open test application
    # Load configuration values once and make them available to all tests
    ${app_url}=    Get App Url
    ${browser}=    Get Browser Type
    ${username}=    Get Test Username
    ${password}=    Get Test Password
    
    # Set as suite variables so tests can use them directly
    Set Suite Variable    ${APP_URL}    ${app_url}
    Set Suite Variable    ${BROWSER}    ${browser}
    Set Suite Variable    ${TEST_USER}    ${username}
    Set Suite Variable    ${TEST_PASSWORD}    ${password}
    
    # Open browser
    Open Browser To Url    ${APP_URL}    ${BROWSER}
    Log    Test application opened at ${APP_URL}    console=True

Open Test Application
    [Documentation]    Open browser and navigate to application
    ${app_url}=    Get App Url
    ${browser}=    Get Browser Type
    Open Browser To Url    ${app_url}    ${browser}
    Log    Test application opened at ${app_url}    console=True

Login With Config Credentials
    [Documentation]    Login using credentials from config file (loaded in suite setup)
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
