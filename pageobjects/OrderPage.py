from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class OrderPage(BasePage):

    category_tabs_locator = (By.ID, f"{APP_ID}order_category_tabs")
    no_data_locator = (By.ID, f"{APP_ID}tvNodata")
    cart_count_locator = (By.ID, f"{APP_ID}order_total_selected_items")
    cart_price_locator = (By.ID, f"{APP_ID}order_total_price")
    order_overview_locator = (By.ID, f"{APP_ID}order_order_overview")
    first_add_button_locator = (By.XPATH, "(//*[@text='+'])[1]")

    def is_loaded(self):
        return self.is_displayed(self.category_tabs_locator)

    def is_category_tabs_visible(self):
        return self.is_displayed(self.category_tabs_locator)

    def tap_first_add_button(self):
        self.find_clickable(self.first_add_button_locator).click()

    def get_cart_count(self):
        return self.find_visible(self.cart_count_locator).text

    def get_cart_price(self):
        return self.find_visible(self.cart_price_locator).text

    def tap_order_overview(self):
        self.find_clickable(self.order_overview_locator).click()
