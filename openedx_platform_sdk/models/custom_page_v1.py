from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.custom_page_v1_settings import CustomPageV1Settings


T = TypeVar("T", bound="CustomPageV1")


@_attrs_define
class CustomPageV1:
    """One custom page of a course: a tab whose content course authors write.

    Attributes:
        type_ (str): Kind of tab, such as progress, wiki or static_tab for a custom page.
        title (None | str): Default name of this kind of tab, or null for kinds without one, such as custom pages.
        is_hideable (bool): Whether course authors may hide the tab from learners.
        is_hidden (bool): Whether the tab is hidden from learners.
        is_movable (bool): Whether course authors may move the tab among the course's tabs.
        course_staff_only (bool): Whether only course staff see the tab.
        name (str): Name of the tab as learners see it; it takes precedence over the title.
        tab_id (str): Identifier of the tab within the course, such as progress or wiki.
        settings (CustomPageV1Settings): The tab's other stored settings, such as the url_slug of a custom page.
        id (str): Usage key of the custom page. Use it to edit the page's content and to order the pages.
    """

    type_: str
    title: None | str
    is_hideable: bool
    is_hidden: bool
    is_movable: bool
    course_staff_only: bool
    name: str
    tab_id: str
    settings: CustomPageV1Settings
    id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        title: None | str
        title = self.title

        is_hideable = self.is_hideable

        is_hidden = self.is_hidden

        is_movable = self.is_movable

        course_staff_only = self.course_staff_only

        name = self.name

        tab_id = self.tab_id

        settings = self.settings.to_dict()

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "title": title,
                "is_hideable": is_hideable,
                "is_hidden": is_hidden,
                "is_movable": is_movable,
                "course_staff_only": course_staff_only,
                "name": name,
                "tab_id": tab_id,
                "settings": settings,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_page_v1_settings import CustomPageV1Settings

        d = dict(src_dict)
        type_ = d.pop("type")

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))

        is_hideable = d.pop("is_hideable")

        is_hidden = d.pop("is_hidden")

        is_movable = d.pop("is_movable")

        course_staff_only = d.pop("course_staff_only")

        name = d.pop("name")

        tab_id = d.pop("tab_id")

        settings = CustomPageV1Settings.from_dict(d.pop("settings"))

        id = d.pop("id")

        custom_page_v1 = cls(
            type_=type_,
            title=title,
            is_hideable=is_hideable,
            is_hidden=is_hidden,
            is_movable=is_movable,
            course_staff_only=course_staff_only,
            name=name,
            tab_id=tab_id,
            settings=settings,
            id=id,
        )

        custom_page_v1.additional_properties = d
        return custom_page_v1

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
