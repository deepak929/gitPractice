*** Settings ***
Library    mykeywords.py

*** Test Cases ***
Check Double
    ${r}=    Double    4
    Should Be Equal As Numbers    ${r}    8