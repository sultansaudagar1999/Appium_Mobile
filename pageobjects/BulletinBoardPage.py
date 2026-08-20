from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class BulletinBoardPage(BasePage):

    list_locator = (By.ID, f"{APP_ID}rv_news_list")
    no_records_locator = (By.ID, f"{APP_ID}tv_no_record")
    swipe_refresh_locator = (By.ID, f"{APP_ID}swipeRefresh")
    first_post_locator = (By.XPATH,
        f"//*[@resource-id='{APP_ID}rv_news_list']/android.widget.RelativeLayout[1]")

    def is_loaded(self):
        return (self.is_displayed(self.list_locator, timeout=10) or
                self.is_displayed(self.no_records_locator, timeout=5))

    def is_list_visible(self):
        return self.is_displayed(self.list_locator)

    def is_no_records_visible(self):
        return self.is_displayed(self.no_records_locator, timeout=5)

    def tap_first_post(self):
        self.find_clickable(self.first_post_locator).click()

    def pull_to_refresh(self):
        self.driver.execute_script("mobile: swipeGesture", {
            "left": 0, "top": 300, "width": 500, "height": 300,
            "direction": "down",
            "percent": 0.75,
        })
