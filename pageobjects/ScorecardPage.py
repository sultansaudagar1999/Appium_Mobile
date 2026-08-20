from selenium.webdriver.common.by import By
from pageobjects.BasePage import BasePage, APP_ID


class ScorecardPage(BasePage):

    scorecard_locator = (By.ID, f"{APP_ID}rv_score_card")
    player_one_name_locator = (By.ID, f"{APP_ID}playerOneName")
    save_round_locator = (By.ID, f"{APP_ID}btn_save_round")
    quit_locator = (By.ID, f"{APP_ID}btn_quit_score")

    def is_loaded(self):
        return self.is_displayed(self.scorecard_locator)

    def is_player_name_visible(self):
        return self.is_displayed(self.player_one_name_locator)

    def tap_quit(self):
        self.find_clickable(self.quit_locator).click()

    def tap_save(self):
        self.find_clickable(self.save_round_locator).click()
