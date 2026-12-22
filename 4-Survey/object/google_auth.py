from enum import Enum
from selenium.webdriver.common.by import By

class GoogleAuthObject:
    LanguageDropdown = (By.XPATH, "//div[@role='combobox']")
    SignInWithGoogle = (By.XPATH, "//p[@class='MuiTypography-root MuiTypography-paragraphMd css-9uht4d']")
    EmailInput = (By.ID, "identifierId")
    EmailNextButton = (By.ID, "identifierNext")
    PasswordInput = (By.NAME, "Passwd")
    PasswordNextButton = (By.ID, "passwordNext")
    ProfileIcon = (By.CSS_SELECTOR, "svg[aria-label='Profile']")
    LogoutMenuItem = (By.XPATH, "//li[@role='menuitem']")

    @staticmethod
    def language_option(language):
        value = language.value if isinstance(language, Enum) else language
        return (By.XPATH, f"//li[contains(@class, 'select-language_language-option__isbx6') and normalize-space()='{value}']")
