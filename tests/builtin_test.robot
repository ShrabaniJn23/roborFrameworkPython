*** Settings ***
Library    Collections

*** Test Cases ***
Test Collections
    ${list}=    Create List    1    2    3
    Length Should Be    ${list}    3
