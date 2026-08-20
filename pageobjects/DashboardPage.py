from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class DashboardPage(BasePage):

    hamburger_locator = (By.ID, f"{APP_ID}hamburger_icon")
    tab_clubhouse_locator = (By.ID, f"{APP_ID}tab_1")
    tab_rangefinder_locator = (By.ID, f"{APP_ID}tab_2")
    tab_scorecard_locator = (By.ID, f"{APP_ID}tab_3")

    def is_loaded(self):
        return self.is_displayed(self.hamburger_locator)

    def is_clubhouse_tab_visible(self):
        return self.is_displayed(self.tab_clubhouse_locator)

    def is_rangefinder_tab_visible(self):
        return self.is_displayed(self.tab_rangefinder_locator)

    def is_scorecard_tab_visible(self):
        return self.is_displayed(self.tab_scorecard_locator)

    def tap_clubhouse_tab(self):
        self.find_clickable(self.tab_clubhouse_locator).click()

    def tap_rangefinder_tab(self):
        self.find_clickable(self.tab_rangefinder_locator).click()

    def tap_scorecard_tab(self):
        self.find_clickable(self.tab_scorecard_locator).click()
