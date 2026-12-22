from dotenv import load_dotenv
import os

load_dotenv()

class EnvConfig:
    @staticmethod
    def get_web_page_url():
        return os.getenv("WEB_PAGE_URL")

    @staticmethod
    def get_generic_driver_wait():
        return int(os.getenv("GENERIC_DRIVER_WAIT", 10))  # Default to 10 seconds if not set

    @staticmethod
    def get_browser_restrict_environment():
        return os.getenv("BROWSER_RESTRICT_ENVIRONMENT", "False").lower() == "true"  # Default to False if not set

    @staticmethod
    def get_google_email():
        return os.getenv("GOOGLE_EMAIL")

    @staticmethod
    def get_google_password():
        return os.getenv("GOOGLE_PASSWORD")

    @staticmethod
    def get_selenium_grid_url():
        return os.getenv("SELENIUM_GRID_URL")