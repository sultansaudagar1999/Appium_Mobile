from pageobjects.LaunchPage import LaunchPage
from pageobjects.SignInPage import SignInPage
from pageobjects.SignUpPage import SignUpPage
from utilities.readproperty import ReadConfig


# ------------------------------------------------------------------ #
# TS_003 — Login with wrong password                                  #
# ------------------------------------------------------------------ #
def test_login_invalid_password(appium_driver):
    launch = LaunchPage(appium_driver)
    launch.click_sign_in()

    sign_in = SignInPage(appium_driver)
    sign_in.enter_email(ReadConfig.get_email())
    sign_in.enter_password("wrongpass000")
    sign_in.click_sign_in()

    assert sign_in.is_still_on_screen(), "Should stay on login screen with wrong password"


# ------------------------------------------------------------------ #
# TS_004 — Login with unregistered email                              #
# ------------------------------------------------------------------ #
def test_login_unregistered_email(appium_driver):
    launch = LaunchPage(appium_driver)
    launch.click_sign_in()

    sign_in = SignInPage(appium_driver)
    sign_in.enter_email("notregistered_xyz@definelabs.in")
    sign_in.enter_password("Test@123")
    sign_in.click_sign_in()

    assert sign_in.is_still_on_screen(), "Should stay on login screen with unregistered email"


# ------------------------------------------------------------------ #
# TS_005 — Signup with already-registered email                       #
# ------------------------------------------------------------------ #
def test_signup_duplicate_email(appium_driver):
    launch = LaunchPage(appium_driver)
    launch.click_sign_up()

    sign_up = SignUpPage(appium_driver)
    assert sign_up.is_signup_screen_displayed(), "Signup screen did not load"

    sign_up.enter_first_name(ReadConfig.get_signup_first_name())
    sign_up.enter_last_name(ReadConfig.get_signup_last_name())
    sign_up.enter_email(ReadConfig.get_email())  # already registered account
    sign_up.enter_password(ReadConfig.get_signup_password())
    sign_up.enter_confirm_password(ReadConfig.get_signup_password())
    sign_up.check_terms()
    sign_up.click_signup()

    assert sign_up.is_still_on_screen(), "Should stay on signup screen with duplicate email"


# ------------------------------------------------------------------ #
# TS_006 — Signup with mismatched confirm password                    #
# ------------------------------------------------------------------ #
def test_signup_password_mismatch(appium_driver):
    launch = LaunchPage(appium_driver)
    launch.click_sign_up()

    sign_up = SignUpPage(appium_driver)
    assert sign_up.is_signup_screen_displayed(), "Signup screen did not load"

    sign_up.enter_first_name(ReadConfig.get_signup_first_name())
    sign_up.enter_last_name(ReadConfig.get_signup_last_name())
    sign_up.enter_email("mismatch_test@definelabs.in")
    sign_up.enter_password("Test@123")
    sign_up.enter_confirm_password("Wrong@456")
    sign_up.check_terms()
    sign_up.click_signup()

    assert sign_up.is_password_mismatch_visible(), \
        "User should remain on signup screen after password mismatch (Toast not detectable on Android 11+)"


# ------------------------------------------------------------------ #
# TS_007 — Signup with password shorter than 6 characters             #
# ------------------------------------------------------------------ #
def test_signup_short_password(appium_driver):
    launch = LaunchPage(appium_driver)
    launch.click_sign_up()

    sign_up = SignUpPage(appium_driver)
    assert sign_up.is_signup_screen_displayed(), "Signup screen did not load"

    sign_up.enter_first_name(ReadConfig.get_signup_first_name())
    sign_up.enter_last_name(ReadConfig.get_signup_last_name())
    sign_up.enter_email("shortpwd_test@definelabs.in")
    sign_up.enter_password("abc")
    sign_up.enter_confirm_password("abc")
    sign_up.check_terms()
    sign_up.click_signup()

    assert sign_up.is_password_short_error_visible(), "Short password validation error should be displayed"


# ------------------------------------------------------------------ #
# TS_008 — Signup without accepting terms and conditions              #
# ------------------------------------------------------------------ #
def test_signup_terms_not_accepted(appium_driver):
    launch = LaunchPage(appium_driver)
    launch.click_sign_up()

    sign_up = SignUpPage(appium_driver)
    assert sign_up.is_signup_screen_displayed(), "Signup screen did not load"

    sign_up.enter_first_name(ReadConfig.get_signup_first_name())
    sign_up.enter_last_name(ReadConfig.get_signup_last_name())
    sign_up.enter_email("terms_test@definelabs.in")
    sign_up.enter_password("Test@123")
    sign_up.enter_confirm_password("Test@123")
    # terms checkbox intentionally skipped
    sign_up.click_signup()

    assert sign_up.is_terms_error_visible(), "Terms and conditions error should be displayed"
