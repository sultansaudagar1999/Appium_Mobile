from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class ClubPage(BasePage):

    side_menu_locator = (By.ID, f"{APP_ID}hamburger_icon")
    logout_locator = (By.ID, f"{APP_ID}menu_logout_btn")

    def is_on_club_page(self):
        return self.is_displayed(self.side_menu_locator, timeout=5)

    def click_sidemenu_button(self):
        self.find_clickable(self.side_menu_locator).click()

    def is_logout_visible(self):
        return self.is_displayed(self.logout_locator)

    def logout(self):
        self.click_sidemenu_button()
        self.find_clickable(self.logout_locator).click()
