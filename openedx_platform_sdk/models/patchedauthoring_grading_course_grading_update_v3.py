from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.authoring_grading_grace_period_update_v3 import AuthoringGradingGracePeriodUpdateV3
    from ..models.authoring_grading_grader_update_v3 import AuthoringGradingGraderUpdateV3
    from ..models.patchedauthoring_grading_course_grading_update_v3_grade_cutoffs import (
        PatchedauthoringGradingCourseGradingUpdateV3GradeCutoffs,
    )


T = TypeVar("T", bound="PatchedauthoringGradingCourseGradingUpdateV3")


@_attrs_define
class PatchedauthoringGradingCourseGradingUpdateV3:
    """A change to a course's grading policy.

    Every field is optional, and a field left out keeps its stored value.

        Attributes:
            graders (list[AuthoringGradingGraderUpdateV3] | Unset): Replaces every assignment type, in the order given.
            grade_cutoffs (PatchedauthoringGradingCourseGradingUpdateV3GradeCutoffs | Unset): Lowest score, from 0 to 1,
                that earns each letter grade, keyed by the grade's name.
            grace_period (AuthoringGradingGracePeriodUpdateV3 | None | Unset): Grace period after each due date. Null leaves
                the stored grace period unchanged; a grace period cannot be removed here.
            minimum_grade_credit (float | None | Unset): Lowest course score, from 0 to 1, that earns course credit. Null
                leaves it unchanged.
    """

    graders: list[AuthoringGradingGraderUpdateV3] | Unset = UNSET
    grade_cutoffs: PatchedauthoringGradingCourseGradingUpdateV3GradeCutoffs | Unset = UNSET
    grace_period: AuthoringGradingGracePeriodUpdateV3 | None | Unset = UNSET
    minimum_grade_credit: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.authoring_grading_grace_period_update_v3 import AuthoringGradingGracePeriodUpdateV3

        graders: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.graders, Unset):
            graders = []
            for graders_item_data in self.graders:
                graders_item = graders_item_data.to_dict()
                graders.append(graders_item)

        grade_cutoffs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.grade_cutoffs, Unset):
            grade_cutoffs = self.grade_cutoffs.to_dict() if not isinstance(self.grade_cutoffs, dict) else dict(self.grade_cutoffs)

        grace_period: dict[str, Any] | None | Unset
        if isinstance(self.grace_period, Unset):
            grace_period = UNSET
        elif isinstance(self.grace_period, AuthoringGradingGracePeriodUpdateV3):
            grace_period = self.grace_period.to_dict()
        else:
            grace_period = self.grace_period

        minimum_grade_credit: float | None | Unset
        if isinstance(self.minimum_grade_credit, Unset):
            minimum_grade_credit = UNSET
        else:
            minimum_grade_credit = self.minimum_grade_credit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if graders is not UNSET:
            field_dict["graders"] = graders
        if grade_cutoffs is not UNSET:
            field_dict["grade_cutoffs"] = grade_cutoffs
        if grace_period is not UNSET:
            field_dict["grace_period"] = grace_period
        if minimum_grade_credit is not UNSET:
            field_dict["minimum_grade_credit"] = minimum_grade_credit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.authoring_grading_grace_period_update_v3 import AuthoringGradingGracePeriodUpdateV3
        from ..models.authoring_grading_grader_update_v3 import AuthoringGradingGraderUpdateV3
        from ..models.patchedauthoring_grading_course_grading_update_v3_grade_cutoffs import (
            PatchedauthoringGradingCourseGradingUpdateV3GradeCutoffs,
        )

        d = dict(src_dict)
        _graders = d.pop("graders", UNSET)
        graders: list[AuthoringGradingGraderUpdateV3] | Unset = UNSET
        if _graders is not UNSET:
            graders = []
            for graders_item_data in _graders:
                graders_item = AuthoringGradingGraderUpdateV3.from_dict(graders_item_data)

                graders.append(graders_item)

        _grade_cutoffs = d.pop("grade_cutoffs", UNSET)
        grade_cutoffs: PatchedauthoringGradingCourseGradingUpdateV3GradeCutoffs | Unset
        if isinstance(_grade_cutoffs, Unset):
            grade_cutoffs = UNSET
        else:
            grade_cutoffs = PatchedauthoringGradingCourseGradingUpdateV3GradeCutoffs.from_dict(_grade_cutoffs)

        def _parse_grace_period(data: object) -> AuthoringGradingGracePeriodUpdateV3 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                grace_period_type_1 = AuthoringGradingGracePeriodUpdateV3.from_dict(data)

                return grace_period_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AuthoringGradingGracePeriodUpdateV3 | None | Unset, data)

        grace_period = _parse_grace_period(d.pop("grace_period", UNSET))

        def _parse_minimum_grade_credit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        minimum_grade_credit = _parse_minimum_grade_credit(d.pop("minimum_grade_credit", UNSET))

        patchedauthoring_grading_course_grading_update_v3 = cls(
            graders=graders,
            grade_cutoffs=grade_cutoffs,
            grace_period=grace_period,
            minimum_grade_credit=minimum_grade_credit,
        )

        patchedauthoring_grading_course_grading_update_v3.additional_properties = d
        return patchedauthoring_grading_course_grading_update_v3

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
