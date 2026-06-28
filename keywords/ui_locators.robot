*** Variables ***
# Login Page Locators
${LOGIN_USERNAME}      id=user-name
${LOGIN_PASSWORD}      id=password
${LOGIN_BUTTON}        id=login-button
${ERROR_CONTAINER}     xpath=//div[@class='error-container']

# Inventory/Products Page Locators
${INVENTORY_PAGE}      xpath=//span[contains(text(), 'Products')]
${PRODUCT_ITEM}        xpath=//div[@class='inventory_item']
${ADD_CART_BUTTON}     xpath=//button[@name='add-to-cart-sauce-labs-backpack']
${SORT_DROPDOWN}       xpath=//select[@class='product_sort_container']

# Cart Page Locators
${CART_LINK}           xpath=//a[@class='shopping_cart_link']
${CART_ITEM}           xpath=//div[@class='cart_item']
${CART_HEADER}         xpath=//span[contains(text(), 'Your Cart')]
${CHECKOUT_BUTTON}     id=checkout
${REMOVE_BUTTON}       xpath=//button[contains(text(), 'Remove')]
