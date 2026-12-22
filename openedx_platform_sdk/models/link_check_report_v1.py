from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.link_check_report_block_v1 import LinkCheckReportBlockV1
    from ..models.link_check_report_section_v1 import LinkCheckReportSectionV1


T = TypeVar("T", bound="LinkCheckReportV1")


@_attrs_define
class LinkCheckReportV1:
    """The links a check flagged, where they were found.

    Course content is reported as sections, subsections, units and components,
    four levels and no more, in course order; only the parts holding flagged
    links appear. Course updates (with the handouts page last) and custom
    pages are listed whether or not they hold any.

        Attributes:
            sections (list[LinkCheckReportSectionV1]): Sections with flagged links, in course order.
            course_updates (list[LinkCheckReportBlockV1]): Course updates and the handouts page, with the links found in
                each.
            custom_pages (list[LinkCheckReportBlockV1]): Custom pages of the course, with the links found in each.
    """

    sections: list[LinkCheckReportSectionV1]
    course_updates: list[LinkCheckReportBlockV1]
    custom_pages: list[LinkCheckReportBlockV1]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sections = []
        for sections_item_data in self.sections:
            sections_item = sections_item_data.to_dict()
            sections.append(sections_item)

        course_updates = []
        for course_updates_item_data in self.course_updates:
            course_updates_item = course_updates_item_data.to_dict()
            course_updates.append(course_updates_item)

        custom_pages = []
        for custom_pages_item_data in self.custom_pages:
            custom_pages_item = custom_pages_item_data.to_dict()
            custom_pages.append(custom_pages_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sections": sections,
                "course_updates": course_updates,
                "custom_pages": custom_pages,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.link_check_report_block_v1 import LinkCheckReportBlockV1
        from ..models.link_check_report_section_v1 import LinkCheckReportSectionV1

        d = dict(src_dict)
        sections = []
        _sections = d.pop("sections")
        for sections_item_data in _sections:
            sections_item = LinkCheckReportSectionV1.from_dict(sections_item_data)

            sections.append(sections_item)

        course_updates = []
        _course_updates = d.pop("course_updates")
        for course_updates_item_data in _course_updates:
            course_updates_item = LinkCheckReportBlockV1.from_dict(course_updates_item_data)

            course_updates.append(course_updates_item)

        custom_pages = []
        _custom_pages = d.pop("custom_pages")
        for custom_pages_item_data in _custom_pages:
            custom_pages_item = LinkCheckReportBlockV1.from_dict(custom_pages_item_data)

            custom_pages.append(custom_pages_item)

        link_check_report_v1 = cls(
            sections=sections,
            course_updates=course_updates,
            custom_pages=custom_pages,
        )

        link_check_report_v1.additional_properties = d
        return link_check_report_v1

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
