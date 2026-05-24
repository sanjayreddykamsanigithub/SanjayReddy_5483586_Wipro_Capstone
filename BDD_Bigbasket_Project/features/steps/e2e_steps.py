from behave import given, when, then

from pages.login_page import LoginPage
from pages.home_page import HomePage

from utils.csv_reader import CSVReader
from utils.logger import LogGen
from utils.screenshot_util import ScreenshotUtil

import time


logger = LogGen.loggen()

data = CSVReader.get_test_data(
    "test_data.csv"
)


# =========================================================
# LOGIN FLOW
# =========================================================

@given("User launches BigBasket website")
def launch_website(context):

    logger.info(
        "Opening BigBasket Website"
    )

    assert "bigbasket" in (
        context.driver.current_url.lower()
    ), "BigBasket Website Not Opened"


@when("User clicks login button")
def click_login(context):

    context.login = LoginPage(
        context.driver
    )

    logger.info(
        "Clicking Login Button"
    )

    context.login.click_login()

    time.sleep(3)

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "login_popup"
    )


@when("User enters valid mobile number")
def enter_mobile(context):

    logger.info(
        "Entering Mobile Number"
    )

    context.login.enter_mobile_email(
        data[0]["mobile_number"]
    )

    time.sleep(3)

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "mobile_number_entered"
    )


@when("User clicks continue button")
def click_continue(context):

    logger.info(
        "Clicking Continue Button"
    )

    context.login.click_continue()

    time.sleep(3)

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "continue_clicked"
    )


@when("User enters OTP manually")
def enter_otp(context):

    logger.info(
        "Enter OTP Manually"
    )

    logger.info(
        "Waiting For OTP"
    )

    time.sleep(20)


@when("User clicks verify button")
def click_verify(context):

    logger.info(
        "Clicking Verify Button"
    )

    context.login.click_verify_continue()

    time.sleep(10)

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "verify_clicked"
    )


@then("User should login successfully")
def verify_login(context):

    assert context.login.verify_login_success(), \
        "Login Failed"

    logger.info(
        "Login Successful"
    )

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "login_success"
    )


@given("User logged into BigBasket")
def login_bigbasket(context):

    context.execute_steps(
        '''
        Given User launches BigBasket website
        When User clicks login button
        And User enters valid mobile number
        And User clicks continue button
        And User enters OTP manually
        And User clicks verify button
        Then User should login successfully
        '''
    )


# =========================================================
# PRODUCT FLOW
# =========================================================

@when("User opens Shop By Category")
def open_shop_by_category(context):

    context.home = HomePage(
        context.driver
    )

    logger.info(
        "Opening Shop By Category"
    )

    context.home.click_shop_by_category()

    time.sleep(5)

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "shop_by_category_opened"
    )


@when("User selects Beauty And Hygiene")
def select_beauty_hygiene(context):

    logger.info(
        "Selecting Beauty And Hygiene"
    )

    context.home.click_beauty_hygiene()

    time.sleep(5)

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "beauty_hygiene_selected"
    )


@when("User selects Skin Care")
def select_skin_care(context):

    logger.info(
        "Selecting Skin Care"
    )

    context.home.click_skin_care()

    time.sleep(5)

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "skin_care_selected"
    )


@when("User selects Body Care")
def select_body_care(context):

    logger.info(
        "Selecting Body Care"
    )

    context.home.click_body_care()

    time.sleep(8)

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "body_care_products"
    )


@when("User opens Brand Filter")
def open_brand_filter(context):

    logger.info(
        "Opening Brand Filter"
    )

    context.home.click_brands_filter()

    time.sleep(5)

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "brand_filter_opened"
    )


@when("User selects Dove checkbox")
def select_dove_checkbox(context):

    logger.info(
        "Selecting Dove Checkbox"
    )

    context.home.select_dove_checkbox()

    time.sleep(5)

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "dove_filter_applied"
    )


@when("User adds product to basket")
def add_product_to_basket(context):

    logger.info(
        "Adding Product To Basket"
    )

    context.home.click_add_button()

    time.sleep(8)

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "product_added"
    )


@then("Product should add successfully")
def verify_product_added(context):

    assert context.home.is_product_added(), \
        "Product Not Added"

    logger.info(
        "Product Added Successfully"
    )

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "product_verified"
    )


# =========================================================
# BASKET FLOW
# =========================================================

@when("User opens basket")
def open_basket(context):

    logger.info(
        "Opening Basket"
    )

    context.home.click_basket()

    time.sleep(5)

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "basket_opened"
    )


@then("Basket page should display successfully")
def verify_basket_page(context):

    time.sleep(5)

    assert "basket" in (
        context.driver.page_source.lower()
    ), "Basket Page Not Opened"

    logger.info(
        "Basket Opened Successfully"
    )

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "basket_verified"
    )


# =========================================================
# QUANTITY FLOW
# =========================================================

@when("User increments product quantity")
def increment_product_quantity(context):

    logger.info(
        "Incrementing Product Quantity"
    )

    context.home.click_increment()

    time.sleep(5)

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "quantity_incremented"
    )


@then("Product quantity should increment successfully")
def verify_quantity_increment(context):

    assert context.home.is_product_added(), \
        "Product Quantity Increment Failed"

    logger.info(
        "Product Quantity Incremented Successfully"
    )

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "quantity_verified"
    )


# =========================================================
# CHECKOUT FLOW
# =========================================================

@when("User proceeds to checkout")
def proceed_to_checkout(context):

    logger.info(
        "Proceeding To Checkout"
    )

    context.home.click_checkout()

    time.sleep(10)

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "checkout_page"
    )


@then("Checkout page should display")
def verify_checkout_page(context):

    assert context.home.is_checkout_page_displayed(), \
        "Checkout Page Not Displayed"

    logger.info(
        "Checkout Page Displayed Successfully"
    )

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "checkout_verified"
    )

    logger.info(
        "E2E Flow Executed Successfully"
    )