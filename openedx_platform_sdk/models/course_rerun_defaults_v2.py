from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CourseRerunDefaultsV2")


@_attrs_define
class CourseRerunDefaultsV2:
    """The values Studio fills in when an author starts a rerun of a course.

    Attributes:
        allow_unicode_course_id (bool): Whether this site accepts characters outside ASCII in the organization, number
            and run of a new course.
        display_name (None | str): Name of the course, which the rerun starts with, or null when the course has none.
        number (str): Course number of the course, which the rerun keeps.
        org (str): Organization of the course, which the rerun keeps.
        run (str): Run of the course. The rerun needs a different one.
    """

    allow_unicode_course_id: bool
    display_name: None | str
    number: str
    org: str
    run: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allow_unicode_course_id = self.allow_unicode_course_id

        display_name: None | str
        display_name = self.display_name

        number = self.number

        org = self.org

        run = self.run

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "allow_unicode_course_id": allow_unicode_course_id,
                "display_name": display_name,
                "number": number,
                "org": org,
                "run": run,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allow_unicode_course_id = d.pop("allow_unicode_course_id")

        def _parse_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display_name = _parse_display_name(d.pop("display_name"))

        number = d.pop("number")

        org = d.pop("org")

        run = d.pop("run")

        course_rerun_defaults_v2 = cls(
            allow_unicode_course_id=allow_unicode_course_id,
            display_name=display_name,
            number=number,
            org=org,
            run=run,
        )

        course_rerun_defaults_v2.additional_properties = d
        return course_rerun_defaults_v2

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
