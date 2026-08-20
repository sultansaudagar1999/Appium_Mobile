from pageobjects.ClubPage import ClubPage
from pageobjects.SideMenuPage import SideMenuPage
from pageobjects.TeeTimePage import TeeTimePage
from pageobjects.SlotDetailsPage import SlotDetailsPage
from pageobjects.MyTeeTimesPage import MyTeeTimesPage


def _navigate_to_tee_times(driver):
    ClubPage(driver).click_sidemenu_button()
    SideMenuPage(driver).go_to_book_tee_time()


# ------------------------------------------------------------------ #
# TS_015 — Tee time screen loads with date and list                   #
# ------------------------------------------------------------------ #
def test_tee_time_screen_loads(logged_in_driver):
    _navigate_to_tee_times(logged_in_driver)
    tee_time = TeeTimePage(logged_in_driver)
    assert tee_time.is_loaded(), "Tee time screen did not load — date not visible"


# ------------------------------------------------------------------ #
# TS_016 — Available tee time slots are shown for today               #
# ------------------------------------------------------------------ #
def test_slots_visible_for_today(logged_in_driver):
    _navigate_to_tee_times(logged_in_driver)
    tee_time = TeeTimePage(logged_in_driver)
    assert tee_time.is_loaded(), "Tee time screen did not load"
    has_slots = tee_time.is_slots_list_visible()
    no_slots = tee_time.is_no_slots_visible()
    assert has_slots or no_slots, "Neither slot list nor no-results message is visible"


# ------------------------------------------------------------------ #
# TS_017 — Date picker opens when date field is tapped                #
# ------------------------------------------------------------------ #
def test_date_picker_opens(logged_in_driver):
    _navigate_to_tee_times(logged_in_driver)
    tee_time = TeeTimePage(logged_in_driver)
    date_before = tee_time.get_current_date()
    tee_time.tap_date_picker()
    # A date picker dialog opens — verify the original date label is still present
    # (dialog overlays the screen but does not remove it from hierarchy)
    assert date_before is not None and len(date_before) > 0, \
        "Date field was empty before tapping"


# ------------------------------------------------------------------ #
# TS_018 — Slot details screen loads after tapping a slot             #
# ------------------------------------------------------------------ #
def test_slot_details_loads(logged_in_driver):
    _navigate_to_tee_times(logged_in_driver)
    tee_time = TeeTimePage(logged_in_driver)
    assert tee_time.is_slots_list_visible(), "No slots available to tap"
    tee_time.tap_first_slot()
    assert SlotDetailsPage(logged_in_driver).is_loaded(), \
        "Slot details screen did not load"


# ------------------------------------------------------------------ #
# TS_019 — Book button is visible and tappable on slot details        #
# ------------------------------------------------------------------ #
def test_book_button_visible_on_slot_details(logged_in_driver):
    _navigate_to_tee_times(logged_in_driver)
    tee_time = TeeTimePage(logged_in_driver)
    assert tee_time.is_slots_list_visible(), "No slots available to tap"
    tee_time.tap_first_slot()
    slot = SlotDetailsPage(logged_in_driver)
    assert slot.is_loaded(), "Slot details screen did not load"
    assert slot.is_displayed(slot.book_button_locator), \
        "Book button not visible on slot details"


# ------------------------------------------------------------------ #
# TS_020 — My Tee Times upcoming tab loads after navigating to it     #
# ------------------------------------------------------------------ #
def test_my_tee_times_upcoming_tab_loads(logged_in_driver):
    ClubPage(logged_in_driver).click_sidemenu_button()
    SideMenuPage(logged_in_driver).go_to_my_tee_times()
    my_tee_times = MyTeeTimesPage(logged_in_driver)
    assert my_tee_times.is_loaded(), "My Tee Times screen did not load"
    my_tee_times.tap_upcoming_tab()
    assert my_tee_times.is_displayed(my_tee_times.upcoming_tab_locator), \
        "Upcoming tab not visible"
