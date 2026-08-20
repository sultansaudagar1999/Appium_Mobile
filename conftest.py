import os
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.appium_service import AppiumService
from utilities.readproperty import ReadConfig
from pageobjects.LaunchPage import LaunchPage
from pageobjects.SignInPage import SignInPage
from pageobjects.ClubPage import ClubPage


@pytest.fixture(scope="session")
def appium_service():
    service = AppiumService()
    service.start()
    yield service
    service.stop()


@pytest.fixture(scope="function")
def appium_driver(appium_service, request):
    capabilities = {
        "platformName": "Android",
        "deviceName": ReadConfig.get_device_name(),
        "app": ReadConfig.get_app_path(),
        "appPackage": ReadConfig.get_app_package(),
        "appActivity": ReadConfig.get_app_activity(),
        "automationName": "UiAutomator2",
        "adbExecTimeout": 60000,
        "ignoreHiddenApiPolicyError": True,
        "autoGrantPermissions": True,
        "fullReset": True,
    }

    options = UiAutomator2Options().load_capabilities(capabilities)
    driver = webdriver.Remote(ReadConfig.get_appium_url(), options=options)

    yield driver

    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        screenshots_dir = os.path.join(os.path.dirname(__file__), "reports", "screenshots")
        os.makedirs(screenshots_dir, exist_ok=True)
        driver.save_screenshot(os.path.join(screenshots_dir, f"{request.node.name}.png"))

    driver.quit()


@pytest.fixture(scope="function")
def logged_in_driver(appium_driver):
    """Provides a driver already logged in to the dashboard."""
    launch = LaunchPage(appium_driver)
    launch.click_sign_in()

    sign_in = SignInPage(appium_driver)
    sign_in.enter_email(ReadConfig.get_email())
    sign_in.enter_password(ReadConfig.get_login_password())
    sign_in.click_sign_in()

    # Wait for dashboard to confirm login succeeded
    ClubPage(appium_driver).find_visible(ClubPage.side_menu_locator)

    return appium_driver


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
