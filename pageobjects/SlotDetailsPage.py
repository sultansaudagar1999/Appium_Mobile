from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class SlotDetailsPage(BasePage):

    course_name_locator = (By.ID, f"{APP_ID}txt_courseName")
    time_locator = (By.ID, f"{APP_ID}txt_time")
    date_locator = (By.ID, f"{APP_ID}txt_date")
    total_amount_locator = (By.ID, f"{APP_ID}txt_amt_total")
    book_button_locator = (By.ID, f"{APP_ID}txt_search")

    def is_loaded(self):
        return self.is_displayed(self.time_locator)

    def get_slot_time(self):
        return self.find_visible(self.time_locator).text

    def get_course_name(self):
        return self.find_visible(self.course_name_locator).text

    def get_total_amount(self):
        return self.find_visible(self.total_amount_locator).text

    def tap_book(self):
        self.find_clickable(self.book_button_locator).click()
