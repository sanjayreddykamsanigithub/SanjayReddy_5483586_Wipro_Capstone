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
    "BigBasket Beauty & Hygiene Module"
)
@allure.story(
    "Login And Checkout"
)
@allure.severity(
    allure.severity_level.CRITICAL
)

def test_login(driver):

    test_data = data[0]

    login = LoginPage(driver)

    home = HomePage(driver)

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
            test_data["mobile_number"]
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

    with allure.step("Screenshot - Continue Clicked"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "continue_clicked"
        )

    print("ENTER OTP MANUALLY")

    with allure.step("Waiting For OTP"):

        logger.info(
            "Waiting For OTP"
        )

        time.sleep(20)

    with allure.step("Click Verify Button"):

        logger.info(
            "Clicking Verify Button"
        )

        login.click_verify_continue()

        time.sleep(25)

        assert login.verify_login_success()

    with allure.step("Screenshot - Login Success"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "login_success"
        )

    with allure.step("Open Shop By Category"):

        logger.info(
            "Clicking Shop By Category"
        )

        home.click_shop_by_category()

        time.sleep(5)

    with allure.step("Select Beauty & Hygiene"):

        logger.info(
            "Clicking Beauty & Hygiene"
        )

        home.click_beauty_hygiene()

        time.sleep(5)

    with allure.step("Select Skin Care"):

        logger.info(
            "Clicking Skin Care"
        )

        home.click_skin_care()

        time.sleep(5)

    with allure.step("Select Body Care"):

        logger.info(
            "Clicking Body Care"
        )

        home.click_body_care()

        time.sleep(10)

    with allure.step("Screenshot - Body Care Products"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "body_care_products"
        )

    with allure.step("Open Brand Filter"):

        logger.info(
            "Opening Brands Filter"
        )

        home.click_brands_filter()

        time.sleep(5)

    with allure.step("Select Dove Checkbox"):

        logger.info(
            "Selecting Dove Checkbox"
        )

        home.select_dove_checkbox()

        time.sleep(5)

    with allure.step("Screenshot - Dove Filter Applied"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "dove_filter_applied"
        )

    with allure.step("Add Product To Basket"):

        logger.info(
            "Adding First Product"
        )

        home.click_add_button()

        time.sleep(8)

        assert home.is_product_added()

    with allure.step("Screenshot - Product Added"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "product_added"
        )

    with allure.step("Open Basket"):

        logger.info(
            "Opening Basket"
        )

        home.click_basket()

        time.sleep(5)

        assert home.is_basket_displayed()

    with allure.step("Screenshot - Basket Opened"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "basket_opened"
        )

    with allure.step("Increment Product Quantity"):

        logger.info(
            "Incrementing Product Quantity"
        )

        home.click_increment()

        time.sleep(5)

    with allure.step("Screenshot - Quantity Incremented"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "quantity_incremented"
        )

    with allure.step("Proceed To Checkout"):

        logger.info(
            "Proceeding To Checkout"
        )

        home.click_checkout()

        time.sleep(10)

        assert home.is_checkout_page_displayed()

    with allure.step("Screenshot - Checkout Page"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "checkout_page"
        )

    logger.info(
        "Test Case Passed Successfully"
    )

    print(
        "Products Added And Checkout Opened Successfully"
    )