from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CourseOutlineFullCourseStructure")


@_attrs_define
class CourseOutlineFullCourseStructure:
    """The whole outline down to units, as the Studio outline builder produces it: the course block, whose
    child_info.children holds its sections, and so on down to units and to components placed directly in a section or
    subsection. child_info is an object with category, display_name and children on the course, sections and
    subsections, with children only on other containers, and is absent on units and components. By default each block
    carries the keys that create_xblock_info in cms/djangoapps/contentstore/xblock_storage_handlers/view_handlers.py
    produces. Operators may replace that builder through the OVERRIDE_CREATE_XBLOCK_INFO setting, and several keys
    appear or disappear with configuration, so the exact set of keys on a block is not part of this contract.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        course_outline_full_course_structure = cls()

        course_outline_full_course_structure.additional_properties = d
        return course_outline_full_course_structure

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
