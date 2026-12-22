from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.video_usage_location import VideoUsageLocation


T = TypeVar("T", bound="CourseVideoUsage")


@_attrs_define
class CourseVideoUsage:
    """The places in a course where one video is used.

    Attributes:
        usage_locations (list[VideoUsageLocation]): One entry per video component that references the video, published
            or not. A component with no parent in the course outline is left out. Empty when no component is listed.
    """

    usage_locations: list[VideoUsageLocation]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        usage_locations = []
        for usage_locations_item_data in self.usage_locations:
            usage_locations_item = usage_locations_item_data.to_dict()
            usage_locations.append(usage_locations_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "usage_locations": usage_locations,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.video_usage_location import VideoUsageLocation

        d = dict(src_dict)
        usage_locations = []
        _usage_locations = d.pop("usage_locations")
        for usage_locations_item_data in _usage_locations:
            usage_locations_item = VideoUsageLocation.from_dict(usage_locations_item_data)

            usage_locations.append(usage_locations_item)

        course_video_usage = cls(
            usage_locations=usage_locations,
        )

        course_video_usage.additional_properties = d
        return course_video_usage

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
