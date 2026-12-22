from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.authoring_grading_course_grading_v3_grade_cutoffs_type_0 import (
        AuthoringGradingCourseGradingV3GradeCutoffsType0,
    )
    from ..models.authoring_grading_grace_period_v3 import AuthoringGradingGracePeriodV3
    from ..models.authoring_grading_grader_v3 import AuthoringGradingGraderV3


T = TypeVar("T", bound="AuthoringGradingCourseGradingV3")


@_attrs_define
class AuthoringGradingCourseGradingV3:
    """The grading policy of a course.

    Attributes:
        graders (list[AuthoringGradingGraderV3]): The assignment types, in stored order.
        grade_cutoffs (AuthoringGradingCourseGradingV3GradeCutoffsType0 | None): Lowest score, from 0 to 1, that earns
            each letter grade, keyed by the grade's name. The cutoffs, or a single cutoff, are null when the policy was
            stored that way.
        grace_period (AuthoringGradingGracePeriodV3 | None): Grace period after each due date, or null when the course
            has none.
        minimum_grade_credit (float | None): Lowest course score, from 0 to 1, that earns course credit, or null when
            none is set.
    """

    graders: list[AuthoringGradingGraderV3]
    grade_cutoffs: AuthoringGradingCourseGradingV3GradeCutoffsType0 | None
    grace_period: AuthoringGradingGracePeriodV3 | None
    minimum_grade_credit: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.authoring_grading_course_grading_v3_grade_cutoffs_type_0 import (
            AuthoringGradingCourseGradingV3GradeCutoffsType0,
        )
        from ..models.authoring_grading_grace_period_v3 import AuthoringGradingGracePeriodV3

        graders = []
        for graders_item_data in self.graders:
            graders_item = graders_item_data.to_dict()
            graders.append(graders_item)

        grade_cutoffs: dict[str, Any] | None
        if isinstance(self.grade_cutoffs, AuthoringGradingCourseGradingV3GradeCutoffsType0):
            grade_cutoffs = self.grade_cutoffs.to_dict()
        else:
            grade_cutoffs = self.grade_cutoffs

        grace_period: dict[str, Any] | None
        if isinstance(self.grace_period, AuthoringGradingGracePeriodV3):
            grace_period = self.grace_period.to_dict()
        else:
            grace_period = self.grace_period

        minimum_grade_credit: float | None
        minimum_grade_credit = self.minimum_grade_credit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "graders": graders,
                "grade_cutoffs": grade_cutoffs,
                "grace_period": grace_period,
                "minimum_grade_credit": minimum_grade_credit,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.authoring_grading_course_grading_v3_grade_cutoffs_type_0 import (
            AuthoringGradingCourseGradingV3GradeCutoffsType0,
        )
        from ..models.authoring_grading_grace_period_v3 import AuthoringGradingGracePeriodV3
        from ..models.authoring_grading_grader_v3 import AuthoringGradingGraderV3

        d = dict(src_dict)
        graders = []
        _graders = d.pop("graders")
        for graders_item_data in _graders:
            graders_item = AuthoringGradingGraderV3.from_dict(graders_item_data)

            graders.append(graders_item)

        def _parse_grade_cutoffs(data: object) -> AuthoringGradingCourseGradingV3GradeCutoffsType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                grade_cutoffs_type_0 = AuthoringGradingCourseGradingV3GradeCutoffsType0.from_dict(data)

                return grade_cutoffs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AuthoringGradingCourseGradingV3GradeCutoffsType0 | None, data)

        grade_cutoffs = _parse_grade_cutoffs(d.pop("grade_cutoffs"))

        def _parse_grace_period(data: object) -> AuthoringGradingGracePeriodV3 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                grace_period_type_1 = AuthoringGradingGracePeriodV3.from_dict(data)

                return grace_period_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AuthoringGradingGracePeriodV3 | None, data)

        grace_period = _parse_grace_period(d.pop("grace_period"))

        def _parse_minimum_grade_credit(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        minimum_grade_credit = _parse_minimum_grade_credit(d.pop("minimum_grade_credit"))

        authoring_grading_course_grading_v3 = cls(
            graders=graders,
            grade_cutoffs=grade_cutoffs,
            grace_period=grace_period,
            minimum_grade_credit=minimum_grade_credit,
        )

        authoring_grading_course_grading_v3.additional_properties = d
        return authoring_grading_course_grading_v3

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
