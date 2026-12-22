from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.authoring_grading_course_grading_read_v3_course_assignment_lists import (
        AuthoringGradingCourseGradingReadV3CourseAssignmentLists,
    )
    from ..models.authoring_grading_course_grading_read_v3_grade_cutoffs_type_0 import (
        AuthoringGradingCourseGradingReadV3GradeCutoffsType0,
    )
    from ..models.authoring_grading_grace_period_v3 import AuthoringGradingGracePeriodV3
    from ..models.authoring_grading_grader_v3 import AuthoringGradingGraderV3


T = TypeVar("T", bound="AuthoringGradingCourseGradingReadV3")


@_attrs_define
class AuthoringGradingCourseGradingReadV3:
    """The grading policy of a course as a read returns it.

    With ``view=full`` the read adds the context the Studio grading page shows
    beside the policy. Those fields are optional: a value that lacks them is
    serialized without them, so one serializer covers both representations.

        Attributes:
            graders (list[AuthoringGradingGraderV3]): The assignment types, in stored order.
            grade_cutoffs (AuthoringGradingCourseGradingReadV3GradeCutoffsType0 | None): Lowest score, from 0 to 1, that
                earns each letter grade, keyed by the grade's name. The cutoffs, or a single cutoff, are null when the policy
                was stored that way.
            grace_period (AuthoringGradingGracePeriodV3 | None): Grace period after each due date, or null when the course
                has none.
            minimum_grade_credit (float | None): Lowest course score, from 0 to 1, that earns course credit, or null when
                none is set.
            course_assignment_lists (AuthoringGradingCourseGradingReadV3CourseAssignmentLists | Unset): For each assignment
                type in use, its graded subsections as '<section> - <subsection>'. Present only with view=full.
            default_grade_designations (list[str] | Unset): Letter grade names offered for new grade cutoffs. Present only
                with view=full.
            is_credit_course (bool | Unset): Whether the course offers course credit. Present only with view=full.
            show_credit_eligibility (bool | Unset): Whether the minimum grade for credit applies: true for a credit course
                when credit eligibility is enabled on the platform. Present only with view=full.
            mfe_proctored_exam_settings_url (str | Unset): Path of the course's proctored exam settings page in the
                authoring app, or an empty string when that page is not available. Present only with view=full.
    """

    graders: list[AuthoringGradingGraderV3]
    grade_cutoffs: AuthoringGradingCourseGradingReadV3GradeCutoffsType0 | None
    grace_period: AuthoringGradingGracePeriodV3 | None
    minimum_grade_credit: float | None
    course_assignment_lists: AuthoringGradingCourseGradingReadV3CourseAssignmentLists | Unset = UNSET
    default_grade_designations: list[str] | Unset = UNSET
    is_credit_course: bool | Unset = UNSET
    show_credit_eligibility: bool | Unset = UNSET
    mfe_proctored_exam_settings_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.authoring_grading_course_grading_read_v3_grade_cutoffs_type_0 import (
            AuthoringGradingCourseGradingReadV3GradeCutoffsType0,
        )
        from ..models.authoring_grading_grace_period_v3 import AuthoringGradingGracePeriodV3

        graders = []
        for graders_item_data in self.graders:
            graders_item = graders_item_data.to_dict()
            graders.append(graders_item)

        grade_cutoffs: dict[str, Any] | None
        if isinstance(self.grade_cutoffs, AuthoringGradingCourseGradingReadV3GradeCutoffsType0):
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

        course_assignment_lists: dict[str, Any] | Unset = UNSET
        if not isinstance(self.course_assignment_lists, Unset):
            course_assignment_lists = self.course_assignment_lists.to_dict() if not isinstance(self.course_assignment_lists, dict) else dict(self.course_assignment_lists)

        default_grade_designations: list[str] | Unset = UNSET
        if not isinstance(self.default_grade_designations, Unset):
            default_grade_designations = self.default_grade_designations

        is_credit_course = self.is_credit_course

        show_credit_eligibility = self.show_credit_eligibility

        mfe_proctored_exam_settings_url = self.mfe_proctored_exam_settings_url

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
        if course_assignment_lists is not UNSET:
            field_dict["course_assignment_lists"] = course_assignment_lists
        if default_grade_designations is not UNSET:
            field_dict["default_grade_designations"] = default_grade_designations
        if is_credit_course is not UNSET:
            field_dict["is_credit_course"] = is_credit_course
        if show_credit_eligibility is not UNSET:
            field_dict["show_credit_eligibility"] = show_credit_eligibility
        if mfe_proctored_exam_settings_url is not UNSET:
            field_dict["mfe_proctored_exam_settings_url"] = mfe_proctored_exam_settings_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.authoring_grading_course_grading_read_v3_course_assignment_lists import (
            AuthoringGradingCourseGradingReadV3CourseAssignmentLists,
        )
        from ..models.authoring_grading_course_grading_read_v3_grade_cutoffs_type_0 import (
            AuthoringGradingCourseGradingReadV3GradeCutoffsType0,
        )
        from ..models.authoring_grading_grace_period_v3 import AuthoringGradingGracePeriodV3
        from ..models.authoring_grading_grader_v3 import AuthoringGradingGraderV3

        d = dict(src_dict)
        graders = []
        _graders = d.pop("graders")
        for graders_item_data in _graders:
            graders_item = AuthoringGradingGraderV3.from_dict(graders_item_data)

            graders.append(graders_item)

        def _parse_grade_cutoffs(data: object) -> AuthoringGradingCourseGradingReadV3GradeCutoffsType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                grade_cutoffs_type_0 = AuthoringGradingCourseGradingReadV3GradeCutoffsType0.from_dict(data)

                return grade_cutoffs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AuthoringGradingCourseGradingReadV3GradeCutoffsType0 | None, data)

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

        _course_assignment_lists = d.pop("course_assignment_lists", UNSET)
        course_assignment_lists: AuthoringGradingCourseGradingReadV3CourseAssignmentLists | Unset
        if isinstance(_course_assignment_lists, Unset):
            course_assignment_lists = UNSET
        else:
            course_assignment_lists = AuthoringGradingCourseGradingReadV3CourseAssignmentLists.from_dict(
                _course_assignment_lists
            )

        default_grade_designations = cast(list[str], d.pop("default_grade_designations", UNSET))

        is_credit_course = d.pop("is_credit_course", UNSET)

        show_credit_eligibility = d.pop("show_credit_eligibility", UNSET)

        mfe_proctored_exam_settings_url = d.pop("mfe_proctored_exam_settings_url", UNSET)

        authoring_grading_course_grading_read_v3 = cls(
            graders=graders,
            grade_cutoffs=grade_cutoffs,
            grace_period=grace_period,
            minimum_grade_credit=minimum_grade_credit,
            course_assignment_lists=course_assignment_lists,
            default_grade_designations=default_grade_designations,
            is_credit_course=is_credit_course,
            show_credit_eligibility=show_credit_eligibility,
            mfe_proctored_exam_settings_url=mfe_proctored_exam_settings_url,
        )

        authoring_grading_course_grading_read_v3.additional_properties = d
        return authoring_grading_course_grading_read_v3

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
