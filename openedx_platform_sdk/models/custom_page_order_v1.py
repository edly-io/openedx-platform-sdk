from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CustomPageOrderV1")


@_attrs_define
class CustomPageOrderV1:
    """A new order for a course's custom pages.

    Attributes:
        custom_pages (list[str]): Usage keys of the course's custom pages, in the order learners are to see them. Custom
            pages left out keep their current order after the pages listed.
    """

    custom_pages: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        custom_pages = self.custom_pages

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "custom_pages": custom_pages,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        custom_pages = cast(list[str], d.pop("custom_pages"))

        custom_page_order_v1 = cls(
            custom_pages=custom_pages,
        )

        custom_page_order_v1.additional_properties = d
        return custom_page_order_v1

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
