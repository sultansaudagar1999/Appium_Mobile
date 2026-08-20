from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class AccountWalletPage(BasePage):

    tabs_locator = (By.ID, f"{APP_ID}account_and_wallet_tabs")

    def is_loaded(self):
        return self.is_displayed(self.tabs_locator)
