"""
Configuration module for test framework
Handles environment variables and test configuration
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class TestConfig:
    """Configuration class for test environment"""
    
    # API Configuration
    API_BASE_URL = os.getenv('API_BASE_URL', 'https://jsonplaceholder.typicode.com')
    API_TIMEOUT = int(os.getenv('API_TIMEOUT', '10'))
    
    # UI Configuration
    BROWSER_TYPE = os.getenv('BROWSER_TYPE', 'chrome')
    HEADLESS_MODE = os.getenv('HEADLESS_MODE', 'False').lower() == 'true'
    UI_TIMEOUT = int(os.getenv('UI_TIMEOUT', '10'))
    
    # Application URLs
    APP_URL = os.getenv('APP_URL', 'https://www.saucedemo.com')
    
    # Test Data Configuration
    TEST_DATA_PATH = os.getenv('TEST_DATA_PATH', './data')
    
    # Report Configuration
    REPORT_PATH = os.getenv('REPORT_PATH', './reports')
    
    # Credentials (load from environment for security)
    # SauceDemo default credentials
    TEST_USERNAME = os.getenv('TEST_USERNAME', 'standard_user')
    TEST_PASSWORD = os.getenv('TEST_PASSWORD', 'secret_sauce')
    API_TOKEN = os.getenv('API_TOKEN', '')
    
    @staticmethod
    def get_config():
        """Return configuration dictionary"""
        return {
            'api_base_url': TestConfig.API_BASE_URL,
            'api_timeout': TestConfig.API_TIMEOUT,
            'browser_type': TestConfig.BROWSER_TYPE,
            'headless_mode': TestConfig.HEADLESS_MODE,
            'ui_timeout': TestConfig.UI_TIMEOUT,
            'app_url': TestConfig.APP_URL,
            'test_data_path': TestConfig.TEST_DATA_PATH,
            'report_path': TestConfig.REPORT_PATH,
        }
