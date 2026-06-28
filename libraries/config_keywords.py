"""
Configuration Keywords Library for Robot Framework
Exposes config values as Robot keywords without hardcoding in test files
"""
import sys
import os
from robot.api.deco import keyword

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from configs.config import TestConfig


class ConfigKeywords:
    """Expose configuration values as Robot keywords"""
    
    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    
    def __init__(self):
        """Initialize library"""
        pass
    
    @keyword
    def get_app_url(self):
        """Get application URL from config"""
        return TestConfig.APP_URL
    
    @keyword
    def get_browser_type(self):
        """Get browser type from config"""
        return TestConfig.BROWSER_TYPE
    
    @keyword
    def get_test_username(self):
        """Get test username from config"""
        return TestConfig.TEST_USERNAME
    
    @keyword
    def get_test_password(self):
        """Get test password from config"""
        return TestConfig.TEST_PASSWORD
    
    @keyword
    def get_ui_timeout(self):
        """Get UI timeout from config"""
        return TestConfig.UI_TIMEOUT
