from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CourseOutlineFullDiscussionsSettings")


@_attrs_define
class CourseOutlineFullDiscussionsSettings:
    """The course's discussion settings as stored, plus discussion_configuration_url, the address of the discussion
    configuration page. A course that was never configured carries enable_in_context, enable_graded_units and
    unit_level_visibility. A configured course may also carry provider_type, provider, posting_restrictions and an
    object of settings named after its provider.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        course_outline_full_discussions_settings = cls()

        course_outline_full_discussions_settings.additional_properties = d
        return course_outline_full_discussions_settings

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
