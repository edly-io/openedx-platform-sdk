from enum import Enum


class V1CoursesPreviousRunLinkUpdateRetrieveView(str, Enum):
    FULL = "full"
    MINIMAL = "minimal"

    def __str__(self) -> str:
        return str(self.value)
