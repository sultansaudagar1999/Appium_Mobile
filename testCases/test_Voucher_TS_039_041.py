from pageobjects.ClubPage import ClubPage
from pageobjects.SideMenuPage import SideMenuPage
from pageobjects.VoucherPage import VoucherPage


def _navigate_to_voucher(driver):
    ClubPage(driver).click_sidemenu_button()
    SideMenuPage(driver).go_to_my_voucher()


# ------------------------------------------------------------------ #
# TS_039 — My Voucher screen loads with tab layout                    #
# ------------------------------------------------------------------ #
def test_voucher_screen_loads(logged_in_driver):
    _navigate_to_voucher(logged_in_driver)
    assert VoucherPage(logged_in_driver).is_loaded(), \
        "My Voucher screen did not load — tab layout not visible"


# ------------------------------------------------------------------ #
# TS_040 — My Vouchers tab is visible by default                      #
# ------------------------------------------------------------------ #
def test_my_vouchers_tab_visible(logged_in_driver):
    _navigate_to_voucher(logged_in_driver)
    voucher = VoucherPage(logged_in_driver)
    assert voucher.is_loaded(), "My Voucher screen did not load"
    assert voucher.is_displayed(voucher.my_vouchers_tab_locator), \
        "My Vouchers tab not visible"


# ------------------------------------------------------------------ #
# TS_041 — Switching to Check Vouchers tab works                      #
# ------------------------------------------------------------------ #
def test_switch_to_check_vouchers_tab(logged_in_driver):
    _navigate_to_voucher(logged_in_driver)
    voucher = VoucherPage(logged_in_driver)
    assert voucher.is_loaded(), "My Voucher screen did not load"
    voucher.tap_check_vouchers_tab()
    assert voucher.is_check_vouchers_tab_visible(), \
        "Check Vouchers tab not visible after tapping"
