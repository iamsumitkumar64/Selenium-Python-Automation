from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from config.web_driver_wait_config import WebDriverWaitConfig
from helper.enum.sort_column_enum import SortColumn
from helper.enum.table_limit_enum import TableLimit
from object.questions import QuestionsObject

class QuestionsFunction:
    def __init__(self, driver):
        self.driver = driver
        self.questionsObjects = QuestionsObject()
        self.wait = WebDriverWaitConfig(driver)

    def navigate_to_questions(self):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.QuestionsNavLink).click()
        self.wait.wait(EC.url_contains(self.questionsObjects.QuestionsUrlPart))
        self.driver.refresh()

    def click_create(self):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.CreateButton).click()

    def select_question_type(self, type_name):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.QuestionTypeDropdown).click()
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.question_type_option(type_name)).click()

    def enter_abbreviation(self, abbreviation):
        abbr_input = self.wait.wait(EC.visibility_of_element_located, self.questionsObjects.AbbreviationInput)
        abbr_input.clear()
        abbr_input.send_keys(abbreviation)

    def enter_question(self, question_text):
        question_input = self.wait.wait(EC.visibility_of_element_located, self.questionsObjects.QuestionTextarea)
        question_input.clear()
        question_input.send_keys(question_text)

    def submit_create(self):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.SubmitCreateButton).click()
        self.wait.wait(EC.invisibility_of_element_located, self.questionsObjects.ModalBackdrop)

    def search_question(self, query):
        search_input = self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.SearchInput)
        search_input.click()
        search_input.send_keys(Keys.CONTROL + "a")
        search_input.send_keys(Keys.BACKSPACE)
        search_input.send_keys(query)

    def clear_search(self):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.SearchClearButton).click()

    def filter_by_type(self, type_name):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.TypeFilterDropdown).click()
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.question_type_option(type_name)).click()

    def filter_by_abbreviation(self, abbreviation):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.AbbreviationFilterDropdown).click()
        abbr_search = self.wait.wait(EC.visibility_of_element_located, self.questionsObjects.AbbreviationSearchInput)
        abbr_search.clear()
        abbr_search.send_keys(abbreviation)
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.question_type_option(abbreviation)).click()
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.AbbreviationBackdrop).click()

    def clear_filters(self):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.ClearFiltersButton).click()

    def toggle_show_deleted(self):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.ShowDeletedToggle).click()

    def select_rows_per_page(self, limit: TableLimit = TableLimit.TEN):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.RowsPerPageDropdown).click()
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.rows_per_page_option(limit)).click()

    def go_to_next_page(self):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.NextPageButton).click()

    def go_to_previous_page(self):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.PreviousPageButton).click()

    def sort_by(self, column: SortColumn, clicks: int = 1):
        for _ in range(clicks):
            self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.sort_button(column)).click()

    def is_question_visible(self, text):
        return self.wait.wait(EC.visibility_of_element_located, self.questionsObjects.table_row_by_text(text)) is not None

    def click_edit_first_row(self):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.FirstRowEditButton).click()

    def submit_edit(self):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.SubmitEditButton).click()
        self.wait.wait(EC.invisibility_of_element_located, self.questionsObjects.ModalBackdrop)

    def click_delete_first_row(self):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.FirstRowDeleteButton).click()

    def confirm_delete(self):
        self.wait.wait(EC.element_to_be_clickable, self.questionsObjects.ConfirmDeleteButton).click()
        self.wait.wait(EC.invisibility_of_element_located, self.questionsObjects.ModalBackdrop)
