"""
UI Helper Library for Robot Framework
Provides reusable keywords for UI testing with Selenium WebDriver
"""
from robot.api.deco import keyword
from robot.libraries.BuiltIn import BuiltIn
from SeleniumLibrary import SeleniumLibrary
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class UiHelper:
    """
    Custom library for UI testing in Robot Framework.
    Extends SeleniumLibrary with high-level keywords for web automation.
    """
    
    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    
    def __init__(self):
        """Initialize UI Helper with SeleniumLibrary"""
        self.sl = SeleniumLibrary(timeout=10)
        self.builtin = BuiltIn()
    
    @keyword
    def open_browser_to_url(self, url, browser='chrome'):
        """
        Open browser and navigate to URL
        
        Args:
            url: URL to navigate to
            browser: Browser type (chrome, firefox, edge, etc.)
        """
        self.sl.open_browser(url, browser)
        self.builtin.log(f"Browser opened and navigated to {url}")
    
    @keyword
    def close_all_browsers(self):
        """Close all open browser instances"""
        self.sl.close_all_browsers()
        self.builtin.log("All browsers closed")
    
    @keyword
    def click_element_by_xpath(self, xpath):
        """
        Click element by XPath
        
        Args:
            xpath: XPath locator of element to click
        """
        self.sl.click_element(f"xpath={xpath}")
        self.builtin.log(f"Clicked element: {xpath}")
    
    @keyword
    def click_element_by_id(self, element_id):
        """
        Click element by ID
        
        Args:
            element_id: ID of element to click
        """
        self.sl.click_element(f"id={element_id}")
        self.builtin.log(f"Clicked element with ID: {element_id}")
    
    @keyword
    def click_element_by_css(self, css_selector):
        """
        Click element by CSS selector
        
        Args:
            css_selector: CSS selector of element to click
        """
        self.sl.click_element(f"css={css_selector}")
        self.builtin.log(f"Clicked element: {css_selector}")
    
    @keyword
    def input_text_by_xpath(self, xpath, text):
        """
        Input text in element by XPath
        
        Args:
            xpath: XPath locator of input element
            text: Text to input
        """
        self.sl.input_text(f"xpath={xpath}", text)
        self.builtin.log(f"Inputted text '{text}' to element: {xpath}")
    
    @keyword
    def input_text_by_id(self, element_id, text):
        """
        Input text in element by ID
        
        Args:
            element_id: ID of input element
            text: Text to input
        """
        self.sl.input_text(f"id={element_id}", text)
        self.builtin.log(f"Inputted text '{text}' to element with ID: {element_id}")
    
    @keyword
    def clear_input_field(self, locator):
        """
        Clear input field
        
        Args:
            locator: Locator of input element
        """
        self.sl.clear_element_text(locator)
        self.builtin.log(f"Cleared input field: {locator}")
    
    @keyword
    def get_element_text(self, locator):
        """
        Get text from element
        
        Args:
            locator: Locator of element
        
        Returns:
            Text content of element
        """
        text = self.sl.get_text(locator)
        self.builtin.log(f"Retrieved text: {text}")
        return text
    
    @keyword
    def element_should_be_visible(self, locator):
        """
        Verify element is visible
        
        Args:
            locator: Locator of element
        """
        self.sl.element_should_be_visible(locator)
        self.builtin.log(f"Element is visible: {locator}")
    
    @keyword
    def element_should_not_be_visible(self, locator):
        """
        Verify element is not visible
        
        Args:
            locator: Locator of element
        """
        self.sl.element_should_not_be_visible(locator)
        self.builtin.log(f"Element is not visible: {locator}")
    
    @keyword
    def element_should_exist(self, locator):
        """
        Verify element exists in DOM
        
        Args:
            locator: Locator of element
        """
        self.sl.element_should_be_visible(locator)
        self.builtin.log(f"Element exists: {locator}")
    
    @keyword
    def wait_until_element_is_visible(self, locator, timeout=10):
        """
        Wait for element to be visible
        
        Args:
            locator: Locator of element
            timeout: Wait timeout in seconds
        """
        self.sl.wait_until_element_is_visible(locator, timeout)
        self.builtin.log(f"Element became visible within {timeout}s: {locator}")
    
    @keyword
    def wait_until_element_is_enabled(self, locator, timeout=10):
        """
        Wait for element to be enabled
        
        Args:
            locator: Locator of element
            timeout: Wait timeout in seconds
        """
        self.sl.wait_until_element_is_enabled(locator, timeout)
        self.builtin.log(f"Element became enabled within {timeout}s: {locator}")
    
    @keyword
    def select_from_list_by_value(self, locator, value):
        """
        Select option from dropdown by value
        
        Args:
            locator: Locator of select element
            value: Value of option to select
        """
        self.sl.select_from_list_by_value(locator, value)
        self.builtin.log(f"Selected value '{value}' from dropdown: {locator}")
    
    @keyword
    def select_from_list_by_label(self, locator, label):
        """
        Select option from dropdown by label text
        
        Args:
            locator: Locator of select element
            label: Label text of option to select
        """
        self.sl.select_from_list_by_label(locator, label)
        self.builtin.log(f"Selected label '{label}' from dropdown: {locator}")
    
    @keyword
    def page_should_contain_text(self, text):
        """
        Verify page contains text
        
        Args:
            text: Text to search for on page
        """
        self.sl.page_should_contain(text)
        self.builtin.log(f"Page contains text: {text}")
    
    @keyword
    def page_should_not_contain_text(self, text):
        """
        Verify page does not contain text
        
        Args:
            text: Text to search for on page
        """
        self.sl.page_should_not_contain(text)
        self.builtin.log(f"Page does not contain text: {text}")
    
    @keyword
    def press_key(self, locator, key):
        """
        Press key on element
        
        Args:
            locator: Locator of element
            key: Key to press (e.g., ENTER, TAB, ESCAPE)
        """
        self.sl.press_key(locator, key)
        self.builtin.log(f"Pressed key '{key}' on element: {locator}")
    
    @keyword
    def get_page_title(self):
        """
        Get current page title
        
        Returns:
            Page title
        """
        title = self.sl.get_title()
        self.builtin.log(f"Page title: {title}")
        return title
    
    @keyword
    def page_title_should_be(self, expected_title):
        """
        Verify page title
        
        Args:
            expected_title: Expected page title
        """
        self.sl.title_should_be(expected_title)
        self.builtin.log(f"Page title matches: {expected_title}")
    
    @keyword
    def get_current_url(self):
        """
        Get current page URL
        
        Returns:
            Current URL
        """
        url = self.sl.get_location()
        self.builtin.log(f"Current URL: {url}")
        return url
    
    @keyword
    def screenshot(self, filename):
        """
        Take screenshot of current page
        
        Args:
            filename: Filename for screenshot
        """
        self.sl.capture_page_screenshot(filename)
        self.builtin.log(f"Screenshot saved: {filename}")
