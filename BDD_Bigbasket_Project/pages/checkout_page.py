from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

from locators.checkout_locators import CheckoutLocators


class CheckoutPage(BasePage):

    def __init__(self, driver):

        super().__init__(driver)

    # =====================================================
    # CLICK CHECKOUT BUTTON
    # =====================================================

    def click_checkout(self):

        checkout = self.wait.until(
            EC.element_to_be_clickable(
                CheckoutLocators.CHECKOUT_BUTTON
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            checkout
        )

    # =====================================================
    # VERIFY CHECKOUT PAGE
    # =====================================================

    def is_checkout_page_displayed(self):

        checkout = self.wait.until(
            EC.visibility_of_element_located(
                CheckoutLocators.CHECKOUT_BUTTON
            )
        )

        return checkout.is_displayed()