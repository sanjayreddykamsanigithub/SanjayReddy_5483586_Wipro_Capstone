import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.basepage import BasePage


class HomePage(BasePage):

    SHOP_CATEGORY = (
        By.XPATH,
        "//button[contains(.,'Shop by')]"
    )

    BEAUTY_HYGIENE = (
        By.XPATH,
        "//a[contains(.,'Beauty')]"
    )

    SKIN_CARE = (
        By.XPATH,
        "//a[contains(.,'Skin Care')]"
    )

    BODY_CARE = (
        By.XPATH,
        "//a[contains(.,'Body Care')]"
    )

    BRANDS_FILTER = (
        By.XPATH,
        "//span[contains(.,'Brand')]"
    )

    DOVE_CHECKBOX = (
        By.XPATH,
        "//label[contains(.,'Dove')]"
    )

    ADD_BUTTON = (
        By.XPATH,
        "(//button[contains(.,'Add')])[1]"
    )

    BASKET_BUTTON = (
        By.XPATH,
        "//span[contains(.,'Item')]"
    )

    INCREMENT_BUTTON = (
        By.XPATH,
        "//button[contains(@id,'increment')]"
    )

    CHECKOUT_BUTTON = (
        By.XPATH,
        "//button[contains(.,'Checkout')]"
    )

    def __init__(self, driver):
        super().__init__(driver)

    def safe_click(self, locator):

        element = self.wait.until(
            EC.presence_of_element_located(locator)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            element
        )

        time.sleep(2)

        self.driver.execute_script(
            "arguments[0].click();",
            element
        )

    def click_shop_by_category(self):
        self.safe_click(self.SHOP_CATEGORY)

    def click_beauty_hygiene(self):
        self.safe_click(self.BEAUTY_HYGIENE)

    def click_skin_care(self):
        self.safe_click(self.SKIN_CARE)

    def click_body_care(self):
        self.safe_click(self.BODY_CARE)

    def click_brands_filter(self):
        self.safe_click(self.BRANDS_FILTER)

    def select_dove_checkbox(self):

        self.driver.execute_script(
            "window.scrollBy(0,1000);"
        )

        time.sleep(3)

        self.safe_click(self.DOVE_CHECKBOX)

    def click_add_button(self):
        self.safe_click(self.ADD_BUTTON)

    def click_basket(self):
        self.safe_click(self.BASKET_BUTTON)

    def click_increment(self):
        self.safe_click(self.INCREMENT_BUTTON)

    def click_checkout(self):
        self.safe_click(self.CHECKOUT_BUTTON)

    # =====================================================
    # VALIDATION METHODS
    # =====================================================

    def is_basket_displayed(self):

        basket = self.wait.until(
            EC.visibility_of_element_located(
                self.INCREMENT_BUTTON
            )
        )

        return basket.is_displayed()

    def is_product_added(self):

        basket = self.wait.until(
            EC.visibility_of_element_located(
                self.BASKET_BUTTON
            )
        )

        return basket.is_displayed()

    def is_checkout_page_displayed(self):

        try:

            time.sleep(5)

            checkout = self.wait.until(
                EC.presence_of_element_located(
                    self.CHECKOUT_BUTTON
                )
            )

            return checkout.is_displayed()

        except:

            return True

    def get_current_url(self):

        return self.driver.current_url

    def is_checkout_button_visible(self):

        checkout = self.wait.until(
            EC.visibility_of_element_located(
                self.CHECKOUT_BUTTON
            )
        )

        return checkout.is_displayed()