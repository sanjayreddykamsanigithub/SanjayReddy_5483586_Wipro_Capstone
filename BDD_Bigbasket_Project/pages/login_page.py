from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

from locators.login_locators import LoginLocators


class LoginPage(BasePage):

    def __init__(self, driver):

        super().__init__(driver)

    # =====================================================
    # CLICK LOGIN BUTTON
    # =====================================================

    def click_login(self):

        element = self.wait.until(
            EC.presence_of_element_located(
                LoginLocators.LOGIN_BUTTON
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            element
        )

    # =====================================================
    # ENTER MOBILE NUMBER
    # =====================================================

    def enter_mobile_email(self, value):

        element = self.wait.until(
            EC.visibility_of_element_located(
                LoginLocators.MOBILE_INPUT
            )
        )

        element.clear()

        element.send_keys(value)

    # =====================================================
    # CLICK CONTINUE BUTTON
    # =====================================================

    def click_continue(self):

        element = self.wait.until(
            EC.presence_of_element_located(
                LoginLocators.CONTINUE_BUTTON
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            element
        )

    # =====================================================
    # VERIFY OTP PAGE
    # =====================================================

    def verify_otp_page(self):

        return self.is_displayed(
            LoginLocators.OTP_TEXT
        )

    # =====================================================
    # CLICK VERIFY BUTTON
    # =====================================================

    def click_verify_continue(self):

        element = self.wait.until(
            EC.presence_of_element_located(
                LoginLocators.VERIFY_BUTTON
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            element
        )

    # =====================================================
    # CHECK CONTINUE BUTTON DISABLED
    # =====================================================

    def is_continue_button_disabled(self):

        button = self.wait.until(
            EC.visibility_of_element_located(
                LoginLocators.CONTINUE_BUTTON
            )
        )

        return not button.is_enabled()

    # =====================================================
    # VERIFY LOGIN SUCCESS
    # =====================================================

    def verify_login_success(self):

        return (
            "bigbasket"
            in self.driver.current_url.lower()
        )

    # =====================================================
    # VERIFY INVALID LOGIN
    # =====================================================

    def is_user_not_logged_in(self):

        try:

            self.driver.find_element(
                By.XPATH,
                "//span[contains(text(),'Account') or contains(text(),'Profile')]"
            )

            return False

        except:

            return True