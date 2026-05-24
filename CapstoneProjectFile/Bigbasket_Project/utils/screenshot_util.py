import os
import allure

from datetime import datetime

from utils.logger import LogGen

logger = LogGen.loggen()


class ScreenshotUtil:

    @staticmethod
    def capture_screenshot(
            driver,
            screenshot_name="screenshot"
    ):

        screenshot_dir = (
            "reports/screenshots"
        )

        # Create folder if not exists
        if not os.path.exists(
                screenshot_dir
        ):
            os.makedirs(
                screenshot_dir
            )

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        clean_name = screenshot_name.replace(
            " ",
            "_"
        )

        screenshot_path = (
            f"{screenshot_dir}/"
            f"{clean_name}_{timestamp}.png"
        )

        # Save Screenshot
        driver.save_screenshot(
            screenshot_path
        )

        logger.info(
            f"Screenshot saved at: "
            f"{screenshot_path}"
        )

        # Attach Screenshot To Allure Report
        allure.attach.file(
            screenshot_path,
            name=clean_name,
            attachment_type=allure.attachment_type.PNG
        )

        return screenshot_path