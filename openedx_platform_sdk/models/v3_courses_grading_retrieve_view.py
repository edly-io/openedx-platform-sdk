from enum import Enum


class V3CoursesGradingRetrieveView(str, Enum):
    FULL = "full"

    def __str__(self) -> str:
        return str(self.value)
