from pageobjects.ClubPage import ClubPage
from pageobjects.SideMenuPage import SideMenuPage
from pageobjects.BulletinBoardPage import BulletinBoardPage
from pageobjects.BulletinDetailPage import BulletinDetailPage


def _navigate_to_bulletin_board(driver):
    ClubPage(driver).click_sidemenu_button()
    SideMenuPage(driver).go_to_bulletin_board()


# ------------------------------------------------------------------ #
# TS_035 — Bulletin Board screen loads                                #
# ------------------------------------------------------------------ #
def test_bulletin_board_loads(logged_in_driver):
    _navigate_to_bulletin_board(logged_in_driver)
    board = BulletinBoardPage(logged_in_driver)
    assert board.is_loaded(), "Bulletin Board did not load"


# ------------------------------------------------------------------ #
# TS_036 — Opening a bulletin post loads the detail screen            #
# ------------------------------------------------------------------ #
def test_open_bulletin_post(logged_in_driver):
    _navigate_to_bulletin_board(logged_in_driver)
    board = BulletinBoardPage(logged_in_driver)
    assert board.is_loaded(), "Bulletin Board did not load"
    assert board.is_list_visible(), "No posts in the list to tap"
    board.tap_first_post()
    assert BulletinDetailPage(logged_in_driver).is_loaded(), \
        "Bulletin post detail screen did not load"


# ------------------------------------------------------------------ #
# TS_037 — Pull to refresh reloads the bulletin board list            #
# ------------------------------------------------------------------ #
def test_bulletin_board_pull_to_refresh(logged_in_driver):
    _navigate_to_bulletin_board(logged_in_driver)
    board = BulletinBoardPage(logged_in_driver)
    assert board.is_loaded(), "Bulletin Board did not load"
    board.pull_to_refresh()
    assert board.is_loaded(), "Bulletin Board did not reload after pull to refresh"


# ------------------------------------------------------------------ #
# TS_038 — Bulletin Board shows content or empty state (never blank)  #
# ------------------------------------------------------------------ #
def test_bulletin_board_never_blank(logged_in_driver):
    _navigate_to_bulletin_board(logged_in_driver)
    board = BulletinBoardPage(logged_in_driver)
    has_posts = board.is_list_visible()
    has_empty = board.is_no_records_visible()
    assert has_posts or has_empty, \
        "Bulletin Board is blank — neither list nor empty state is visible"
