from pageobjects.ClubPage import ClubPage
from pageobjects.SideMenuPage import SideMenuPage
from pageobjects.MyTeeTimesPage import MyTeeTimesPage
from pageobjects.MyActivitiesPage import MyActivitiesPage


def _open_menu(driver):
    ClubPage(driver).click_sidemenu_button()
    return SideMenuPage(driver)


# ------------------------------------------------------------------ #
# TS_021 — My Tee Times screen loads with all 3 tabs                  #
# ------------------------------------------------------------------ #
def test_my_tee_times_screen_loads(logged_in_driver):
    _open_menu(logged_in_driver).go_to_my_tee_times()
    tee_times = MyTeeTimesPage(logged_in_driver)
    assert tee_times.is_loaded(), "My Tee Times screen did not load"
    assert tee_times.is_all_tabs_visible(), \
        "Not all 3 tabs (Previous, Today, Upcoming) are visible"


# ------------------------------------------------------------------ #
# TS_022 — Navigation between My Tee Times tabs works                 #
# ------------------------------------------------------------------ #
def test_my_tee_times_tab_navigation(logged_in_driver):
    _open_menu(logged_in_driver).go_to_my_tee_times()
    tee_times = MyTeeTimesPage(logged_in_driver)
    assert tee_times.is_loaded(), "My Tee Times screen did not load"

    tee_times.tap_previous_tab()
    assert tee_times.is_displayed(tee_times.previous_tab_locator), \
        "Previous tab not active after tapping"

    tee_times.tap_upcoming_tab()
    assert tee_times.is_displayed(tee_times.upcoming_tab_locator), \
        "Upcoming tab not active after tapping"

    tee_times.tap_today_tab()
    assert tee_times.is_displayed(tee_times.today_tab_locator), \
        "Today tab not active after tapping"


# ------------------------------------------------------------------ #
# TS_023 — My Activities screen loads with all 3 tabs                 #
# ------------------------------------------------------------------ #
def test_my_activities_screen_loads(logged_in_driver):
    _open_menu(logged_in_driver).go_to_my_activities()
    activities = MyActivitiesPage(logged_in_driver)
    assert activities.is_loaded(), "My Activities screen did not load"
    assert activities.is_all_tabs_visible(), \
        "Not all 3 tabs (Previous, Today, Upcoming) are visible"


# ------------------------------------------------------------------ #
# TS_024 — Navigation between My Activities tabs works                #
# ------------------------------------------------------------------ #
def test_my_activities_tab_navigation(logged_in_driver):
    _open_menu(logged_in_driver).go_to_my_activities()
    activities = MyActivitiesPage(logged_in_driver)
    assert activities.is_loaded(), "My Activities screen did not load"

    activities.tap_previous_tab()
    assert activities.is_displayed(activities.previous_tab_locator), \
        "Previous tab not active after tapping"

    activities.tap_upcoming_tab()
    assert activities.is_displayed(activities.upcoming_tab_locator), \
        "Upcoming tab not active after tapping"

    activities.tap_today_tab()
    assert activities.is_displayed(activities.today_tab_locator), \
        "Today tab not active after tapping"
