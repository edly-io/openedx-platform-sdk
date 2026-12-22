from enum import Enum


class V1CoursesLinkCheckRetrieveView(str, Enum):
    FULL = "full"
    MINIMAL = "minimal"

    def __str__(self) -> str:
        return str(self.value)
