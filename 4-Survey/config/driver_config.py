from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from config.env_config import EnvConfig

class DriverConfig:
    driver = None

    @classmethod
    def get_driver(cls):
        options = Options()

        if EnvConfig.get_browser_restrict_environment() == True:
            options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-gpu")
            options.add_argument("--window-size=1920,1080")

        if cls.driver is None:
            grid_url = EnvConfig.get_selenium_grid_url()
            if grid_url:
                cls.driver = webdriver.Remote(command_executor=grid_url, options=options)
            else:
                cls.driver = webdriver.Chrome(options=options)
            cls.driver.maximize_window()

        return cls.driver

    @classmethod
    def quit_driver(cls):
        if cls.driver:
            cls.driver.quit()
            cls.driver = None