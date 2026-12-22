from enum import Enum


class AssignmentTypeEnum(str, Enum):
    MANUAL = "manual"
    RANDOM = "random"

    def __str__(self) -> str:
        return str(self.value)
