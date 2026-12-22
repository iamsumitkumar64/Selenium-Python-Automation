from function.google_auth import GoogleAuthFunction
from helper.enum.language_enum import Language
import time

class GoogleAuthProcess:
    def __init__(self, driver):
        self.googleAuthFunction = GoogleAuthFunction(driver)

    def process(self, language: Language = Language.ENGLISH):
        self.googleAuthFunction.select_language(language)
        self.googleAuthFunction.click_sign_in_with_google()
        self.googleAuthFunction.switch_to_google_popup()
        self.googleAuthFunction.enter_email()
        self.googleAuthFunction.enter_password()
        self.googleAuthFunction.switch_to_main_window()

    def logout(self):
        self.googleAuthFunction.click_profile()
        self.googleAuthFunction.click_logout()