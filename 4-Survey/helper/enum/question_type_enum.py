from enum import Enum

class QuestionType(str, Enum):
    SCALE_1_4 = "Scale 1-4"
    SCALE_1_5 = "Scale 1-5"
    SCALE_1_7 = "Scale 1-7"
    YES_OR_NO = "Yes Or No"
    TRUE_OR_FALSE = "True Or False"
    GOOD_OR_BAD = "Good Or Bad"
    TEXT = "Text"
