from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CourseOutline")


@_attrs_define
class CourseOutline:
    """One block of the course outline, with its children down to the requested depth.

    Attributes:
        id (str): Usage key of the block.
        category (str): Block type: course, chapter (section), sequential (subsection), vertical (unit), another
            container such as split_test, or a component such as problem placed directly in a section or subsection.
        display_name (str): Name of the block shown to authors.
        children_url (str | Unset): Address that returns this block with its children, one level deep. Present instead
            of children on a container the outline opens whose children lie below the requested depth.
        children (list[CourseOutline] | Unset): Child blocks in course order. Present on a container the outline opens
            when its children lie within the requested depth, and empty when it has none. Units and components carry neither
            children nor children_url.
    """

    id: str
    category: str
    display_name: str
    children_url: str | Unset = UNSET
    children: list[CourseOutline] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        category = self.category

        display_name = self.display_name

        children_url = self.children_url

        children: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.children, Unset):
            children = []
            for children_item_data in self.children:
                children_item = children_item_data.to_dict()
                children.append(children_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "category": category,
                "display_name": display_name,
            }
        )
        if children_url is not UNSET:
            field_dict["children_url"] = children_url
        if children is not UNSET:
            field_dict["children"] = children

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        category = d.pop("category")

        display_name = d.pop("display_name")

        children_url = d.pop("children_url", UNSET)

        _children = d.pop("children", UNSET)
        children: list[CourseOutline] | Unset = UNSET
        if _children is not UNSET:
            children = []
            for children_item_data in _children:
                children_item = CourseOutline.from_dict(children_item_data)

                children.append(children_item)

        course_outline = cls(
            id=id,
            category=category,
            display_name=display_name,
            children_url=children_url,
            children=children,
        )

        course_outline.additional_properties = d
        return course_outline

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
