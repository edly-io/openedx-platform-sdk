from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.advanced_setting_update_v1 import AdvancedSettingUpdateV1


T = TypeVar("T", bound="PatchedCourseAdvancedSettingsUpdateV1")


@_attrs_define
class PatchedCourseAdvancedSettingsUpdateV1:
    """New values for some of a course's advanced settings, keyed by setting name.

    Settings that authors do not edit are ignored, whatever their entry holds;
    settings the course does not have are ignored once their entry is valid.

    """

    additional_properties: dict[str, AdvancedSettingUpdateV1] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.advanced_setting_update_v1 import AdvancedSettingUpdateV1

        d = dict(src_dict)
        patched_course_advanced_settings_update_v1 = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = AdvancedSettingUpdateV1.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        patched_course_advanced_settings_update_v1.additional_properties = additional_properties
        return patched_course_advanced_settings_update_v1

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> AdvancedSettingUpdateV1:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: AdvancedSettingUpdateV1) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
