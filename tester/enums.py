from enum import StrEnum, auto

class IndicatorChars(StrEnum):
    PASS = "*"
    FAIL = "x"

class Status(StrEnum):
    SUCCESS = auto()
    FAIL = auto()
