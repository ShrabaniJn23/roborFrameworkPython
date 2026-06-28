*** Keywords ***
# UI Testing Keywords using UiHelper Library

Setup Browser Session
    [Arguments]    ${url}    ${browser}=chrome
    Open Browser To Url    ${url}    ${browser}
    Log    Browser session opened for URL: ${url}

Teardown Browser Session
    Close All Browsers
    Log    Browser session closed

Login To Application
    [Arguments]    ${username_locator}    ${password_locator}    ${login_button_locator}
    ...    ${username}    ${password}
    Wait And Input Text    ${username_locator}    ${username}
    Wait And Input Text    ${password_locator}    ${password}
    Wait And Click Element    ${login_button_locator}
    Log    Login attempt completed

Verify Element Contains Text
    [Arguments]    ${locator}    ${expected_text}
    ${text}=    Get Element Text    ${locator}
    Should Contain    ${text}    ${expected_text}

Search For Item
    [Arguments]    ${search_input_locator}    ${search_button_locator}    ${search_term}
    Wait And Input Text    ${search_input_locator}    ${search_term}
    Wait And Click Element    ${search_button_locator}
    Log    Search initiated for: ${search_term}

Verify Page Header
    [Arguments]    ${expected_header}    ${header_locator}
    Wait Until Element Is Visible    ${header_locator}
    Verify Element Contains Text    ${header_locator}    ${expected_header}

Navigate To Page Section
    [Arguments]    ${navigation_locator}
    Scroll To Element    ${navigation_locator}
    Wait And Click Element    ${navigation_locator}
    Log    Navigated to section
