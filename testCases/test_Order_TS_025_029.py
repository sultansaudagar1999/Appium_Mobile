from pageobjects.ClubPage import ClubPage
from pageobjects.SideMenuPage import SideMenuPage
from pageobjects.OrderPage import OrderPage
from pageobjects.OrderSummaryPage import OrderSummaryPage


def _navigate_to_order(driver):
    ClubPage(driver).click_sidemenu_button()
    SideMenuPage(driver).go_to_order()


# ------------------------------------------------------------------ #
# TS_025 — Food order screen loads                                    #
# ------------------------------------------------------------------ #
def test_order_screen_loads(logged_in_driver):
    _navigate_to_order(logged_in_driver)
    assert OrderPage(logged_in_driver).is_loaded(), \
        "Order screen did not load — category tabs not visible"


# ------------------------------------------------------------------ #
# TS_026 — Category tabs are visible on the order screen              #
# ------------------------------------------------------------------ #
def test_order_category_tabs_visible(logged_in_driver):
    _navigate_to_order(logged_in_driver)
    order = OrderPage(logged_in_driver)
    assert order.is_loaded(), "Order screen did not load"
    assert order.is_category_tabs_visible(), "Category tabs not visible"


# ------------------------------------------------------------------ #
# TS_027 — Adding an item updates the cart count                      #
# ------------------------------------------------------------------ #
def test_add_item_updates_cart(logged_in_driver):
    _navigate_to_order(logged_in_driver)
    order = OrderPage(logged_in_driver)
    assert order.is_loaded(), "Order screen did not load"
    order.tap_first_add_button()
    cart_count = order.get_cart_count()
    assert cart_count != "0", f"Cart count did not update after adding item — got: {cart_count}"


# ------------------------------------------------------------------ #
# TS_028 — Order summary screen loads after tapping overview          #
# ------------------------------------------------------------------ #
def test_order_summary_loads(logged_in_driver):
    _navigate_to_order(logged_in_driver)
    order = OrderPage(logged_in_driver)
    assert order.is_loaded(), "Order screen did not load"
    order.tap_first_add_button()
    order.tap_order_overview()
    assert OrderSummaryPage(logged_in_driver).is_loaded(), \
        "Order summary screen did not load"


# ------------------------------------------------------------------ #
# TS_029 — Total amount is shown on the order summary screen          #
# ------------------------------------------------------------------ #
def test_order_summary_shows_total(logged_in_driver):
    _navigate_to_order(logged_in_driver)
    order = OrderPage(logged_in_driver)
    assert order.is_loaded(), "Order screen did not load"
    order.tap_first_add_button()
    order.tap_order_overview()
    summary = OrderSummaryPage(logged_in_driver)
    assert summary.is_loaded(), "Order summary screen did not load"
    total = summary.get_total()
    assert total and len(total) > 0, "Total amount not shown on order summary"
