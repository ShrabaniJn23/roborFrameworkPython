*** Settings ***
# API Test Suite - JSONPlaceholder Example
# Tests REST API endpoints using custom ApiClient library

Library    Collections
Library    String
Library    ../libraries/api_client.py
Library    ../configs/config.py

Suite Setup    Setup API Tests
Suite Teardown    Log    API Test Suite completed

*** Variables ***
${BASE_URL}    https://jsonplaceholder.typicode.com
${USER_ID}     1
${NEW_POST_ID}    0

*** Test Cases ***

Test Get All Posts
    [Documentation]    Verify retrieving all posts from API
    [Tags]    api    get    smoke
    
    Log Test Header    Test Get All Posts
    Get Request    /posts
    Response Status Should Be    200
    ${response}=    Get Response Json
    Should Not Be Empty    ${response}    Response should contain posts
    Log    Successfully retrieved posts    console=True
    Log Test Footer    PASS

Test Get Specific User
    [Documentation]    Verify retrieving specific user by ID
    [Tags]    api    get    smoke
    
    Log Test Header    Test Get Specific User
    Get Request    /users/${USER_ID}
    Response Status Should Be    200
    ${response}=    Get Response Json
    Json Response Should Contain Key    name
    Json Response Should Contain Key    email
    ${user_name}=    Get Json Response Value    name
    Log    Retrieved user: ${user_name}    console=True
    Log Test Footer    PASS

Test Create New Post
    [Documentation]    Verify creating a new post
    [Tags]    api    post    smoke
    
    Log Test Header    Test Create New Post
    ${post_data}=    Create Dictionary
    ...    title=Test Post
    ...    body=This is a test post
    ...    userId=${USER_ID}
    
    Post Request    /posts    json_data=${post_data}
    Response Status Should Be    201
    ${response}=    Get Response Json
    Json Response Should Contain Key    id
    ${post_id}=    Get Json Response Value    id
    Set Global Variable    ${NEW_POST_ID}    ${post_id}
    Log    New post created with ID: ${post_id}    console=True
    Log Test Footer    PASS

Test Update Post
    [Documentation]    Verify updating an existing post
    [Tags]    api    put    smoke
    
    Log Test Header    Test Update Post
    ${update_data}=    Create Dictionary
    ...    title=Updated Test Post
    ...    body=This is updated test post
    ...    userId=${USER_ID}
    
    Put Request    /posts/1    json_data=${update_data}
    Response Status Should Be    200
    ${response}=    Get Response Json
    ${title}=    Get Json Response Value    title
    Should Be Equal    ${title}    Updated Test Post    Title should be updated
    Log    Post updated successfully    console=True
    Log Test Footer    PASS

Test Delete Post
    [Documentation]    Verify deleting a post
    [Tags]    api    delete    smoke
    
    Log Test Header    Test Delete Post
    Delete Request    /posts/1
    Response Status Should Be    200
    Log    Post deleted successfully    console=True
    Log Test Footer    PASS

Test Patch Post
    [Documentation]    Verify partial update of post
    [Tags]    api    patch    smoke
    
    Log Test Header    Test Patch Post
    ${patch_data}=    Create Dictionary    title=Patched Title
    
    Patch Request    /posts/1    json_data=${patch_data}
    Response Status Should Be    200
    ${response}=    Get Response Json
    ${title}=    Get Json Response Value    title
    Should Be Equal    ${title}    Patched Title
    Log    Post patched successfully    console=True
    Log Test Footer    PASS

Test Get Request With Query Parameters
    [Documentation]    Verify GET request with query parameters
    [Tags]    api    get
    
    Log Test Header    Test Get Request With Query Parameters
    ${params}=    Create Dictionary    userId=1
    Get Request    /posts    params=${params}
    Response Status Should Be    200
    ${response}=    Get Response Json
    Should Not Be Empty    ${response}    Response should contain filtered posts
    Log    Retrieved filtered posts    console=True
    Log Test Footer    PASS

Test Response Validation
    [Documentation]    Verify response body validation
    [Tags]    api    validation
    
    Log Test Header    Test Response Validation
    Get Request    /users/1
    Response Status Should Be    200
    Response Body Should Contain    Bret
    Log    Response validation passed    console=True
    Log Test Footer    PASS

*** Keywords ***

Setup API Tests
    [Documentation]    Setup for all API tests
    Set Base Url    ${BASE_URL}
    Log    API Test Suite setup complete
    Log    Base URL: ${BASE_URL}    console=True

Log Test Header
    [Arguments]    ${test_name}
    Log    \n${"="*60}    console=True
    Log    TEST: ${test_name}    console=True
    Log    ${"="*60}    console=True

Log Test Footer
    [Arguments]    ${status}
    Log    ${status} - Test completed    console=True
    Log    ${"="*60}\n    console=True
