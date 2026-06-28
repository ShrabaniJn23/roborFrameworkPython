"""
API Client Library for Robot Framework
Provides reusable keywords for API testing with comprehensive error handling and logging
"""
import requests
import json
from robot.api.deco import keyword
from robot.libraries.BuiltIn import BuiltIn


class ApiClient:
    """
    Custom library for API testing in Robot Framework.
    Handles HTTP requests (GET, POST, PUT, DELETE, PATCH) with validation and logging.
    """
    
    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    
    def __init__(self):
        """Initialize the API Client with default values"""
        self.base_url = ""
        self.session = requests.Session()
        self.last_response = None
        self.logger = BuiltIn().get_library_instance('BuiltIn')
    
    @keyword
    def set_base_url(self, url):
        """
        Set the base URL for API requests
        
        Args:
            url: Base URL for the API (e.g., https://api.example.com)
        """
        self.base_url = url
        BuiltIn().log(f"Base URL set to: {self.base_url}")
    
    @keyword
    def set_request_headers(self, headers_dict):
        """
        Set default headers for all requests
        
        Args:
            headers_dict: Dictionary of headers to set
        """
        self.session.headers.update(headers_dict)
        BuiltIn().log(f"Headers updated: {headers_dict}")
    
    @keyword
    def set_authorization_header(self, auth_type, token):
        """
        Set authorization header for requests
        
        Args:
            auth_type: Type of authentication (Bearer, Basic, etc.)
            token: Authentication token or credentials
        """
        auth_header = f"{auth_type} {token}"
        self.session.headers.update({'Authorization': auth_header})
        BuiltIn().log("Authorization header set")
    
    @keyword
    def get_request(self, endpoint, params=None):
        """
        Perform GET request
        
        Args:
            endpoint: API endpoint (will be appended to base_url)
            params: Query parameters (optional)
        
        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}"
        try:
            self.last_response = self.session.get(url, params=params)
            BuiltIn().log(f"GET Request: {url}")
            BuiltIn().log(f"Status Code: {self.last_response.status_code}")
            return self.last_response
        except requests.exceptions.RequestException as e:
            BuiltIn().log(f"Request failed: {str(e)}", level="ERROR")
            raise
    
    @keyword
    def post_request(self, endpoint, data=None, json_data=None):
        """
        Perform POST request
        
        Args:
            endpoint: API endpoint
            data: Form data (optional)
            json_data: JSON data (optional)
        
        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}"
        try:
            if json_data:
                self.last_response = self.session.post(url, json=json_data)
            else:
                self.last_response = self.session.post(url, data=data)
            BuiltIn().log(f"POST Request: {url}")
            BuiltIn().log(f"Status Code: {self.last_response.status_code}")
            return self.last_response
        except requests.exceptions.RequestException as e:
            BuiltIn().log(f"Request failed: {str(e)}", level="ERROR")
            raise
    
    @keyword
    def put_request(self, endpoint, json_data=None):
        """
        Perform PUT request
        
        Args:
            endpoint: API endpoint
            json_data: JSON data for update
        
        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}"
        try:
            self.last_response = self.session.put(url, json=json_data)
            BuiltIn().log(f"PUT Request: {url}")
            BuiltIn().log(f"Status Code: {self.last_response.status_code}")
            return self.last_response
        except requests.exceptions.RequestException as e:
            BuiltIn().log(f"Request failed: {str(e)}", level="ERROR")
            raise
    
    @keyword
    def delete_request(self, endpoint):
        """
        Perform DELETE request
        
        Args:
            endpoint: API endpoint
        
        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}"
        try:
            self.last_response = self.session.delete(url)
            BuiltIn().log(f"DELETE Request: {url}")
            BuiltIn().log(f"Status Code: {self.last_response.status_code}")
            return self.last_response
        except requests.exceptions.RequestException as e:
            BuiltIn().log(f"Request failed: {str(e)}", level="ERROR")
            raise
    
    @keyword
    def patch_request(self, endpoint, json_data=None):
        """
        Perform PATCH request
        
        Args:
            endpoint: API endpoint
            json_data: JSON data for partial update
        
        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}"
        try:
            self.last_response = self.session.patch(url, json=json_data)
            BuiltIn().log(f"PATCH Request: {url}")
            BuiltIn().log(f"Status Code: {self.last_response.status_code}")
            return self.last_response
        except requests.exceptions.RequestException as e:
            BuiltIn().log(f"Request failed: {str(e)}", level="ERROR")
            raise
    
    @keyword
    def response_status_should_be(self, expected_status):
        """
        Verify response status code
        
        Args:
            expected_status: Expected HTTP status code
        """
        expected_status = int(expected_status)
        actual_status = self.last_response.status_code
        
        if actual_status != expected_status:
            raise AssertionError(
                f"Expected status {expected_status}, but got {actual_status}"
            )
        BuiltIn().log(f"Status code verification passed: {actual_status}")
    
    @keyword
    def response_body_should_contain(self, text):
        """
        Verify response body contains text
        
        Args:
            text: Text to search for in response body
        """
        if text not in self.last_response.text:
            raise AssertionError(
                f"Response does not contain: {text}\nResponse: {self.last_response.text}"
            )
        BuiltIn().log(f"Response contains: {text}")
    
    @keyword
    def get_response_json(self):
        """
        Get response body as JSON
        
        Returns:
            Parsed JSON response
        """
        try:
            json_response = self.last_response.json()
            BuiltIn().log(f"Response JSON: {json.dumps(json_response, indent=2)}")
            return json_response
        except ValueError as e:
            raise AssertionError(f"Response is not valid JSON: {str(e)}")
    
    @keyword
    def json_response_should_contain_key(self, key):
        """
        Verify JSON response contains key
        
        Args:
            key: Key to search for in JSON response
        """
        json_response = self.get_response_json()
        if key not in json_response:
            raise AssertionError(f"Key '{key}' not found in JSON response")
        BuiltIn().log(f"JSON contains key: {key}")
    
    @keyword
    def get_json_response_value(self, key):
        """
        Extract value from JSON response by key
        
        Args:
            key: Key to extract from JSON response
        
        Returns:
            Value associated with the key
        """
        json_response = self.get_response_json()
        if key not in json_response:
            raise AssertionError(f"Key '{key}' not found in JSON response")
        return json_response[key]
