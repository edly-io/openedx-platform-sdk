from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PatchedauthoringGradingCourseGradingUpdateV3GradeCutoffs")


@_attrs_define
class PatchedauthoringGradingCourseGradingUpdateV3GradeCutoffs:
    """Lowest score, from 0 to 1, that earns each letter grade, keyed by the grade's name."""

    additional_properties: dict[str, float] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        patchedauthoring_grading_course_grading_update_v3_grade_cutoffs = cls()

        patchedauthoring_grading_course_grading_update_v3_grade_cutoffs.additional_properties = d
        return patchedauthoring_grading_course_grading_update_v3_grade_cutoffs

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> float:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: float) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
