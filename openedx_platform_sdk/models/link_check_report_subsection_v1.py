from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.link_check_report_unit_v1 import LinkCheckReportUnitV1


T = TypeVar("T", bound="LinkCheckReportSubsectionV1")


@_attrs_define
class LinkCheckReportSubsectionV1:
    """A subsection holding units with flagged links.

    Attributes:
        id (str): Usage key of the subsection.
        display_name (str): Name of the subsection as Studio shows it.
        units (list[LinkCheckReportUnitV1]): Units of the subsection with flagged links.
    """

    id: str
    display_name: str
    units: list[LinkCheckReportUnitV1]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        display_name = self.display_name

        units = []
        for units_item_data in self.units:
            units_item = units_item_data.to_dict()
            units.append(units_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "display_name": display_name,
                "units": units,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.link_check_report_unit_v1 import LinkCheckReportUnitV1

        d = dict(src_dict)
        id = d.pop("id")

        display_name = d.pop("display_name")

        units = []
        _units = d.pop("units")
        for units_item_data in _units:
            units_item = LinkCheckReportUnitV1.from_dict(units_item_data)

            units.append(units_item)

        link_check_report_subsection_v1 = cls(
            id=id,
            display_name=display_name,
            units=units,
        )

        link_check_report_subsection_v1.additional_properties = d
        return link_check_report_subsection_v1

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
