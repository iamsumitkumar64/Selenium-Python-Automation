import time
from function.surveys import SurveysFunction
from helper.enum.sort_column_enum import SortColumn
from helper.enum.survey_type_enum import SurveyType
from helper.enum.table_limit_enum import TableLimit

class SurveysProcess:
    def __init__(self, driver):
        self.surveysFunction = SurveysFunction(driver)

    def process(self, search_text: str = "SAAS", survey_type: SurveyType = SurveyType.SSAC):
        self.surveysFunction.navigate_to_surveys()

        # Search & Filters
        self.surveysFunction.search_survey(search_text)
        is_visible = self.surveysFunction.is_survey_visible(search_text)
        time.sleep(1)
        self.surveysFunction.clear_search()
        time.sleep(1)
        self.surveysFunction.filter_by_type(survey_type)
        time.sleep(1)
        self.surveysFunction.clear_filters()
        time.sleep(1)
        self.surveysFunction.filter_by_abbreviation(search_text)
        time.sleep(1)
        self.surveysFunction.clear_filters()
        time.sleep(1)

        # Sorting (asc -> desc -> reset)
        self.surveysFunction.sort_by(SortColumn.NAME, clicks=3)
        time.sleep(1)
        self.surveysFunction.sort_by(SortColumn.ABBREVIATION, clicks=3)
        time.sleep(1)
        self.surveysFunction.sort_by(SortColumn.MODIFIED, clicks=3)
        time.sleep(1)

        # Pagination
        self.surveysFunction.select_rows_per_page(TableLimit.TWENTY_FIVE)
        time.sleep(1)
        self.surveysFunction.go_to_next_page()
        time.sleep(1)
        self.surveysFunction.go_to_previous_page()

        return is_visible
