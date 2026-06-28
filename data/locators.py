# Test Locators for UI Tests
# Centralized locator repository

UI_LOCATORS = {
    "login_page": {
        "username_input": "id=user-name",
        "password_input": "id=password",
        "login_button": "id=login-button",
        "error_container": "xpath=//div[@class='error-container']"
    },
    "inventory_page": {
        "products_header": "xpath=//span[contains(text(), 'Products')]",
        "product_item": "xpath=//div[@class='inventory_item']",
        "add_to_cart_backpack": "xpath=//button[@name='add-to-cart-sauce-labs-backpack']",
        "sort_dropdown": "xpath=//select[@class='product_sort_container']"
    },
    "cart_page": {
        "cart_link": "xpath=//a[@class='shopping_cart_link']",
        "cart_item": "xpath=//div[@class='cart_item']",
        "your_cart_header": "xpath=//span[contains(text(), 'Your Cart')]",
        "checkout_button": "id=checkout",
        "remove_button": "xpath=//button[contains(text(), 'Remove')]"
    },
    "common": {
        "loading_spinner": "id=react-burger-menu-btn",
        "success_message": "xpath=//div[@class='success-alert']",
        "error_alert": "xpath=//div[@class='error-alert']"
    }
}
