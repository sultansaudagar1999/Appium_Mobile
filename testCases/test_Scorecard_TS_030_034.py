from pageobjects.DashboardPage import DashboardPage
from pageobjects.NewRoundPage import NewRoundPage
from pageobjects.ScorecardPage import ScorecardPage


def _navigate_to_scorecard_tab(driver):
    DashboardPage(driver).tap_scorecard_tab()


# ------------------------------------------------------------------ #
# TS_030 — New round setup screen loads via Scorecard tab             #
# ------------------------------------------------------------------ #
def test_new_round_screen_loads(logged_in_driver):
    _navigate_to_scorecard_tab(logged_in_driver)
    assert NewRoundPage(logged_in_driver).is_loaded(), \
        "New round screen did not load — tee buttons not visible"


# ------------------------------------------------------------------ #
# TS_031 — Selecting a tee type works                                 #
# ------------------------------------------------------------------ #
def test_select_tee_type(logged_in_driver):
    _navigate_to_scorecard_tab(logged_in_driver)
    new_round = NewRoundPage(logged_in_driver)
    assert new_round.is_loaded(), "New round screen did not load"
    new_round.tap_gentlemen_tee()
    assert new_round.is_displayed(new_round.gentlemen_tee_locator), \
        "Gentlemen tee button not visible after tapping"


# ------------------------------------------------------------------ #
# TS_032 — Selecting standard scoring type works                      #
# ------------------------------------------------------------------ #
def test_select_scoring_type(logged_in_driver):
    _navigate_to_scorecard_tab(logged_in_driver)
    new_round = NewRoundPage(logged_in_driver)
    assert new_round.is_loaded(), "New round screen did not load"
    new_round.tap_standard_scoring()
    assert new_round.is_displayed(new_round.standard_scoring_locator), \
        "Standard scoring option not visible after tapping"


# ------------------------------------------------------------------ #
# TS_033 — Play Golf button is enabled after selecting tee and type   #
# ------------------------------------------------------------------ #
def test_play_golf_enabled_after_selection(logged_in_driver):
    _navigate_to_scorecard_tab(logged_in_driver)
    new_round = NewRoundPage(logged_in_driver)
    assert new_round.is_loaded(), "New round screen did not load"
    new_round.tap_gentlemen_tee()
    new_round.tap_standard_scoring()
    assert new_round.is_play_golf_enabled(), \
        "Play Golf button not enabled after selecting tee and scoring type"


# ------------------------------------------------------------------ #
# TS_034 — Starting a round loads the scorecard screen                #
# ------------------------------------------------------------------ #
def test_start_round_loads_scorecard(logged_in_driver):
    _navigate_to_scorecard_tab(logged_in_driver)
    new_round = NewRoundPage(logged_in_driver)
    assert new_round.is_loaded(), "New round screen did not load"
    new_round.tap_gentlemen_tee()
    new_round.tap_standard_scoring()
    new_round.tap_play_golf()
    assert ScorecardPage(logged_in_driver).is_loaded(), \
        "Scorecard screen did not load after starting a round"
