from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class TeeTimePage(BasePage):

    date_locator = (By.ID, f"{APP_ID}txt_date")
    slots_list_locator = (By.ID, f"{APP_ID}lv_golfSlots")
    sort_type_locator = (By.ID, f"{APP_ID}txt_sortType")
    filter_locator = (By.ID, f"{APP_ID}filterLayout")
    no_slots_locator = (By.ID, f"{APP_ID}tv_no_tee_time")
    first_slot_locator = (By.XPATH,
        f"//*[@resource-id='{APP_ID}lv_golfSlots']/android.widget.RelativeLayout[1]")

    def is_loaded(self):
        return self.is_displayed(self.date_locator)

    def get_current_date(self):
        return self.find_visible(self.date_locator).text

    def is_slots_list_visible(self):
        return self.is_displayed(self.slots_list_locator)

    def is_no_slots_visible(self):
        return self.is_displayed(self.no_slots_locator, timeout=5)

    def tap_date_picker(self):
        self.find_clickable(self.date_locator).click()

    def tap_first_slot(self):
        self.find_clickable(self.first_slot_locator).click()
