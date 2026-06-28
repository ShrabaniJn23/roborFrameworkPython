*** Settings ***
# Smoke Test Suite
# Quick sanity tests for both UI and API

Library    Collections
Library    String
Library    ../libraries/api_client.py
Library    ../libraries/ui_helper.py
Library    SeleniumLibrary    timeout=10

Suite Setup    Setup Tests
Suite Teardown    Teardown Tests

*** Variables ***
${API_BASE_URL}    https://jsonplaceholder.typicode.com
${APP_URL}         https://www.saucedemo.com
${BROWSER}         chrome

*** Test Cases ***

Smoke Test - API Health Check
    [Documentation]    Verify API is accessible and responding
    [Tags]    smoke    api
    
    Log Test Header    Smoke Test - API Health Check
    Set Base Url    ${API_BASE_URL}
    Get Request    /posts/1
    Response Status Should Be    200
    ${response}=    Get Response Json
    Should Not Be Empty    ${response}
    Log    API is healthy and responding    console=True
    Log Test Footer    PASS

Smoke Test - Application Load
    [Documentation]    Verify application loads successfully
    [Tags]    smoke    ui
    
    Log Test Header    Smoke Test - Application Load
    Open Browser To Url    ${APP_URL}    ${BROWSER}
    Sleep    2s
    ${current_url}=    Get Current Url
    Should Contain    ${current_url}    saucedemo.com
    Close All Browsers
    Log    Application loaded successfully    console=True
    Log Test Footer    PASS

*** Keywords ***

Setup Tests
    Log    Smoke Test Suite Setup    console=True

Teardown Tests
    Log    Smoke Test Suite Teardown    console=True

Log Test Header
    [Arguments]    ${test_name}
    Log    \n${"="*60}    console=True
    Log    TEST: ${test_name}    console=True
    Log    ${"="*60}    console=True

Log Test Footer
    [Arguments]    ${status}
    Log    ${status} - Test completed    console=True
    Log    ${"="*60}\n    console=True
