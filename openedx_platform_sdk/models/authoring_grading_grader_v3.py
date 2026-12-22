from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AuthoringGradingGraderV3")


@_attrs_define
class AuthoringGradingGraderV3:
    """One assignment type of a course's grading policy.

    Attributes:
        type_ (None | str): Name of the assignment type, for example Homework, or null when the policy stores none.
        min_count (int): Number of assignments of this type the course expects.
        drop_count (int): Number of lowest-scoring assignments of this type left out of the grade.
        short_label (None | str): Abbreviation shown with the assignment type, for example HW.
        weight (int): Share of the course grade, in percent. The stored fraction is multiplied by 100 and truncated to a
            whole number.
        id (int): Position of the assignment type in the policy, starting at 0.
    """

    type_: None | str
    min_count: int
    drop_count: int
    short_label: None | str
    weight: int
    id: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: None | str
        type_ = self.type_

        min_count = self.min_count

        drop_count = self.drop_count

        short_label: None | str
        short_label = self.short_label

        weight = self.weight

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "min_count": min_count,
                "drop_count": drop_count,
                "short_label": short_label,
                "weight": weight,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_type_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        type_ = _parse_type_(d.pop("type"))

        min_count = d.pop("min_count")

        drop_count = d.pop("drop_count")

        def _parse_short_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        short_label = _parse_short_label(d.pop("short_label"))

        weight = d.pop("weight")

        id = d.pop("id")

        authoring_grading_grader_v3 = cls(
            type_=type_,
            min_count=min_count,
            drop_count=drop_count,
            short_label=short_label,
            weight=weight,
            id=id,
        )

        authoring_grading_grader_v3.additional_properties = d
        return authoring_grading_grader_v3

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
