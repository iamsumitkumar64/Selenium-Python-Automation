import os
from config.driver_config import DriverConfig
from config.env_config import EnvConfig
from process.google_auth import GoogleAuthProcess
from process.questions import QuestionsProcess
from process.surveys import SurveysProcess
import time

class TestSurvey:
    def __init__(self):
        self.driver = DriverConfig.get_driver()
        self.driver.get(EnvConfig.get_web_page_url() or '')

    def test_survey(self):
        googleAuthProcess = GoogleAuthProcess(self.driver)
        googleAuthProcess.process()

        questionsProcess = QuestionsProcess(self.driver)
        questionsProcess.process()

        surveysProcess = SurveysProcess(self.driver)
        surveysProcess.process()

        googleAuthProcess.logout()

if __name__ == "__main__":
    test = TestSurvey()
    try:
        test.test_survey()
        time.sleep(3)
    finally:
        DriverConfig.quit_driver()