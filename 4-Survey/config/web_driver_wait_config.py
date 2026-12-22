from selenium.webdriver.support.ui import WebDriverWait
from config.env_config import EnvConfig
import time

class WebDriverWaitConfig:
    def __init__(self, driver):
        self.driver = driver
        self._wait = WebDriverWait(
            self.driver,
            EnvConfig.get_generic_driver_wait() or 10
        )

    def wait(self, condition, locator=None):
        time.sleep(.1)

        if locator is not None:
            condition = condition(locator)

        return self._wait.until(condition)