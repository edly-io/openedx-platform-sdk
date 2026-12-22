from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PrerequisiteCourseV2")


@_attrs_define
class PrerequisiteCourseV2:
    """A course the caller may set as a prerequisite of this course.

    Attributes:
        course_key (str): Key of the course.
        display_name (None | str): Name of the course, or null when it has none.
        lms_link (None | str): Address of the course in the LMS, or null when no LMS address is configured or the course
            key is in the deprecated slash-separated form.
        number (str): Course number as shown to learners.
        org (str): Organization as shown to learners.
        rerun_link (None | str): Studio path of the page that starts a rerun of the course, or null for a slash-
            separated key.
        run (str): Run of the course.
        url (None | str): Studio path of the course, or null for a slash-separated key.
    """

    course_key: str
    display_name: None | str
    lms_link: None | str
    number: str
    org: str
    rerun_link: None | str
    run: str
    url: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        course_key = self.course_key

        display_name: None | str
        display_name = self.display_name

        lms_link: None | str
        lms_link = self.lms_link

        number = self.number

        org = self.org

        rerun_link: None | str
        rerun_link = self.rerun_link

        run = self.run

        url: None | str
        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "course_key": course_key,
                "display_name": display_name,
                "lms_link": lms_link,
                "number": number,
                "org": org,
                "rerun_link": rerun_link,
                "run": run,
                "url": url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        course_key = d.pop("course_key")

        def _parse_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display_name = _parse_display_name(d.pop("display_name"))

        def _parse_lms_link(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        lms_link = _parse_lms_link(d.pop("lms_link"))

        number = d.pop("number")

        org = d.pop("org")

        def _parse_rerun_link(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        rerun_link = _parse_rerun_link(d.pop("rerun_link"))

        run = d.pop("run")

        def _parse_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        url = _parse_url(d.pop("url"))

        prerequisite_course_v2 = cls(
            course_key=course_key,
            display_name=display_name,
            lms_link=lms_link,
            number=number,
            org=org,
            rerun_link=rerun_link,
            run=run,
            url=url,
        )

        prerequisite_course_v2.additional_properties = d
        return prerequisite_course_v2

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
