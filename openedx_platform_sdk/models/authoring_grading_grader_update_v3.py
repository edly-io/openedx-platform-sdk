from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuthoringGradingGraderUpdateV3")


@_attrs_define
class AuthoringGradingGraderUpdateV3:
    """One assignment type in a grading policy update.

    Attributes:
        type_ (str): Name of the assignment type, for example Homework.
        min_count (int | Unset): Number of assignments of this type the course expects. Defaults to 0.
        drop_count (int | Unset): Number of lowest-scoring assignments of this type left out of the grade. Defaults to
            0.
        short_label (None | str | Unset): Abbreviation shown with the assignment type, for example HW.
        weight (int | Unset): Share of the course grade, in percent. Defaults to 0.
        id (int | Unset): Ignored: a grader's position in the list is its id. Accepted so that graders read from this
            endpoint can be sent back unchanged.
    """

    type_: str
    min_count: int | Unset = UNSET
    drop_count: int | Unset = UNSET
    short_label: None | str | Unset = UNSET
    weight: int | Unset = UNSET
    id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        min_count = self.min_count

        drop_count = self.drop_count

        short_label: None | str | Unset
        if isinstance(self.short_label, Unset):
            short_label = UNSET
        else:
            short_label = self.short_label

        weight = self.weight

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if min_count is not UNSET:
            field_dict["min_count"] = min_count
        if drop_count is not UNSET:
            field_dict["drop_count"] = drop_count
        if short_label is not UNSET:
            field_dict["short_label"] = short_label
        if weight is not UNSET:
            field_dict["weight"] = weight
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        min_count = d.pop("min_count", UNSET)

        drop_count = d.pop("drop_count", UNSET)

        def _parse_short_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        short_label = _parse_short_label(d.pop("short_label", UNSET))

        weight = d.pop("weight", UNSET)

        id = d.pop("id", UNSET)

        authoring_grading_grader_update_v3 = cls(
            type_=type_,
            min_count=min_count,
            drop_count=drop_count,
            short_label=short_label,
            weight=weight,
            id=id,
        )

        authoring_grading_grader_update_v3.additional_properties = d
        return authoring_grading_grader_update_v3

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
