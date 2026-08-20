from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class BulletinDetailPage(BasePage):

    view_pager_locator = (By.ID, f"{APP_ID}viewPager")

    def is_loaded(self):
        return self.is_displayed(self.view_pager_locator)
