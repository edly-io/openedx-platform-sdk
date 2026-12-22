from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LinkCheckPreviousRunLinkV1")


@_attrs_define
class LinkCheckPreviousRunLinkV1:
    """A link to the previous run of the course, and whether it now points at this run.

    Attributes:
        original_link (str): The link as it points at the previous run.
        is_updated (bool): Whether the link has been changed to point at this run.
        updated_link (None | str): The link as it points at this run, or null when it has not been changed.
    """

    original_link: str
    is_updated: bool
    updated_link: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        original_link = self.original_link

        is_updated = self.is_updated

        updated_link: None | str
        updated_link = self.updated_link

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "original_link": original_link,
                "is_updated": is_updated,
                "updated_link": updated_link,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        original_link = d.pop("original_link")

        is_updated = d.pop("is_updated")

        def _parse_updated_link(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        updated_link = _parse_updated_link(d.pop("updated_link"))

        link_check_previous_run_link_v1 = cls(
            original_link=original_link,
            is_updated=is_updated,
            updated_link=updated_link,
        )

        link_check_previous_run_link_v1.additional_properties = d
        return link_check_previous_run_link_v1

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
