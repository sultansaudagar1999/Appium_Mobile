from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class MyActivitiesPage(BasePage):

    previous_tab_locator = (By.ID, f"{APP_ID}btn_previous")
    today_tab_locator = (By.ID, f"{APP_ID}btn_today")
    upcoming_tab_locator = (By.ID, f"{APP_ID}btn_upcoming")

    def is_loaded(self):
        return self.is_displayed(self.today_tab_locator)

    def is_all_tabs_visible(self):
        return (self.is_displayed(self.previous_tab_locator) and
                self.is_displayed(self.today_tab_locator) and
                self.is_displayed(self.upcoming_tab_locator))

    def tap_previous_tab(self):
        self.find_clickable(self.previous_tab_locator).click()

    def tap_today_tab(self):
        self.find_clickable(self.today_tab_locator).click()

    def tap_upcoming_tab(self):
        self.find_clickable(self.upcoming_tab_locator).click()
