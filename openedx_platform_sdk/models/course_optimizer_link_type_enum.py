from enum import Enum


class CourseOptimizerLinkTypeEnum(str, Enum):
    COURSE_CONTENT = "course_content"
    COURSE_UPDATES = "course_updates"
    CUSTOM_PAGES = "custom_pages"
    HANDOUTS = "handouts"

    def __str__(self) -> str:
        return str(self.value)
