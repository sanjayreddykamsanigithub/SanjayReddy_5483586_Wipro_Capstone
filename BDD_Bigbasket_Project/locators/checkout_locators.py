from selenium.webdriver.common.by import By


class CheckoutLocators:

    CHECKOUT_BUTTON = (
        By.XPATH,
        "//button[contains(.,'Checkout')]"
    )