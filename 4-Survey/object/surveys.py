from enum import Enum
from selenium.webdriver.common.by import By

class SurveysObject:
    SurveysUrlPart = "/surveys"
    SurveysNavLink = (By.XPATH, "//div[contains(@class, 'navlink_button__zEo7q') and .//*[normalize-space()='Surveys']]")
    SearchInput = (By.XPATH, "//input[@placeholder='Search by survey']")
    SearchClearButton = (By.XPATH, "//button[contains(@class, 'search_cancel-icon__HQIbE')]")
    TypeFilterDropdown = (By.XPATH, "//div[@id='mui-component-select-type']")
    AbbreviationFilterDropdown = (By.XPATH, "//div[contains(@class, 'autocomplete-filter_filter-chip__gHGN7')]")
    AbbreviationSearchInput = (By.XPATH, "//input[@placeholder='Abbreviation']")
    ClearFiltersButton = (By.XPATH, "//button[normalize-space()='Clear']")
    RowsPerPageDropdown = (By.XPATH, "//div[contains(text(),'10')]")
    PreviousPageButton = (By.XPATH, "//span[@aria-label='Go to the previous page']")
    NextPageButton = (By.XPATH, "//span[@aria-label='Go to the next page']")
    AbbreviationBackdrop = (By.XPATH, "//div[contains(@class, 'autocomplete-filter_auto-complete-popper__b0kKE')]//div[contains(@class, 'MuiBackdrop-root')]")

    @staticmethod
    def survey_type_option(type_name):
        value = type_name.value if isinstance(type_name, Enum) else type_name
        return (By.XPATH, f"//ul[@role='listbox']//li[contains(normalize-space(), '{value}')]")

    @staticmethod
    def rows_per_page_option(limit):
        value = limit.value if isinstance(limit, Enum) else limit
        return (By.XPATH, f"//li[normalize-space()='{value}']")

    @staticmethod
    def sort_button(column):
        col_val = column.value if isinstance(column, Enum) else column
        return (By.XPATH, f"//th[contains(., '{col_val}')]//span[contains(@class, 'MuiTableSortLabel-root')]")

    @staticmethod
    def table_row_by_text(text):
        return (By.XPATH, f"//table//tbody//tr[contains(., '{text}')]")
