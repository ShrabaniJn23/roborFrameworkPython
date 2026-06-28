*** Keywords ***
# API Testing Keywords using Custom ApiClient Library

Setup API Testing
    [Arguments]    ${base_url}
    Set Base Url    ${base_url}
    Log    API Testing setup complete with base URL: ${base_url}

Perform Get Request And Verify
    [Arguments]    ${endpoint}    ${expected_status}=200
    Get Request    ${endpoint}
    Response Status Should Be    ${expected_status}
    ${response}=    Get Response Json
    [Return]    ${response}

Perform Post Request And Verify
    [Arguments]    ${endpoint}    ${json_data}    ${expected_status}=201
    Post Request    ${endpoint}    json_data=${json_data}
    Response Status Should Be    ${expected_status}
    ${response}=    Get Response Json
    [Return]    ${response}

Verify Json Key Exists
    [Arguments]    ${key}
    Json Response Should Contain Key    ${key}

Get Json Value By Key
    [Arguments]    ${key}
    ${value}=    Get Json Response Value    ${key}
    [Return]    ${value}

Set Auth Header For Api
    [Arguments]    ${token}    ${auth_type}=Bearer
    Set Authorization Header    ${auth_type}    ${token}
    Log    Authorization header set with ${auth_type} token
