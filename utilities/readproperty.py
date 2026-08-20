import configparser
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_location = os.path.join(base_dir, "..", "configurations", "config.ini")

config = configparser.RawConfigParser()
config.read(file_location)


class ReadConfig:

    @staticmethod
    def get_email():
        return config.get('login', 'email')

    @staticmethod
    def get_login_password():
        return config.get('login', 'password')

    @staticmethod
    def get_device_name():
        return config.get('device', 'device_name')

    @staticmethod
    def get_appium_url():
        return config.get('device', 'appium_url')

    @staticmethod
    def get_app_path():
        return config.get('device', 'app_path')

    @staticmethod
    def get_app_package():
        return config.get('device', 'app_package')

    @staticmethod
    def get_app_activity():
        return config.get('device', 'app_activity')

    @staticmethod
    def get_signup_first_name():
        return config.get('signup', 'first_name')

    @staticmethod
    def get_signup_last_name():
        return config.get('signup', 'last_name')

    @staticmethod
    def get_signup_password():
        return config.get('signup', 'password')
