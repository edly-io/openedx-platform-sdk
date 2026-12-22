from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="VideoUsageLocation")


@_attrs_define
class VideoUsageLocation:
    """One video component of the course that plays the video.

    Attributes:
        display_location (str): Where the component sits, as '<subsection> - <unit> / <component>' display names. A
            subsection or unit with no display name set appears as 'None', and a component with none as 'Video'. The
            subsection part is empty for a unit that is in no subsection.
        url (str): Studio address of the unit holding the component, anchored at the component: '/container/<unit usage
            key>#<component usage key>'.
    """

    display_location: str
    url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        display_location = self.display_location

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "display_location": display_location,
                "url": url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        display_location = d.pop("display_location")

        url = d.pop("url")

        video_usage_location = cls(
            display_location=display_location,
            url=url,
        )

        video_usage_location.additional_properties = d
        return video_usage_location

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
