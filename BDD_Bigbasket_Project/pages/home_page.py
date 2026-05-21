import time

from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

from locators.home_locators import HomeLocators


class HomePage(BasePage):

    def __init__(self, driver):

        super().__init__(driver)

    # =====================================================
    # SAFE CLICK
    # =====================================================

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

    # =====================================================
    # SHOP BY CATEGORY
    # =====================================================

    def click_shop_by_category(self):

        self.safe_click(
            HomeLocators.SHOP_CATEGORY
        )

    # =====================================================
    # BEAUTY & HYGIENE
    # =====================================================

    def click_beauty_hygiene(self):

        self.safe_click(
            HomeLocators.BEAUTY_HYGIENE
        )

    # =====================================================
    # SKIN CARE
    # =====================================================

    def click_skin_care(self):

        self.safe_click(
            HomeLocators.SKIN_CARE
        )

    # =====================================================
    # BODY CARE
    # =====================================================

    def click_body_care(self):

        self.safe_click(
            HomeLocators.BODY_CARE
        )

    # =====================================================
    # BRAND FILTER
    # =====================================================

    def click_brands_filter(self):

        self.safe_click(
            HomeLocators.BRANDS_FILTER
        )

    # =====================================================
    # DOVE CHECKBOX
    # =====================================================

    def select_dove_checkbox(self):

        self.driver.execute_script(
            "window.scrollBy(0,1000);"
        )

        time.sleep(3)

        self.safe_click(
            HomeLocators.DOVE_CHECKBOX
        )

    # =====================================================
    # ADD PRODUCT
    # =====================================================

    def click_add_button(self):

        self.safe_click(
            HomeLocators.ADD_BUTTON
        )

    # =====================================================
    # OPEN BASKET
    # =====================================================

    def click_basket(self):

        self.safe_click(
            HomeLocators.BASKET_BUTTON
        )

    # =====================================================
    # INCREMENT QUANTITY
    # =====================================================

    def click_increment(self):

        self.safe_click(
            HomeLocators.INCREMENT_BUTTON
        )

    # =====================================================
    # CHECKOUT
    # =====================================================

    def click_checkout(self):

        self.safe_click(
            HomeLocators.CHECKOUT_BUTTON
        )

    # =====================================================
    # VALIDATIONS
    # =====================================================


    def is_product_added(self):

        basket = self.wait.until(
            EC.visibility_of_element_located(
                HomeLocators.BASKET_BUTTON
            )
        )

        return basket.is_displayed()

    def is_checkout_page_displayed(self):
        return (
                "checkout"
                in self.driver.current_url.lower()
        )