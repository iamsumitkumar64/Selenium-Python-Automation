from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from config.web_driver_wait_config import WebDriverWaitConfig
from helper.enum.sort_column_enum import SortColumn
from helper.enum.table_limit_enum import TableLimit
from object.surveys import SurveysObject

class SurveysFunction:
    def __init__(self, driver):
        self.driver = driver
        self.surveysObjects = SurveysObject()
        self.wait = WebDriverWaitConfig(driver)

    def navigate_to_surveys(self):
        self.wait.wait(EC.element_to_be_clickable, self.surveysObjects.SurveysNavLink).click()
        self.wait.wait(EC.url_contains(self.surveysObjects.SurveysUrlPart))
        self.driver.refresh()

    def search_survey(self, query):
        search_input = self.wait.wait(EC.element_to_be_clickable, self.surveysObjects.SearchInput)
        search_input.click()
        search_input.send_keys(Keys.CONTROL + "a")
        search_input.send_keys(Keys.BACKSPACE)
        search_input.send_keys(query)

    def clear_search(self):
        self.wait.wait(EC.element_to_be_clickable, self.surveysObjects.SearchClearButton).click()

    def filter_by_type(self, type_name):
        self.wait.wait(EC.element_to_be_clickable, self.surveysObjects.TypeFilterDropdown).click()
        self.wait.wait(EC.element_to_be_clickable, self.surveysObjects.survey_type_option(type_name)).click()

    def filter_by_abbreviation(self, abbreviation):
        self.wait.wait(EC.element_to_be_clickable, self.surveysObjects.AbbreviationFilterDropdown).click()
        abbr_search = self.wait.wait(EC.visibility_of_element_located, self.surveysObjects.AbbreviationSearchInput)
        abbr_search.clear()
        abbr_search.send_keys(abbreviation)
        self.wait.wait(EC.element_to_be_clickable, self.surveysObjects.survey_type_option(abbreviation)).click()
        self.wait.wait(EC.element_to_be_clickable, self.surveysObjects.AbbreviationBackdrop).click()

    def clear_filters(self):
        self.wait.wait(EC.element_to_be_clickable, self.surveysObjects.ClearFiltersButton).click()

    def select_rows_per_page(self, limit: TableLimit = TableLimit.TEN):
        self.wait.wait(EC.element_to_be_clickable, self.surveysObjects.RowsPerPageDropdown).click()
        self.wait.wait(EC.element_to_be_clickable, self.surveysObjects.rows_per_page_option(limit)).click()

    def go_to_next_page(self):
        self.wait.wait(EC.element_to_be_clickable, self.surveysObjects.NextPageButton).click()

    def go_to_previous_page(self):
        self.wait.wait(EC.element_to_be_clickable, self.surveysObjects.PreviousPageButton).click()

    def sort_by(self, column: SortColumn, clicks: int = 1):
        for _ in range(clicks):
            self.wait.wait(EC.element_to_be_clickable, self.surveysObjects.sort_button(column)).click()

    def is_survey_visible(self, text):
        return self.wait.wait(EC.visibility_of_element_located, self.surveysObjects.table_row_by_text(text)) is not None
