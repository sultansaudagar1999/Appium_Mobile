from pageobjects.ClubPage import ClubPage
from pageobjects.LaunchPage import LaunchPage
from pageobjects.SignInPage import SignInPage
from utilities.readproperty import ReadConfig


def test_login_success(appium_driver):
    launch = LaunchPage(appium_driver)
    launch.click_sign_in()

    sign_in = SignInPage(appium_driver)
    sign_in.enter_email(ReadConfig.get_email())
    sign_in.enter_password(ReadConfig.get_login_password())
    sign_in.click_sign_in()

    club = ClubPage(appium_driver)
    club.click_sidemenu_button()
    assert club.is_logout_visible(), "Logout button not visible — login may have failed"
