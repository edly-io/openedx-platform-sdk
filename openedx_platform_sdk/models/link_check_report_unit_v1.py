from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.link_check_report_block_v1 import LinkCheckReportBlockV1


T = TypeVar("T", bound="LinkCheckReportUnitV1")


@_attrs_define
class LinkCheckReportUnitV1:
    """A unit holding components with flagged links.

    Attributes:
        id (str): Usage key of the unit.
        display_name (str): Name of the unit as Studio shows it.
        blocks (list[LinkCheckReportBlockV1]): Components of the unit with flagged links.
    """

    id: str
    display_name: str
    blocks: list[LinkCheckReportBlockV1]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        display_name = self.display_name

        blocks = []
        for blocks_item_data in self.blocks:
            blocks_item = blocks_item_data.to_dict()
            blocks.append(blocks_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "display_name": display_name,
                "blocks": blocks,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.link_check_report_block_v1 import LinkCheckReportBlockV1

        d = dict(src_dict)
        id = d.pop("id")

        display_name = d.pop("display_name")

        blocks = []
        _blocks = d.pop("blocks")
        for blocks_item_data in _blocks:
            blocks_item = LinkCheckReportBlockV1.from_dict(blocks_item_data)

            blocks.append(blocks_item)

        link_check_report_unit_v1 = cls(
            id=id,
            display_name=display_name,
            blocks=blocks,
        )

        link_check_report_unit_v1.additional_properties = d
        return link_check_report_unit_v1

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
