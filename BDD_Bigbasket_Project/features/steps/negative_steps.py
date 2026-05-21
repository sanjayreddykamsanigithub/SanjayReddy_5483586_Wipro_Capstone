from behave import when, then

from utils.logger import LogGen
from utils.screenshot_util import ScreenshotUtil

import time


logger = LogGen.loggen()


# =========================================================
# INVALID MOBILE NUMBER
# =========================================================

@when("User enters invalid mobile number")
def enter_invalid_mobile(context):

    logger.info(
        "Entering Invalid Mobile Number"
    )

    context.login.enter_mobile_email(
        "12345"
    )

    time.sleep(3)

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "invalid_mobile_number"
    )


@then("Continue button should remain disabled")
def verify_continue_disabled(context):

    logger.info(
        "Checking Continue Button Disabled"
    )

    assert context.login.is_continue_button_disabled()

    print("Invalid Mobile Test Passed")


# =========================================================
# INVALID OTP
# =========================================================

@when("User enters invalid OTP manually")
def enter_invalid_otp(context):

    print("ENTER WRONG OTP MANUALLY")

    logger.info(
        "Waiting For Wrong OTP"
    )

    time.sleep(20)


@then("User should not login")
def verify_invalid_login(context):

    logger.info(
        "Checking User Not Logged In"
    )

    assert context.login.is_user_not_logged_in()

    ScreenshotUtil.capture_screenshot(
        context.driver,
        "invalid_otp"
    )

    print("Invalid OTP Test Passed")