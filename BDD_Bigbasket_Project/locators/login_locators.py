from selenium.webdriver.common.by import By


class LoginLocators:

    LOGIN_BUTTON = (
        By.XPATH,
        "//button[contains(.,'Login')]"
    )

    MOBILE_INPUT = (
        By.XPATH,
        "//input[contains(@placeholder,'Phone')]"
    )

    CONTINUE_BUTTON = (
        By.XPATH,
        "//button[contains(.,'Continue')]"
    )

    OTP_TEXT = (
        By.XPATH,
        "//h2[contains(text(),'OTP')]"
    )

    VERIFY_BUTTON = (
        By.XPATH,
        "//button[contains(.,'Verify')]"
    )

    ACCOUNT_TEXT = (
        By.XPATH,
        "//span[contains(text(),'Account') or contains(text(),'Profile')]"
    )