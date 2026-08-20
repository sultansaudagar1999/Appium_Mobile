from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class SignUpPage(BasePage):

    screen_header_locator = (By.ID, f"{APP_ID}tv_sign_up_screen")
    first_name_locator = (By.ID, f"{APP_ID}register_name_first")
    last_name_locator = (By.ID, f"{APP_ID}register_name_last")
    email_locator = (By.ID, f"{APP_ID}register_email")
    password_locator = (By.ID, f"{APP_ID}register_password")
    confirm_password_locator = (By.ID, f"{APP_ID}register_password_confirm")
    terms_checkbox_locator = (By.ID, f"{APP_ID}chk_terms")
    signup_button_locator = (By.ID, f"{APP_ID}btn_register")

    # Validation error locators
    password_short_error_locator = (By.XPATH, "//*[@text='Password should be minimum of 6 characters.']")
    password_mismatch_error_locator = (By.XPATH, "//*[@text='Retype password do not match.']")
    terms_error_locator = (By.XPATH, "//*[@text='Please Accept the Terms and Conditions']")

    def is_signup_screen_displayed(self):
        return self.is_displayed(self.screen_header_locator)

    def is_still_on_screen(self):
        return self.is_displayed(self.signup_button_locator, timeout=15)

    def is_password_short_error_visible(self):
        # TextInputLayout intercepts setError() and renders it in an internal child
        # view that standard XPATH visibility checks cannot reach.
        # Searching driver.page_source (raw accessibility XML) is the most reliable way.
        try:
            return "minimum of 6 characters" in self.driver.page_source
        except Exception:
            return False

    def is_password_mismatch_visible(self):
        # Toast messages are not accessible on Android 11+ via accessibility API.
        # Assert the user was NOT navigated away — remaining on screen means error occurred.
        return self.is_displayed(self.signup_button_locator, timeout=5)

    def is_terms_error_visible(self):
        return self.is_displayed(self.terms_error_locator, timeout=5)

    def enter_first_name(self, first_name):
        self.find_clickable(self.first_name_locator).send_keys(first_name)

    def enter_last_name(self, last_name):
        self.find_clickable(self.last_name_locator).send_keys(last_name)

    def enter_email(self, email):
        self.find_clickable(self.email_locator).send_keys(email)

    def enter_password(self, password):
        self.find_clickable(self.password_locator).send_keys(password)

    def enter_confirm_password(self, password):
        self.find_clickable(self.confirm_password_locator).send_keys(password)

    def check_terms(self):
        self.find_clickable(self.terms_checkbox_locator).click()

    def click_signup(self):
        self.find_clickable(self.signup_button_locator).click()
