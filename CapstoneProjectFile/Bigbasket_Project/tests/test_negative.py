import time
import allure

from pages.loginpage import LoginPage
from utils.csv_reader import CSVReader
from utils.logger import LogGen
from utils.csv_reader import CSVReader
from utils.screenshot_util import ScreenshotUtil

logger = LogGen.loggen()

data = CSVReader.get_test_data(
    "test_data.csv"
)


@allure.feature(
    "BigBasket Beauty & Hygiene Negative Test"
)
@allure.severity(
    allure.severity_level.CRITICAL
)

def test_invalid_mobile(driver):

    login = LoginPage(driver)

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

    with allure.step("Enter Invalid Mobile Number"):

        logger.info(
            "Entering Invalid Mobile Number"
        )

        login.enter_mobile_email("12345")

        time.sleep(3)

    with allure.step("Screenshot - Invalid Mobile Number"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "invalid_mobile_number"
        )

    with allure.step("Verify Continue Button Disabled"):

        logger.info(
            "Checking Continue Button Disabled"
        )

        assert login.is_continue_button_disabled()

    logger.info(
        "Invalid Mobile Test Passed"
    )


@allure.feature(
    "BigBasket Beauty & Hygiene Negative Test"
)
@allure.severity(
    allure.severity_level.CRITICAL
)

def test_invalid_otp(driver):

    login = LoginPage(driver)

    data = CSVReader.get_test_data(
        "test_data.csv"
    )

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

    with allure.step("Waiting For Wrong OTP"):

        time.sleep(20)

    with allure.step("Click Verify Button"):

        logger.info(
            "Clicking Verify Button"
        )

        login.click_verify_continue()

        time.sleep(5)

    with allure.step("Screenshot - Invalid OTP"):

        ScreenshotUtil.capture_screenshot(
            driver,
            "invalid_otp"
        )

    with allure.step("Verify User Not Logged In"):

        logger.info(
            "Checking User Not Logged In"
        )

        assert login.is_user_not_logged_in()

    logger.info(
        "Invalid OTP Test Passed"
    )