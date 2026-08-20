from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class SideMenuPage(BasePage):

    # Static menu items (defined in nav_drawer_menu.xml)
    close_locator = (By.ID, f"{APP_ID}img_close")
    user_name_locator = (By.ID, f"{APP_ID}menu_user_name")
    user_email_locator = (By.ID, f"{APP_ID}menu_user_email")
    account_wallet_locator = (By.ID, f"{APP_ID}menu_account_n_wallet")
    book_tee_time_locator = (By.ID, f"{APP_ID}menu_book_tee_time")
    general_settings_locator = (By.ID, f"{APP_ID}menu_general_app_settings")
    logout_locator = (By.ID, f"{APP_ID}menu_logout_btn")

    # Dynamic items added via app builder (identified by visible text)
    bulletin_board_locator = (By.XPATH, "//*[@text='Bulletin Board']")
    my_tee_times_locator = (By.XPATH, "//*[@text='My Tee Times']")
    my_activities_locator = (By.XPATH, "//*[@text='My Activities']")
    my_voucher_locator = (By.XPATH, "//*[@text='My Voucher']")
    order_locator = (By.XPATH, "//*[@text='Order']")

    def close(self):
        self.find_clickable(self.close_locator).click()

    def get_user_name(self):
        return self.find_visible(self.user_name_locator).text

    def get_user_email(self):
        return self.find_visible(self.user_email_locator).text

    def is_user_name_visible(self):
        return self.is_displayed(self.user_name_locator)

    def is_user_email_visible(self):
        return self.is_displayed(self.user_email_locator)

    def go_to_account_wallet(self):
        self.find_clickable(self.account_wallet_locator).click()

    def go_to_book_tee_time(self):
        self.find_clickable(self.book_tee_time_locator).click()

    def go_to_bulletin_board(self):
        self.find_clickable(self.bulletin_board_locator).click()

    def go_to_my_tee_times(self):
        self.find_clickable(self.my_tee_times_locator).click()

    def go_to_my_activities(self):
        self.find_clickable(self.my_activities_locator).click()

    def go_to_my_voucher(self):
        self.find_clickable(self.my_voucher_locator).click()

    def go_to_order(self):
        self.find_clickable(self.order_locator).click()

    def logout(self):
        self.find_clickable(self.logout_locator).click()
