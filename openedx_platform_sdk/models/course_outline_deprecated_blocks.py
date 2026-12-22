from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CourseOutlineDeprecatedBlocks")


@_attrs_define
class CourseOutlineDeprecatedBlocks:
    """Blocks of deprecated types that the course still uses.

    Attributes:
        deprecated_enabled_block_types (list[str]): Deprecated block types enabled in the course's advanced settings.
        blocks (list[list[None | str]]): One pair per block of a deprecated type: the Studio address of the unit holding
            it, then the block's name, null when it has none.
        advance_settings_url (str): Studio address of the course's advanced settings.
    """

    deprecated_enabled_block_types: list[str]
    blocks: list[list[None | str]]
    advance_settings_url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deprecated_enabled_block_types = self.deprecated_enabled_block_types

        blocks = []
        for blocks_item_data in self.blocks:
            blocks_item = []
            for blocks_item_item_data in blocks_item_data:
                blocks_item_item: None | str
                blocks_item_item = blocks_item_item_data
                blocks_item.append(blocks_item_item)

            blocks.append(blocks_item)

        advance_settings_url = self.advance_settings_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deprecated_enabled_block_types": deprecated_enabled_block_types,
                "blocks": blocks,
                "advance_settings_url": advance_settings_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        deprecated_enabled_block_types = cast(list[str], d.pop("deprecated_enabled_block_types"))

        blocks = []
        _blocks = d.pop("blocks")
        for blocks_item_data in _blocks:
            blocks_item = []
            _blocks_item = blocks_item_data
            for blocks_item_item_data in _blocks_item:

                def _parse_blocks_item_item(data: object) -> None | str:
                    if data is None:
                        return data
                    return cast(None | str, data)

                blocks_item_item = _parse_blocks_item_item(blocks_item_item_data)

                blocks_item.append(blocks_item_item)

            blocks.append(blocks_item)

        advance_settings_url = d.pop("advance_settings_url")

        course_outline_deprecated_blocks = cls(
            deprecated_enabled_block_types=deprecated_enabled_block_types,
            blocks=blocks,
            advance_settings_url=advance_settings_url,
        )

        course_outline_deprecated_blocks.additional_properties = d
        return course_outline_deprecated_blocks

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
