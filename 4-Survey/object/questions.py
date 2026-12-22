from enum import Enum
from selenium.webdriver.common.by import By

class QuestionsObject:
    QuestionsUrlPart = "/questions"
    QuestionsNavLink = (By.XPATH, "//div[contains(@class, 'navlink_button__zEo7q') and .//*[normalize-space()='Questions']]")
    CreateButton = (By.XPATH, "//div[normalize-space()='Create']")
    SearchInput = (By.XPATH, "//input[@placeholder='Search by question or abbreviation']")
    SearchClearButton = (By.XPATH, "//button[contains(@class, 'search_cancel-icon__HQIbE')]")
    TypeFilterDropdown = (By.XPATH, "//div[@id='mui-component-select-type']")
    AbbreviationFilterDropdown = (By.XPATH, "//div[@data-test-id='filter-abbreviation-questions']")
    AbbreviationSearchInput = (By.XPATH, "//input[@placeholder='Abbreviation']")
    ClearFiltersButton = (By.XPATH, "//button[normalize-space()='Clear']")
    ShowDeletedToggle = (By.XPATH, "//span[normalize-space()='Show deleted']")
    RowsPerPageDropdown = (By.XPATH, "//div[contains(text(),'10')]")
    PreviousPageButton = (By.XPATH, "//span[@aria-label='Go to the previous page']")
    NextPageButton = (By.XPATH, "//span[@aria-label='Go to the next page']")
    FirstRowEditButton = (By.XPATH, "//tbody/tr[1]/td[6]/div[1]/button[1]")
    FirstRowDeleteButton = (By.XPATH, "//tbody/tr[1]/td[6]/div[1]/button[2]")
    ModalBackdrop = (By.XPATH, "//div[contains(@class, 'MuiBackdrop-root')]")
    AbbreviationBackdrop = (By.XPATH, "//div[contains(@class, 'autocomplete-filter_auto-complete-popper__b0kKE')]//div[contains(@class, 'MuiBackdrop-root')]")
    QuestionTypeDropdown = (By.XPATH, "//div[@role='dialog']//div[@id='create-question-question-type-select']")
    AbbreviationInput = (By.XPATH, "//div[@role='dialog']//label[normalize-space()='Abbreviation']/following::input[1]")
    QuestionTextarea = (By.XPATH, "//div[@role='dialog']//label[normalize-space()='Question']/following::textarea[1]")
    CancelButton = (By.XPATH, "//div[@role='dialog']//button[normalize-space()='CANCEL']")
    SubmitCreateButton = (By.XPATH, "//button[@class='MuiButtonBase-root MuiButton-root MuiButton-text MuiButton-textPrimary MuiButton-sizeMedium MuiButton-textSizeMedium MuiButton-colorPrimary MuiButton-root MuiButton-text MuiButton-textPrimary MuiButton-sizeMedium MuiButton-textSizeMedium MuiButton-colorPrimary css-15zm1do']")
    SubmitEditButton = (By.XPATH, "//div[@role='dialog']//button[normalize-space()='SAVE' or normalize-space()='Save']")
    ConfirmDeleteButton = (By.XPATH, "//button[normalize-space()='Delete']")

    @staticmethod
    def question_type_option(type_name):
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
