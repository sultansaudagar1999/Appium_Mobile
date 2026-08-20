from pageobjects.ClubPage import ClubPage
from pageobjects.DashboardPage import DashboardPage
from pageobjects.SideMenuPage import SideMenuPage
from pageobjects.AccountWalletPage import AccountWalletPage
from pageobjects.BulletinBoardPage import BulletinBoardPage
from pageobjects.SignInPage import SignInPage
from pageobjects.LaunchPage import LaunchPage
from utilities.readproperty import ReadConfig


# ------------------------------------------------------------------ #
# TS_009 — Dashboard tabs are visible after login                     #
# ------------------------------------------------------------------ #
def test_dashboard_tabs_visible(logged_in_driver):
    dashboard = DashboardPage(logged_in_driver)
    assert dashboard.is_clubhouse_tab_visible(), "Club House tab not visible"
    assert dashboard.is_rangefinder_tab_visible(), "Range Finder tab not visible"
    assert dashboard.is_scorecard_tab_visible(), "Scorecard tab not visible"


# ------------------------------------------------------------------ #
# TS_010 — Side menu opens and shows user name                        #
# ------------------------------------------------------------------ #
def test_side_menu_opens(logged_in_driver):
    ClubPage(logged_in_driver).click_sidemenu_button()
    menu = SideMenuPage(logged_in_driver)
    assert menu.is_user_name_visible(), "Side menu did not open — user name not visible"


# ------------------------------------------------------------------ #
# TS_011 — Side menu displays the correct logged-in user email        #
# ------------------------------------------------------------------ #
def test_side_menu_shows_correct_user_email(logged_in_driver):
    ClubPage(logged_in_driver).click_sidemenu_button()
    menu = SideMenuPage(logged_in_driver)
    assert menu.get_user_email() == ReadConfig.get_email(), \
        "User email in side menu does not match the logged-in account"


# ------------------------------------------------------------------ #
# TS_012 — Navigate to Account & Wallet from side menu                #
# ------------------------------------------------------------------ #
def test_navigate_to_account_wallet(logged_in_driver):
    ClubPage(logged_in_driver).click_sidemenu_button()
    SideMenuPage(logged_in_driver).go_to_account_wallet()
    assert AccountWalletPage(logged_in_driver).is_loaded(), \
        "Account & Wallet page did not load"


# ------------------------------------------------------------------ #
# TS_013 — Navigate to Bulletin Board from side menu                  #
# ------------------------------------------------------------------ #
def test_navigate_to_bulletin_board(logged_in_driver):
    ClubPage(logged_in_driver).click_sidemenu_button()
    SideMenuPage(logged_in_driver).go_to_bulletin_board()
    assert BulletinBoardPage(logged_in_driver).is_loaded(), \
        "Bulletin Board page did not load"


# ------------------------------------------------------------------ #
# TS_014 — Logout returns user to the authentication screen           #
# ------------------------------------------------------------------ #
def test_logout_returns_to_auth_screen(logged_in_driver):
    ClubPage(logged_in_driver).click_sidemenu_button()
    SideMenuPage(logged_in_driver).logout()
    sign_in = SignInPage(logged_in_driver)
    launch = LaunchPage(logged_in_driver)
    on_login = sign_in.is_displayed(sign_in.email_locator, timeout=5)
    on_welcome = launch.is_displayed(launch.signin_locator, timeout=5)
    assert on_login or on_welcome, "Should return to login or welcome screen after logout"
