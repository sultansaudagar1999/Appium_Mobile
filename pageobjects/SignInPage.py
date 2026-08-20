from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class SignInPage(BasePage):

    email_locator = (By.ID, f"{APP_ID}login_email")
    password_locator = (By.ID, f"{APP_ID}login_password")
    login_button_locator = (By.ID, f"{APP_ID}login_sing_in_btn")
    signup_link_locator = (By.ID, f"{APP_ID}tv_sign_up")

    email_error_locator = (By.XPATH, "//*[@text='Please enter your Email Id']")
    invalid_email_error_locator = (By.XPATH, "//*[@text='Please enter a valid Email Id']")

    def enter_email(self, email):
        self.find_clickable(self.email_locator).send_keys(email)

    def enter_password(self, password):
        self.find_clickable(self.password_locator).send_keys(password)

    def click_sign_in(self):
        self.find_clickable(self.login_button_locator).click()

    def go_to_signup(self):
        self.find_clickable(self.signup_link_locator).click()

    def is_still_on_screen(self):
        return self.is_displayed(self.login_button_locator, timeout=15)

    def is_email_error_visible(self):
        return self.is_displayed(self.email_error_locator, timeout=5)

    def is_invalid_email_error_visible(self):
        return self.is_displayed(self.invalid_email_error_locator, timeout=5)
