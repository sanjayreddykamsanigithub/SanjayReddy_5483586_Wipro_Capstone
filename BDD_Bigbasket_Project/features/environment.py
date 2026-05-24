import os
import allure

from selenium import webdriver
from selenium.webdriver.edge.options import Options as EdgeOptions

from utils.config_reader import ConfigReader
from utils.logger import LogGen

logger = LogGen.loggen()


# =========================================================
# BEFORE ALL
# =========================================================

def before_all(context):

    os.makedirs(
        "reports/screenshots",
        exist_ok=True
    )

    os.makedirs(
        "reports/allure-results",
        exist_ok=True
    )


# =========================================================
# BEFORE SCENARIO
# =========================================================

def before_scenario(context, scenario):

    base_url = ConfigReader.get(
        "base_url"
    )

    edge_options = EdgeOptions()

    edge_options.add_argument(
        "--start-maximized"
    )

    context.driver = webdriver.Edge(
        options=edge_options
    )

    context.driver.implicitly_wait(
        int(
            ConfigReader.get(
                "implicit_wait"
            )
        )
    )

    logger.info(
        "Browser Opened"
    )

    context.driver.get(
        base_url
    )

    logger.info(
        "BigBasket Website Opened"
    )


# =========================================================
# AFTER STEP
# =========================================================

def after_step(context, step):

    try:

        screenshot_name = (
            step.name.replace(
                " ",
                "_"
            ) + ".png"
        )

        screenshot_path = (
            f"reports/screenshots/"
            f"{screenshot_name}"
        )

        context.driver.save_screenshot(
            screenshot_path
        )

        with open(
            screenshot_path,
            "rb"
        ) as image_file:

            allure.attach(
                image_file.read(),
                name=
                f"Screenshot - {step.name}",
                attachment_type=
                allure.attachment_type.PNG
            )

    except Exception as e:

        logger.error(
            f"After Step Error : {e}"
        )


# =========================================================
# AFTER SCENARIO
# =========================================================

def after_scenario(context, scenario):

    try:

        # ==========================================
        # ATTACH LOG FILE TO ALLURE
        # ==========================================

        log_path = "reports/logs/execution.log"

        if os.path.exists(log_path):

            with open(
                log_path,
                "r",
                encoding="utf-8"
            ) as log_file:

                log_content = log_file.read()

                allure.attach(
                    log_content,
                    name="Detailed Execution Log",
                    attachment_type=
                    allure.attachment_type.TEXT
                )

        # ==========================================
        # FAILED SCREENSHOT
        # ==========================================

        if scenario.status == "failed":

            failed_path = (
                f"reports/screenshots/"
                f"FAILED_{scenario.name}.png"
            )

            context.driver.save_screenshot(
                failed_path
            )

            with open(
                failed_path,
                "rb"
            ) as image_file:

                allure.attach(
                    image_file.read(),
                    name="Failure Screenshot",
                    attachment_type=
                    allure.attachment_type.PNG
                )

            logger.error(
                f"Scenario Failed : "
                f"{scenario.name}"
            )

    except Exception as e:

        logger.error(
            f"After Scenario Error : {e}"
        )

    finally:

        logger.info(
            "Closing Browser"
        )

        context.driver.quit()