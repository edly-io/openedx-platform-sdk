from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.course_enrollment import CourseEnrollment


T = TypeVar("T", bound="PaginatedCourseEnrollmentList")


@_attrs_define
class PaginatedCourseEnrollmentList:
    """
    Attributes:
        next_ (None | str):  Example: http://api.example.org/accounts/?page=4.
        previous (None | str):  Example: http://api.example.org/accounts/?page=2.
        count (int):  Example: 123.
        num_pages (int): Number of pages the results are divided into. Example: 13.
        current_page (int): Number of the page returned, starting at 1. Example: 4.
        start (int): Zero-based index of the first result on this page. Example: 30.
        results (list[CourseEnrollment]):
    """

    next_: None | str
    previous: None | str
    count: int
    num_pages: int
    current_page: int
    start: int
    results: list[CourseEnrollment]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        next_: None | str
        next_ = self.next_

        previous: None | str
        previous = self.previous

        count = self.count

        num_pages = self.num_pages

        current_page = self.current_page

        start = self.start

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "next": next_,
                "previous": previous,
                "count": count,
                "num_pages": num_pages,
                "current_page": current_page,
                "start": start,
                "results": results,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.course_enrollment import CourseEnrollment

        d = dict(src_dict)

        def _parse_next_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_ = _parse_next_(d.pop("next"))

        def _parse_previous(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        previous = _parse_previous(d.pop("previous"))

        count = d.pop("count")

        num_pages = d.pop("num_pages")

        current_page = d.pop("current_page")

        start = d.pop("start")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = CourseEnrollment.from_dict(results_item_data)

            results.append(results_item)

        paginated_course_enrollment_list = cls(
            next_=next_,
            previous=previous,
            count=count,
            num_pages=num_pages,
            current_page=current_page,
            start=start,
            results=results,
        )

        paginated_course_enrollment_list.additional_properties = d
        return paginated_course_enrollment_list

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
