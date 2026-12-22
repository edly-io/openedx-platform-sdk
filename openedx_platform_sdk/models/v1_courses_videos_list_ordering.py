from enum import Enum


class V1CoursesVideosListOrdering(str, Enum):
    CLIENT_VIDEO_ID = "client_video_id"
    CREATED = "created"
    DURATION = "duration"
    EDX_VIDEO_ID = "edx_video_id"
    VALUE_0 = "-client_video_id"
    VALUE_1 = "-created"
    VALUE_2 = "-duration"
    VALUE_3 = "-edx_video_id"

    def __str__(self) -> str:
        return str(self.value)
