from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AuthoringGradingGracePeriodV3")


@_attrs_define
class AuthoringGradingGracePeriodV3:
    """How long after a due date a submission is still accepted.

    Attributes:
        hours (int): Whole hours, with whole days counted as 24 hours.
        minutes (int): Minutes beyond the whole hours.
        seconds (int): Seconds beyond the whole minutes.
    """

    hours: int
    minutes: int
    seconds: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hours = self.hours

        minutes = self.minutes

        seconds = self.seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hours": hours,
                "minutes": minutes,
                "seconds": seconds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hours = d.pop("hours")

        minutes = d.pop("minutes")

        seconds = d.pop("seconds")

        authoring_grading_grace_period_v3 = cls(
            hours=hours,
            minutes=minutes,
            seconds=seconds,
        )

        authoring_grading_grace_period_v3.additional_properties = d
        return authoring_grading_grace_period_v3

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
