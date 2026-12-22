from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CourseVideoMinimal")


@_attrs_define
class CourseVideoMinimal:
    """One video asset, reduced to the fields that identify it.

    Attributes:
        edx_video_id (str): Identifier of the video.
        client_video_id (str): Original file name the video was uploaded under.
        created (datetime.datetime | None): Time the video record was created.
        duration (float | None): Length of the video in seconds; 0 until the video has been processed.
        status (str): Processing state of the video, in stable English: for example Uploading, In Progress, Ready,
            Failed, YouTube Duplicate.
    """

    edx_video_id: str
    client_video_id: str
    created: datetime.datetime | None
    duration: float | None
    status: str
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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "edx_video_id": edx_video_id,
                "client_video_id": client_video_id,
                "created": created,
                "duration": duration,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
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

        course_video_minimal = cls(
            edx_video_id=edx_video_id,
            client_video_id=client_video_id,
            created=created,
            duration=duration,
            status=status,
        )

        course_video_minimal.additional_properties = d
        return course_video_minimal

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
