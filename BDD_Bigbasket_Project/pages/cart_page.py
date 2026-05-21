from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

from locators.cart_locators import CartLocators


class CartPage(BasePage):

    def __init__(self, driver):

        super().__init__(driver)

    # =====================================================
    # OPEN BASKET
    # =====================================================

    def click_basket(self):

        basket = self.wait.until(
            EC.element_to_be_clickable(
                CartLocators.BASKET_BUTTON
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            basket
        )

    # =====================================================
    # INCREMENT PRODUCT QUANTITY
    # =====================================================

    def click_increment(self):

        increment = self.wait.until(
            EC.element_to_be_clickable(
                CartLocators.INCREMENT_BUTTON
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            increment
        )

    # =====================================================
    # VERIFY PRODUCT ADDED
    # =====================================================

    def is_product_added(self):

        product = self.wait.until(
            EC.visibility_of_element_located(
                CartLocators.PRODUCT_ADDED_TEXT
            )
        )

        return product.is_displayed()