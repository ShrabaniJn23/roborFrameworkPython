*** Settings ***
Library    ../libraries/simple_lib.py

*** Test Cases ***
Test Simple Lib
    ${result}=    Hello World
    Log    ${result}
