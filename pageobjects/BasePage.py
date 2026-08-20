from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

APP_ID = "com.clubCaddie.defineTest:id/"


class BasePage:
    DEFAULT_TIMEOUT = 15

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.DEFAULT_TIMEOUT)

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def is_displayed(self, locator, timeout=None):
        wait = WebDriverWait(self.driver, timeout or self.DEFAULT_TIMEOUT)
        try:
            return wait.until(EC.visibility_of_element_located(locator)).is_displayed()
        except Exception:
            return False
