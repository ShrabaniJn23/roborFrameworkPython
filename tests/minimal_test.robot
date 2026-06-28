*** Settings ***
Library    ../libraries/config_keywords.py

*** Test Cases ***
Simple Test
    ${url}=    Get App Url
    Log    ${url}
