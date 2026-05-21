import allure

from selenium import webdriver
from selenium.webdriver.edge.options import Options as EdgeOptions

from utils.config_reader import ConfigReader
from utils.logger import LogGen
from utils.screenshot_util import ScreenshotUtil


logger = LogGen.loggen()


def before_scenario(context, scenario):

    browser = ConfigReader.get("browser")

    base_url = ConfigReader.get("base_url")

    edge_options = EdgeOptions()

    edge_options.add_argument("--start-maximized")

    context.driver = webdriver.Edge(
        options=edge_options
    )

    context.driver.implicitly_wait(
        int(ConfigReader.get("implicit_wait"))
    )

    logger.info("Browser Opened")

    context.driver.get(base_url)

    logger.info("BigBasket Website Opened")


def after_scenario(context, scenario):

    if scenario.status == "failed":

        ScreenshotUtil.capture_screenshot(
            context.driver,
            f"FAILED_{scenario.name}"
        )

        logger.error(
            f"Scenario Failed: {scenario.name}"
        )

    logger.info("Closing Browser")

    context.driver.quit()