from data.question_data import QuestionData
from function.questions import QuestionsFunction
from helper.enum.sort_column_enum import SortColumn
from helper.enum.table_limit_enum import TableLimit
from model.question_model import QuestionModel
import time

class QuestionsProcess:
    def __init__(self, driver):
        self.questionsFunction = QuestionsFunction(driver)

    def process(self, question: QuestionModel | None = None):
        question = question or QuestionData.get_question_data()

        # Create
        self.questionsFunction.navigate_to_questions()
        self.questionsFunction.click_create()
        self.questionsFunction.select_question_type(question.question_type)
        self.questionsFunction.enter_abbreviation(question.abbreviation)
        self.questionsFunction.enter_question(question.question_text)
        self.questionsFunction.submit_create()

        # Search & Filters
        self.questionsFunction.search_question(question.abbreviation)
        is_visible = self.questionsFunction.is_question_visible(question.abbreviation)
        time.sleep(1)
        self.questionsFunction.clear_search()
        time.sleep(1)
        self.questionsFunction.filter_by_type(question.question_type)
        time.sleep(1)
        self.questionsFunction.clear_filters()
        time.sleep(1)
        self.questionsFunction.filter_by_abbreviation(question.abbreviation)
        time.sleep(1)
        self.questionsFunction.clear_filters()
        time.sleep(1)
        self.questionsFunction.toggle_show_deleted()
        time.sleep(1)
        self.questionsFunction.toggle_show_deleted()
        time.sleep(1)

        # Sorting (asc -> desc -> reset)
        self.questionsFunction.sort_by(SortColumn.NAME, clicks=3)
        time.sleep(1)
        self.questionsFunction.sort_by(SortColumn.TYPE, clicks=3)
        time.sleep(1)
        self.questionsFunction.sort_by(SortColumn.ABBREVIATION, clicks=3)
        time.sleep(1)
        self.questionsFunction.sort_by(SortColumn.MODIFIED, clicks=3)
        time.sleep(1)

        # Pagination
        self.questionsFunction.select_rows_per_page(TableLimit.TWENTY_FIVE)
        time.sleep(1)
        self.questionsFunction.go_to_next_page()
        time.sleep(1)
        self.questionsFunction.go_to_previous_page()

        # Edit
        updated_question = QuestionData.get_question_data(question.question_type)
        time.sleep(1)
        self.questionsFunction.search_question(question.abbreviation)
        time.sleep(1)
        self.questionsFunction.is_question_visible(question.abbreviation)
        time.sleep(1)
        self.questionsFunction.click_edit_first_row()
        time.sleep(1)
        self.questionsFunction.enter_question(updated_question.question_text)
        time.sleep(1)
        self.questionsFunction.submit_edit()
        time.sleep(1)

        # Delete
        self.questionsFunction.search_question(question.abbreviation)
        self.questionsFunction.is_question_visible(question.abbreviation)
        self.questionsFunction.click_delete_first_row()
        self.questionsFunction.confirm_delete()

        return is_visible
