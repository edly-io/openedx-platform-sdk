from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.advanced_setting_v1 import AdvancedSettingV1


T = TypeVar("T", bound="CourseAdvancedSettingsV1")


@_attrs_define
class CourseAdvancedSettingsV1:
    """A course's advanced settings, keyed by setting name in the order the course declares them."""

    additional_properties: dict[str, AdvancedSettingV1] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.advanced_setting_v1 import AdvancedSettingV1

        d = dict(src_dict)
        course_advanced_settings_v1 = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = AdvancedSettingV1.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        course_advanced_settings_v1.additional_properties = additional_properties
        return course_advanced_settings_v1

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> AdvancedSettingV1:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: AdvancedSettingV1) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
