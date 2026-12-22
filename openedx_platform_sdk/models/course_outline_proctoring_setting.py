from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CourseOutlineProctoringSetting")


@_attrs_define
class CourseOutlineProctoringSetting:
    """The stored advanced setting a proctoring problem was found in.

    Attributes:
        deprecated (bool): Whether the setting is deprecated.
        display_name (str): Name of the setting shown to authors.
        help_ (str): Help text shown to authors for the setting.
        hide_on_enabled_publisher (bool): Whether the setting is hidden when an external course publisher is enabled.
        value (str): The setting's stored value.
    """

    deprecated: bool
    display_name: str
    help_: str
    hide_on_enabled_publisher: bool
    value: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deprecated = self.deprecated

        display_name = self.display_name

        help_ = self.help_

        hide_on_enabled_publisher = self.hide_on_enabled_publisher

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deprecated": deprecated,
                "display_name": display_name,
                "help": help_,
                "hide_on_enabled_publisher": hide_on_enabled_publisher,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        deprecated = d.pop("deprecated")

        display_name = d.pop("display_name")

        help_ = d.pop("help")

        hide_on_enabled_publisher = d.pop("hide_on_enabled_publisher")

        value = d.pop("value")

        course_outline_proctoring_setting = cls(
            deprecated=deprecated,
            display_name=display_name,
            help_=help_,
            hide_on_enabled_publisher=hide_on_enabled_publisher,
            value=value,
        )

        course_outline_proctoring_setting.additional_properties = d
        return course_outline_proctoring_setting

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
