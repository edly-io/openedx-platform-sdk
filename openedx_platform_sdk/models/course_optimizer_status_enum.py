from enum import Enum


class CourseOptimizerStatusEnum(str, Enum):
    CANCELED = "Canceled"
    FAILED = "Failed"
    IN_PROGRESS = "In Progress"
    PENDING = "Pending"
    RETRYING = "Retrying"
    SCANNING = "Scanning"
    SUCCEEDED = "Succeeded"
    UNINITIATED = "Uninitiated"
    UPDATING = "Updating"

    def __str__(self) -> str:
        return str(self.value)
