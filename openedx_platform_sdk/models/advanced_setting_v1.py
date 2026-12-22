from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AdvancedSettingV1")


@_attrs_define
class AdvancedSettingV1:
    """One advanced setting of a course, as Studio presents it for editing.

    Attributes:
        value (Any): Current value of the setting. Its type depends on the setting.
        display_name (str): Name of the setting as Studio shows it.
        help_ (None | str): Text explaining what the setting does, or null when the setting has none.
        deprecated (bool): Whether the setting is deprecated.
        hide_on_enabled_publisher (bool): Whether Studio hides the setting when the course is managed by a publishing
            service.
    """

    value: Any
    display_name: str
    help_: None | str
    deprecated: bool
    hide_on_enabled_publisher: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        display_name = self.display_name

        help_: None | str
        help_ = self.help_

        deprecated = self.deprecated

        hide_on_enabled_publisher = self.hide_on_enabled_publisher

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "value": value,
                "display_name": display_name,
                "help": help_,
                "deprecated": deprecated,
                "hide_on_enabled_publisher": hide_on_enabled_publisher,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value")

        display_name = d.pop("display_name")

        def _parse_help_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        help_ = _parse_help_(d.pop("help"))

        deprecated = d.pop("deprecated")

        hide_on_enabled_publisher = d.pop("hide_on_enabled_publisher")

        advanced_setting_v1 = cls(
            value=value,
            display_name=display_name,
            help_=help_,
            deprecated=deprecated,
            hide_on_enabled_publisher=hide_on_enabled_publisher,
        )

        advanced_setting_v1.additional_properties = d
        return advanced_setting_v1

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
