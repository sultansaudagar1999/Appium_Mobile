from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class NewRoundPage(BasePage):

    ladies_tee_locator = (By.ID, f"{APP_ID}btn_ladies")
    gentlemen_tee_locator = (By.ID, f"{APP_ID}btn_gentlemen")
    pros_tee_locator = (By.ID, f"{APP_ID}btn_pros")
    standard_scoring_locator = (By.ID, f"{APP_ID}rel_standard_scoring")
    advance_scoring_locator = (By.ID, f"{APP_ID}rel_advance_scoring")
    play_golf_locator = (By.ID, f"{APP_ID}btn_play_golf")

    def is_loaded(self):
        return self.is_displayed(self.gentlemen_tee_locator)

    def tap_gentlemen_tee(self):
        self.find_clickable(self.gentlemen_tee_locator).click()

    def tap_ladies_tee(self):
        self.find_clickable(self.ladies_tee_locator).click()

    def tap_standard_scoring(self):
        self.find_clickable(self.standard_scoring_locator).click()

    def tap_advance_scoring(self):
        self.find_clickable(self.advance_scoring_locator).click()

    def is_play_golf_enabled(self):
        return self.find_visible(self.play_golf_locator).is_enabled()

    def tap_play_golf(self):
        self.find_clickable(self.play_golf_locator).click()
