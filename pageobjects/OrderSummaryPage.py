from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class OrderSummaryPage(BasePage):

    title_locator = (By.ID, f"{APP_ID}order_overview_title")
    total_locator = (By.ID, f"{APP_ID}tvtotal")
    pickup_button_locator = (By.ID, f"{APP_ID}btn_pickup")
    delivery_button_locator = (By.ID, f"{APP_ID}btn_delivery")
    place_order_locator = (By.ID, f"{APP_ID}order_order_overview")

    def is_loaded(self):
        return self.is_displayed(self.title_locator)

    def get_total(self):
        return self.find_visible(self.total_locator).text

    def tap_pickup(self):
        self.find_clickable(self.pickup_button_locator).click()

    def tap_place_order(self):
        self.find_clickable(self.place_order_locator).click()
