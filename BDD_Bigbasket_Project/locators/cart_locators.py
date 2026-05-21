from selenium.webdriver.common.by import By


class CartLocators:

    BASKET_BUTTON = (
        By.XPATH,
        "//span[contains(.,'Item')]"
    )

    INCREMENT_BUTTON = (
        By.XPATH,
        "//button[contains(@id,'increment')]"
    )

    PRODUCT_ADDED_TEXT = (
        By.XPATH,
        "//span[contains(.,'Item')]"
    )