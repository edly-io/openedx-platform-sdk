from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CourseOutlineInitialState")


@_attrs_define
class CourseOutlineInitialState:
    """The outline block to scroll to, and the blocks to show expanded with it.

    Attributes:
        locator_to_show (str): Usage key of the block requested with show.
        expanded_locators (list[str]): Usage keys of that block and every block below it, in outline order.
    """

    locator_to_show: str
    expanded_locators: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        locator_to_show = self.locator_to_show

        expanded_locators = self.expanded_locators

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "locator_to_show": locator_to_show,
                "expanded_locators": expanded_locators,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        locator_to_show = d.pop("locator_to_show")

        expanded_locators = cast(list[str], d.pop("expanded_locators"))

        course_outline_initial_state = cls(
            locator_to_show=locator_to_show,
            expanded_locators=expanded_locators,
        )

        course_outline_initial_state.additional_properties = d
        return course_outline_initial_state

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
