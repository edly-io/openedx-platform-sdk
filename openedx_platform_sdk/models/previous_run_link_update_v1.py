from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.course_optimizer_status_enum import CourseOptimizerStatusEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.link_update_result_v1 import LinkUpdateResultV1


T = TypeVar("T", bound="PreviousRunLinkUpdateV1")


@_attrs_define
class PreviousRunLinkUpdateV1:
    """The latest update of links to the previous run that the requester may see.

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
        results (list[LinkUpdateResultV1] | Unset): Only with view=full: the outcome of each link of a run that
            succeeded; empty otherwise.
    """

    status: CourseOptimizerStatusEnum
    results: list[LinkUpdateResultV1] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = []
            for results_item_data in self.results:
                results_item = results_item_data.to_dict()
                results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.link_update_result_v1 import LinkUpdateResultV1

        d = dict(src_dict)
        status = CourseOptimizerStatusEnum(d.pop("status"))

        _results = d.pop("results", UNSET)
        results: list[LinkUpdateResultV1] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = LinkUpdateResultV1.from_dict(results_item_data)

                results.append(results_item)

        previous_run_link_update_v1 = cls(
            status=status,
            results=results,
        )

        previous_run_link_update_v1.additional_properties = d
        return previous_run_link_update_v1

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
