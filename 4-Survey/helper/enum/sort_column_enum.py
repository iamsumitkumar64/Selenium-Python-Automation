from enum import Enum

class SortColumn(str, Enum):
    NAME = "Name"
    TYPE = "Type"
    ABBREVIATION = "Abbreviation"
    MODIFIED = "Modified"
