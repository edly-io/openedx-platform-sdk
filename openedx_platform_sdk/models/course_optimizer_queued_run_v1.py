from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.course_optimizer_status_enum import CourseOptimizerStatusEnum

T = TypeVar("T", bound="CourseOptimizerQueuedRunV1")


@_attrs_define
class CourseOptimizerQueuedRunV1:
    """The state of a run that has just been queued.

    Attributes:
        status (CourseOptimizerStatusEnum): * `Uninitiated` - Uninitiated
            * `Pending` - Pending
            * `In Progress` - In Progress
            * `Scanning` - Scanning
            * `Updating` - Updating
            * `Succeeded` - Succeeded
            * `Failed` - Failed
            * `Canceled` - Canceled
            * `Retrying` - Retrying
    """

    status: CourseOptimizerStatusEnum
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = CourseOptimizerStatusEnum(d.pop("status"))

        course_optimizer_queued_run_v1 = cls(
            status=status,
        )

        course_optimizer_queued_run_v1.additional_properties = d
        return course_optimizer_queued_run_v1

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
