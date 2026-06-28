*** Keywords ***
# Common Keywords Library for UI API Test Framework
# Contains reusable keywords for both UI and API testing

Log Test Header
    [Arguments]    ${test_name}
    Log    \n${"="*60}    console=True
    Log    TEST: ${test_name}    console=True
    Log    ${"="*60}    console=True

Log Test Footer
    [Arguments]    ${status}
    Log    ${status} - Test completed    console=True
    Log    ${"="*60}    console=True

Verify Response Success
    [Arguments]    ${response}    ${expected_status}=200
    ${status}=    Evaluate    ${response}.status_code
    Should Be Equal    ${status}    ${expected_status}    Response status should be ${expected_status}

Wait And Click Element
    [Arguments]    ${locator}    ${timeout}=10
    Wait Until Element Is Visible    ${locator}    ${timeout}
    Click Element    ${locator}

Wait And Input Text
    [Arguments]    ${locator}    ${text}    ${timeout}=10
    Wait Until Element Is Visible    ${locator}    ${timeout}
    Input Text    ${locator}    ${text}

Fill Form Field
    [Arguments]    ${field_locator}    ${value}
    Wait And Input Text    ${field_locator}    ${value}

Scroll To Element
    [Arguments]    ${locator}
    Scroll Element Into View    ${locator}

Take Screenshot With Timestamp
    [Arguments]    ${test_name}
    ${timestamp}=    Get Current Date    result_format=%Y%m%d_%H%M%S
    Capture Page Screenshot    ${test_name}_${timestamp}.png
