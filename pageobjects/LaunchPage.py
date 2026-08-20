from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class LaunchPage(BasePage):

    while_using_locator = (By.XPATH, "//android.widget.Button[@resource-id='com.android.permissioncontroller:id/permission_allow_foreground_only_button']")
    allow_locator = (By.XPATH, "//android.widget.Button[@resource-id='com.android.permissioncontroller:id/permission_allow_button']")
    signin_locator = (By.ID, f"{APP_ID}welcome_sign_in")
    signup_locator = (By.ID, f"{APP_ID}welcome_sign_up")

    def click_while_using(self):
        self.find_clickable(self.while_using_locator).click()

    def click_allow(self):
        self.find_clickable(self.allow_locator).click()

    def click_sign_in(self):
        self.find_clickable(self.signin_locator).click()

    def click_sign_up(self):
        self.find_clickable(self.signup_locator).click()
