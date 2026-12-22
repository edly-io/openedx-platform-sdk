from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LinkUpdateResultV1")


@_attrs_define
class LinkUpdateResultV1:
    """The outcome of changing one link.

    Attributes:
        id (str): Usage key of the component or page holding the link, or the course update id.
        type_ (str): Where the link was found.
        original_url (None | str): The link before the change, or null when it was not recorded.
        new_url (str): The link after the change; the original link when it could not be changed.
        success (bool): Whether the link was changed.
        error_message (None | str): A fixed message when the link could not be changed; otherwise null.
    """

    id: str
    type_: str
    original_url: None | str
    new_url: str
    success: bool
    error_message: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_

        original_url: None | str
        original_url = self.original_url

        new_url = self.new_url

        success = self.success

        error_message: None | str
        error_message = self.error_message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
                "original_url": original_url,
                "new_url": new_url,
                "success": success,
                "error_message": error_message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        type_ = d.pop("type")

        def _parse_original_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        original_url = _parse_original_url(d.pop("original_url"))

        new_url = d.pop("new_url")

        success = d.pop("success")

        def _parse_error_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_message = _parse_error_message(d.pop("error_message"))

        link_update_result_v1 = cls(
            id=id,
            type_=type_,
            original_url=original_url,
            new_url=new_url,
            success=success,
            error_message=error_message,
        )

        link_update_result_v1.additional_properties = d
        return link_update_result_v1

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
