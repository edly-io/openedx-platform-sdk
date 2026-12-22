from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.link_check_previous_run_link_v1 import LinkCheckPreviousRunLinkV1


T = TypeVar("T", bound="LinkCheckReportBlockV1")


@_attrs_define
class LinkCheckReportBlockV1:
    """A component, course update, handouts page or custom page with the links found in it, by kind.

    Attributes:
        id (str): Usage key of the component or page, or the id of the course update.
        display_name (str): Name of the component or page as Studio shows it.
        url (str): Path of the Studio page where the content is edited.
        broken_links (list[str]): Links that could not be reached.
        locked_links (list[str]): Links to Studio content that refused access, such as locked files.
        external_forbidden_links (list[str]): Links to other sites that refused access.
        previous_run_links (list[LinkCheckPreviousRunLinkV1]): Links that point at the previous run of the course.
    """

    id: str
    display_name: str
    url: str
    broken_links: list[str]
    locked_links: list[str]
    external_forbidden_links: list[str]
    previous_run_links: list[LinkCheckPreviousRunLinkV1]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        display_name = self.display_name

        url = self.url

        broken_links = self.broken_links

        locked_links = self.locked_links

        external_forbidden_links = self.external_forbidden_links

        previous_run_links = []
        for previous_run_links_item_data in self.previous_run_links:
            previous_run_links_item = previous_run_links_item_data.to_dict()
            previous_run_links.append(previous_run_links_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "display_name": display_name,
                "url": url,
                "broken_links": broken_links,
                "locked_links": locked_links,
                "external_forbidden_links": external_forbidden_links,
                "previous_run_links": previous_run_links,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.link_check_previous_run_link_v1 import LinkCheckPreviousRunLinkV1

        d = dict(src_dict)
        id = d.pop("id")

        display_name = d.pop("display_name")

        url = d.pop("url")

        broken_links = cast(list[str], d.pop("broken_links"))

        locked_links = cast(list[str], d.pop("locked_links"))

        external_forbidden_links = cast(list[str], d.pop("external_forbidden_links"))

        previous_run_links = []
        _previous_run_links = d.pop("previous_run_links")
        for previous_run_links_item_data in _previous_run_links:
            previous_run_links_item = LinkCheckPreviousRunLinkV1.from_dict(previous_run_links_item_data)

            previous_run_links.append(previous_run_links_item)

        link_check_report_block_v1 = cls(
            id=id,
            display_name=display_name,
            url=url,
            broken_links=broken_links,
            locked_links=locked_links,
            external_forbidden_links=external_forbidden_links,
            previous_run_links=previous_run_links,
        )

        link_check_report_block_v1.additional_properties = d
        return link_check_report_block_v1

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
