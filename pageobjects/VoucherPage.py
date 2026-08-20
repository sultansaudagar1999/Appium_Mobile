from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class VoucherPage(BasePage):

    tab_layout_locator = (By.ID, f"{APP_ID}tab_layout")
    view_pager_locator = (By.ID, f"{APP_ID}view_pager")
    my_vouchers_tab_locator = (By.ID, f"{APP_ID}my_voucher_tab")
    check_balance_tab_locator = (By.ID, f"{APP_ID}check_balance_tab")

    def is_loaded(self):
        return self.is_displayed(self.tab_layout_locator)

    def tap_check_vouchers_tab(self):
        self.find_clickable(self.check_balance_tab_locator).click()

    def is_check_vouchers_tab_visible(self):
        return self.is_displayed(self.check_balance_tab_locator)
