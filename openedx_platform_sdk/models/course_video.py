from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.course_video_transcript_urls import CourseVideoTranscriptUrls


T = TypeVar("T", bound="CourseVideo")


@_attrs_define
class CourseVideo:
    """One video asset attached to a course.

    Attributes:
        edx_video_id (str): Identifier of the video.
        client_video_id (str): Original file name the video was uploaded under.
        created (datetime.datetime | None): Time the video record was created.
        duration (float | None): Length of the video in seconds; 0 until the video has been processed.
        status (str): Processing state of the video, in stable English: for example Uploading, In Progress, Ready,
            Failed, YouTube Duplicate.
        error_description (None | str): Details of the processing failure, when the video failed to process.
        course_video_image_url (None | str): Thumbnail image URL for this video in this course, or null when none is
            set.
        download_link (str): URL of the desktop MP4 encoding, or an empty string when it is not ready.
        file_size (int): Size of the desktop MP4 encoding in bytes; 0 when it is not ready.
        transcripts (list[str]): Language codes the video has transcripts for.
        transcription_status (str): Transcription state for courses on the current video workflow, in stable English;
            empty for courses still using a course video upload token.
        transcript_urls (CourseVideoTranscriptUrls): Transcript download URL keyed by language code.
    """

    edx_video_id: str
    client_video_id: str
    created: datetime.datetime | None
    duration: float | None
    status: str
    error_description: None | str
    course_video_image_url: None | str
    download_link: str
    file_size: int
    transcripts: list[str]
    transcription_status: str
    transcript_urls: CourseVideoTranscriptUrls
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        edx_video_id = self.edx_video_id

        client_video_id = self.client_video_id

        created: None | str
        if isinstance(self.created, datetime.datetime):
            created = self.created.isoformat()
        else:
            created = self.created

        duration: float | None
        duration = self.duration

        status = self.status

        error_description: None | str
        error_description = self.error_description

        course_video_image_url: None | str
        course_video_image_url = self.course_video_image_url

        download_link = self.download_link

        file_size = self.file_size

        transcripts = self.transcripts

        transcription_status = self.transcription_status

        transcript_urls = self.transcript_urls.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "edx_video_id": edx_video_id,
                "client_video_id": client_video_id,
                "created": created,
                "duration": duration,
                "status": status,
                "error_description": error_description,
                "course_video_image_url": course_video_image_url,
                "download_link": download_link,
                "file_size": file_size,
                "transcripts": transcripts,
                "transcription_status": transcription_status,
                "transcript_urls": transcript_urls,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.course_video_transcript_urls import CourseVideoTranscriptUrls

        d = dict(src_dict)
        edx_video_id = d.pop("edx_video_id")

        client_video_id = d.pop("client_video_id")

        def _parse_created(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_type_0 = datetime.datetime.fromisoformat(data)

                return created_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created = _parse_created(d.pop("created"))

        def _parse_duration(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        duration = _parse_duration(d.pop("duration"))

        status = d.pop("status")

        def _parse_error_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_description = _parse_error_description(d.pop("error_description"))

        def _parse_course_video_image_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        course_video_image_url = _parse_course_video_image_url(d.pop("course_video_image_url"))

        download_link = d.pop("download_link")

        file_size = d.pop("file_size")

        transcripts = cast(list[str], d.pop("transcripts"))

        transcription_status = d.pop("transcription_status")

        transcript_urls = CourseVideoTranscriptUrls.from_dict(d.pop("transcript_urls"))

        course_video = cls(
            edx_video_id=edx_video_id,
            client_video_id=client_video_id,
            created=created,
            duration=duration,
            status=status,
            error_description=error_description,
            course_video_image_url=course_video_image_url,
            download_link=download_link,
            file_size=file_size,
            transcripts=transcripts,
            transcription_status=transcription_status,
            transcript_urls=transcript_urls,
        )

        course_video.additional_properties = d
        return course_video

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
