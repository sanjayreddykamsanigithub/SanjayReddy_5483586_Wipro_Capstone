import time
import allure

from pages.loginpage import LoginPage
from pages.homepage import HomePage
from utils.csv_reader import CSVReader
from utils.logger import LogGen
from utils.screenshot_util import ScreenshotUtil

logger = LogGen.loggen()

data = CSVReader.get_test_data(
    "test_data.csv"
)


@allure.feature(
    "BigBasket Beauty & Hygiene Positive Test"
)
@allure.severity(
    allure.severity_level.CRITICAL
)

def test_valid_login(driver):

    login = LoginPage(driver)

    with allure.step("Open BigBasket Website"):

        logger.info(
            "Opening BigBasket Website"
        )

        login.open_bigbasket()

        time.sleep(5)

        assert "bigbasket" in driver.current_url.lower()

    with allure.step("Screenshot - Website Opened"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "website_opened"
        )

    with allure.step("Click Login Button"):

        logger.info(
            "Clicking Login Button"
        )

        login.click_login()

        time.sleep(3)

    with allure.step("Screenshot - Login Popup"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "login_popup"
        )

    with allure.step("Enter Mobile Number"):

        logger.info(
            "Entering Mobile Number"
        )

        login.enter_mobile_email(
            data[0]["mobile_number"]
        )

        time.sleep(3)

    with allure.step("Screenshot - Mobile Number Entered"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "mobile_entered"
        )

    with allure.step("Click Continue Button"):

        logger.info(
            "Clicking Continue Button"
        )

        login.click_continue()

        time.sleep(3)

    with allure.step("Waiting For OTP"):

        time.sleep(20)

    with allure.step("Click Verify Button"):

        logger.info(
            "Clicking Verify Button"
        )

        login.click_verify_continue()

        time.sleep(10)

        assert login.verify_login_success()

    with allure.step("Screenshot - Login Success"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "valid_login"
        )

    logger.info(
        "Valid Login Test Passed"
    )


@allure.feature(
    "BigBasket Beauty & Hygiene Positive Test"
)
@allure.severity(
    allure.severity_level.CRITICAL
)

def test_add_product(driver):

    login = LoginPage(driver)

    home = HomePage(driver)

    with allure.step("Open BigBasket Website"):

        logger.info(
            "Opening BigBasket Website"
        )

        login.open_bigbasket()

        time.sleep(5)

        assert "bigbasket" in driver.current_url.lower()

    with allure.step("Click Login Button"):

        logger.info(
            "Clicking Login Button"
        )

        login.click_login()

        time.sleep(3)

    with allure.step("Enter Mobile Number"):

        logger.info(
            "Entering Mobile Number"
        )

        login.enter_mobile_email(
            data[0]["mobile_number"]
        )

        time.sleep(3)

    with allure.step("Click Continue Button"):

        logger.info(
            "Clicking Continue Button"
        )

        login.click_continue()

    with allure.step("Waiting For OTP"):

        time.sleep(20)

    with allure.step("Click Verify Button"):

        logger.info(
            "Clicking Verify Button"
        )

        login.click_verify_continue()

        time.sleep(10)

        assert login.verify_login_success()

    with allure.step("Open Shop By Category"):

        home.click_shop_by_category()

        time.sleep(3)

    with allure.step("Open Beauty & Hygiene"):

        home.click_beauty_hygiene()

        time.sleep(3)

    with allure.step("Open Skin Care"):

        home.click_skin_care()

        time.sleep(3)

    with allure.step("Open Body Care"):

        home.click_body_care()

        time.sleep(5)

    with allure.step("Screenshot - Body Care Products"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "body_care_products"
        )

    with allure.step("Open Brand Filter"):

        home.click_brands_filter()

        time.sleep(3)

    with allure.step("Select Dove Checkbox"):

        home.select_dove_checkbox()

        time.sleep(5)

    with allure.step("Screenshot - Dove Filter Applied"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "dove_filter_applied"
        )

    with allure.step("Add Product"):

        home.click_add_button()

        time.sleep(5)

        assert home.is_product_added()

    with allure.step("Screenshot - Product Added"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "product_added"
        )

    with allure.step("Open Basket"):

        home.click_basket()

        time.sleep(5)

        assert home.is_basket_displayed()

    with allure.step("Screenshot - Basket Opened"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "basket_opened"
        )

    logger.info(
        "Product Added Successfully"
    )


@allure.feature(
    "BigBasket Beauty & Hygiene Positive Test"
)
@allure.severity(
    allure.severity_level.CRITICAL
)

def test_basket_page_open(driver):

    login = LoginPage(driver)

    home = HomePage(driver)

    with allure.step("Open BigBasket Website"):

        login.open_bigbasket()

        time.sleep(5)

    with allure.step("Login To Application"):

        login.click_login()

        time.sleep(3)

        login.enter_mobile_email(
            data[0]["mobile_number"]
        )

        time.sleep(3)

        login.click_continue()

        time.sleep(20)

        login.click_verify_continue()

        time.sleep(10)

        assert login.verify_login_success()

    with allure.step("Navigate To Products"):

        home.click_shop_by_category()

        time.sleep(3)

        home.click_beauty_hygiene()

        time.sleep(3)

        home.click_skin_care()

        time.sleep(3)

        home.click_body_care()

        time.sleep(5)

    with allure.step("Add Product To Basket"):

        home.click_add_button()

        time.sleep(5)

    with allure.step("Open Basket"):

        home.click_basket()

        time.sleep(5)

        assert home.is_basket_displayed()

    with allure.step("Screenshot - Basket Page"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "basket_page"
        )

    logger.info(
        "Basket Page Open Test Passed"
    )


@allure.feature(
    "BigBasket Beauty & Hygiene Positive Test"
)
@allure.severity(
    allure.severity_level.CRITICAL
)

def test_checkout_button_visible(driver):

    login = LoginPage(driver)

    home = HomePage(driver)

    with allure.step("Open BigBasket Website"):

        login.open_bigbasket()

        time.sleep(5)

    with allure.step("Login To Application"):

        login.click_login()

        time.sleep(3)

        login.enter_mobile_email(
            data[0]["mobile_number"]
        )

        time.sleep(3)

        login.click_continue()

        time.sleep(20)

        login.click_verify_continue()

        time.sleep(10)

        assert login.verify_login_success()

    with allure.step("Navigate To Products"):

        home.click_shop_by_category()

        time.sleep(3)

        home.click_beauty_hygiene()

        time.sleep(3)

        home.click_skin_care()

        time.sleep(3)

        home.click_body_care()

        time.sleep(5)

    with allure.step("Add Product And Open Basket"):

        home.click_add_button()

        time.sleep(5)

        home.click_basket()

        time.sleep(5)

    with allure.step("Verify Checkout Button Visible"):

        assert home.is_checkout_button_visible()

    with allure.step("Screenshot - Checkout Button"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "checkout_button_visible"
        )

    logger.info(
        "Checkout Button Visibility Test Passed"
    )