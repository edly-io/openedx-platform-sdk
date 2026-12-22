from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="VideoUploadLink")


@_attrs_define
class VideoUploadLink:
    """One created upload slot.

    Attributes:
        file_name (str): Name of the video file, echoed from the request.
        upload_url (str): Short-lived pre-signed URL to PUT the video file to. Expires after 24 hours.
        edx_video_id (str): Identifier assigned to the video. Use it to address the video afterwards.
    """

    file_name: str
    upload_url: str
    edx_video_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file_name = self.file_name

        upload_url = self.upload_url

        edx_video_id = self.edx_video_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "file_name": file_name,
                "upload_url": upload_url,
                "edx_video_id": edx_video_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file_name = d.pop("file_name")

        upload_url = d.pop("upload_url")

        edx_video_id = d.pop("edx_video_id")

        video_upload_link = cls(
            file_name=file_name,
            upload_url=upload_url,
            edx_video_id=edx_video_id,
        )

        video_upload_link.additional_properties = d
        return video_upload_link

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
