from enum import Enum


class VideoUploadContentTypeEnum(str, Enum):
    VIDEOMP4 = "video/mp4"
    VIDEOQUICKTIME = "video/quicktime"

    def __str__(self) -> str:
        return str(self.value)
