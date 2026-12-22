from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.video_upload_content_type_enum import VideoUploadContentTypeEnum

T = TypeVar("T", bound="VideoUploadFile")


@_attrs_define
class VideoUploadFile:
    """One requested upload slot: the file the caller intends to PUT.

    Attributes:
        file_name (str): Name of the video file being uploaded. ASCII characters only.
        content_type (VideoUploadContentTypeEnum): * `video/mp4` - video/mp4
            * `video/quicktime` - video/quicktime
    """

    file_name: str
    content_type: VideoUploadContentTypeEnum
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file_name = self.file_name

        content_type = self.content_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "file_name": file_name,
                "content_type": content_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file_name = d.pop("file_name")

        content_type = VideoUploadContentTypeEnum(d.pop("content_type"))

        video_upload_file = cls(
            file_name=file_name,
            content_type=content_type,
        )

        video_upload_file.additional_properties = d
        return video_upload_file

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
