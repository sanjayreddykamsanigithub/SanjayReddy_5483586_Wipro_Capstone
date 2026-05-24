import os
import pytest
import allure

from selenium import webdriver
from selenium.webdriver.edge.options import Options as EdgeOptions

from utils.config_reader import ConfigReader
from utils.logger import LogGen
from utils.screenshot_util import ScreenshotUtil


logger = LogGen.loggen()


# =========================================================
# DRIVER SETUP
# =========================================================

@pytest.fixture(scope="function")
def driver():

    browser = ConfigReader.get("browser").strip().lower()

    base_url = ConfigReader.get("base_url").strip()

    edge_options = EdgeOptions()

    edge_options.add_argument("--start-maximized")

    driver = webdriver.Edge(options=edge_options)

    logger.info("Browser Opened")

    driver.get(base_url)

    logger.info("URL Loaded")

    yield driver

    logger.info("Closing Browser")

    driver.quit()


# =========================================================
# SCREENSHOT ON FAILURE
# =========================================================

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):

    outcome = yield

    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:

            ScreenshotUtil.capture_screenshot(
                driver,
                f"FAILED_{item.name}"
            )

            logger.error(
                f"Test Failed: {item.name}"
            )


# =========================================================
# CREATE REPORT FOLDERS
# =========================================================

def pytest_sessionstart(session):

    folders = [
        "reports",
        "reports/allure-results",
        "reports/allure-report",
        "reports/screenshots",
        "reports/logs"
    ]

    for folder in folders:

        if not os.path.exists(folder):

            os.makedirs(folder)


# =========================================================
# AUTO GENERATE + OPEN ALLURE REPORT
# =========================================================

def pytest_sessionfinish(session, exitstatus):

    os.system(
        "allure generate reports/allure-results "
        "-o reports/allure-report --clean"
    )

    os.system(
        "start cmd /k allure open reports/allure-report"
    )