from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.video_archive_file import VideoArchiveFile


T = TypeVar("T", bound="VideoArchiveRequest")


@_attrs_define
class VideoArchiveRequest:
    """The videos to bundle into one archive.

    Expects the parsed ``course_key`` of the course in its context.

        Attributes:
            files (list[VideoArchiveFile]): The videos to include, in archive order. An empty list gives an empty archive.
    """

    files: list[VideoArchiveFile]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        files = []
        for files_item_data in self.files:
            files_item = files_item_data.to_dict()
            files.append(files_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "files": files,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.video_archive_file import VideoArchiveFile

        d = dict(src_dict)
        files = []
        _files = d.pop("files")
        for files_item_data in _files:
            files_item = VideoArchiveFile.from_dict(files_item_data)

            files.append(files_item)

        video_archive_request = cls(
            files=files,
        )

        video_archive_request.additional_properties = d
        return video_archive_request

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
