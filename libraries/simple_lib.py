"""Simple test library"""
from robot.api.deco import keyword


class SimpleLib:
    """Simple library to test @keyword decorator"""
    
    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    
    def __init__(self):
        pass
    
    @keyword("Hello World")
    def hello_world(self):
        """Simple hello world keyword"""
        return "Hello World"
