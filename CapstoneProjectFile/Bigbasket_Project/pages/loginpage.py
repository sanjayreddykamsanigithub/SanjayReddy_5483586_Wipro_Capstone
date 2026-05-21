from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from pages.basepage import BasePage


class LoginPage(BasePage):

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

    def __init__(self, driver):
        super().__init__(driver)

    def open_bigbasket(self):
        self.open_url("https://www.bigbasket.com/")

    def click_login(self):

        element = self.wait.until(
            EC.presence_of_element_located(
                self.LOGIN_BUTTON
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            element
        )

    def enter_mobile_email(self, value):

        element = self.wait.until(
            EC.visibility_of_element_located(
                self.MOBILE_INPUT
            )
        )

        element.clear()
        element.send_keys(value)

    def click_continue(self):

        element = self.wait.until(
            EC.presence_of_element_located(
                self.CONTINUE_BUTTON
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            element
        )

    def verify_otp_page(self):
        return self.is_displayed(self.OTP_TEXT)

    def click_verify_continue(self):

        element = self.wait.until(
            EC.presence_of_element_located(
                self.VERIFY_BUTTON
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            element
        )

    def is_continue_button_disabled(self):

        button = self.wait.until(
            EC.visibility_of_element_located(
                self.CONTINUE_BUTTON
            )
        )

        return not button.is_enabled()

    def verify_login_success(self):
        return "bigbasket" in self.driver.current_url.lower()

    def is_user_not_logged_in(self):

        try:

            self.driver.find_element(
                By.XPATH,
                "//span[contains(text(),'Account') or contains(text(),'Profile')]"
            )

            return False

        except:

            return True