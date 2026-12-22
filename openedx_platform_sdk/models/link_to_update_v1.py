from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.course_optimizer_link_type_enum import CourseOptimizerLinkTypeEnum

T = TypeVar("T", bound="LinkToUpdateV1")


@_attrs_define
class LinkToUpdateV1:
    """A link to change so that it points at this run instead of the previous one.

    Attributes:
        url (str): The link as it appears in the content.
        type_ (CourseOptimizerLinkTypeEnum): * `course_content` - course_content
            * `course_updates` - course_updates
            * `handouts` - handouts
            * `custom_pages` - custom_pages
        id (str): Usage key of the component or page holding the link, or the course update id.
    """

    url: str
    type_: CourseOptimizerLinkTypeEnum
    id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        type_ = self.type_.value

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "type": type_,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        type_ = CourseOptimizerLinkTypeEnum(d.pop("type"))

        id = d.pop("id")

        link_to_update_v1 = cls(
            url=url,
            type_=type_,
            id=id,
        )

        link_to_update_v1.additional_properties = d
        return link_to_update_v1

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
