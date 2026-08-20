import time
from pageobjects.LaunchPage import LaunchPage
from pageobjects.SignUpPage import SignUpPage
from pageobjects.ClubPage import ClubPage
from utilities.readproperty import ReadConfig


def test_signup_success(appium_driver):
    unique_email = f"testuser_{int(time.time())}@definelabs.in"

    launch = LaunchPage(appium_driver)
    launch.click_sign_up()

    sign_up = SignUpPage(appium_driver)
    assert sign_up.is_signup_screen_displayed(), "Sign Up screen did not load"

    sign_up.enter_first_name(ReadConfig.get_signup_first_name())
    sign_up.enter_last_name(ReadConfig.get_signup_last_name())
    sign_up.enter_email(unique_email)
    sign_up.enter_password(ReadConfig.get_signup_password())
    sign_up.enter_confirm_password(ReadConfig.get_signup_password())
    sign_up.check_terms()
    sign_up.click_signup()

    club = ClubPage(appium_driver)
    club.click_sidemenu_button()
    assert club.is_logout_visible(), "Logout button not visible — signup may have failed"
