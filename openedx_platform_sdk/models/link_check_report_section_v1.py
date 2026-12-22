from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.link_check_report_subsection_v1 import LinkCheckReportSubsectionV1


T = TypeVar("T", bound="LinkCheckReportSectionV1")


@_attrs_define
class LinkCheckReportSectionV1:
    """A section holding subsections with flagged links.

    Attributes:
        id (str): Usage key of the section.
        display_name (str): Name of the section as Studio shows it.
        subsections (list[LinkCheckReportSubsectionV1]): Subsections of the section with flagged links.
    """

    id: str
    display_name: str
    subsections: list[LinkCheckReportSubsectionV1]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        display_name = self.display_name

        subsections = []
        for subsections_item_data in self.subsections:
            subsections_item = subsections_item_data.to_dict()
            subsections.append(subsections_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "display_name": display_name,
                "subsections": subsections,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.link_check_report_subsection_v1 import LinkCheckReportSubsectionV1

        d = dict(src_dict)
        id = d.pop("id")

        display_name = d.pop("display_name")

        subsections = []
        _subsections = d.pop("subsections")
        for subsections_item_data in _subsections:
            subsections_item = LinkCheckReportSubsectionV1.from_dict(subsections_item_data)

            subsections.append(subsections_item)

        link_check_report_section_v1 = cls(
            id=id,
            display_name=display_name,
            subsections=subsections,
        )

        link_check_report_section_v1.additional_properties = d
        return link_check_report_section_v1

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
