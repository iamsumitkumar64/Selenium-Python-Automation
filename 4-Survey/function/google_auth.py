from selenium.webdriver.support import expected_conditions as EC
from object.google_auth import GoogleAuthObject
from config.web_driver_wait_config import WebDriverWaitConfig
from config.env_config import EnvConfig
from helper.enum.language_enum import Language

class GoogleAuthFunction:
    def __init__(self, driver):
        self.driver = driver
        self.googleAuthObjects = GoogleAuthObject()
        self.wait = WebDriverWaitConfig(driver)
        self.main_window = None

    def select_language(self, language: Language = Language.ENGLISH):
        self.wait.wait(EC.element_to_be_clickable, self.googleAuthObjects.LanguageDropdown).click()
        self.wait.wait(EC.element_to_be_clickable, self.googleAuthObjects.language_option(language)).click()

    def click_sign_in_with_google(self):
        self.main_window = self.driver.current_window_handle
        self.wait.wait(EC.element_to_be_clickable, self.googleAuthObjects.SignInWithGoogle).click()

    def switch_to_google_popup(self):
        self.wait.wait(EC.number_of_windows_to_be(2))
        for handle in self.driver.window_handles:
            if handle != self.main_window:
                self.driver.switch_to.window(handle)
                break

    def enter_email(self):
        email_input = self.wait.wait(EC.visibility_of_element_located, self.googleAuthObjects.EmailInput)
        email_input.clear()
        email_input.send_keys(EnvConfig.get_google_email() or "")
        self.wait.wait(EC.element_to_be_clickable, self.googleAuthObjects.EmailNextButton).click()

    def enter_password(self):
        password_input = self.wait.wait(EC.visibility_of_element_located, self.googleAuthObjects.PasswordInput)
        password_input.clear()
        password_input.send_keys(EnvConfig.get_google_password() or "")
        self.wait.wait(EC.element_to_be_clickable, self.googleAuthObjects.PasswordNextButton).click()

    def switch_to_main_window(self):
        self.wait.wait(EC.number_of_windows_to_be(1))
        self.driver.switch_to.window(self.main_window)

    def click_profile(self):
        self.wait.wait(EC.element_to_be_clickable, self.googleAuthObjects.ProfileIcon).click()

    def click_logout(self):
        self.wait.wait(EC.element_to_be_clickable, self.googleAuthObjects.LogoutMenuItem).click()