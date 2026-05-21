import os
import allure


class ScreenshotUtil:

    @staticmethod
    def capture_screenshot(driver, name):

        screenshot_dir = "reports/screenshots"

        os.makedirs(
            screenshot_dir,
            exist_ok=True
        )

        screenshot_path = (
            f"{screenshot_dir}/{name}.png"
        )

        driver.save_screenshot(
            screenshot_path
        )

        # ATTACH TO ALLURE REPORT
        allure.attach.file(
            screenshot_path,
            name=name,
            attachment_type=allure.attachment_type.PNG
        )