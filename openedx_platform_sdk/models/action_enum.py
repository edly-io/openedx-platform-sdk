from enum import Enum


class ActionEnum(str, Enum):
    ALL = "all"
    SINGLE = "single"

    def __str__(self) -> str:
        return str(self.value)
