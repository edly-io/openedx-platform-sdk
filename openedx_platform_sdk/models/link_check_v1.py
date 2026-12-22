from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.course_optimizer_status_enum import CourseOptimizerStatusEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.link_check_report_v1 import LinkCheckReportV1


T = TypeVar("T", bound="LinkCheckV1")


@_attrs_define
class LinkCheckV1:
    """The latest link check of a course that the requester may see.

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
        created_at (datetime.datetime | None): When the run was queued, or null when there is no run.
        error (None | str): A fixed message when the run failed or was canceled with an error recorded; otherwise null.
        output (LinkCheckReportV1 | None | Unset): Only with view=full: the links the run flagged, or null unless the
            run succeeded.
    """

    status: CourseOptimizerStatusEnum
    created_at: datetime.datetime | None
    error: None | str
    output: LinkCheckReportV1 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.link_check_report_v1 import LinkCheckReportV1

        status = self.status.value

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        error: None | str
        error = self.error

        output: dict[str, Any] | None | Unset
        if isinstance(self.output, Unset):
            output = UNSET
        elif isinstance(self.output, LinkCheckReportV1):
            output = self.output.to_dict()
        else:
            output = self.output

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "created_at": created_at,
                "error": error,
            }
        )
        if output is not UNSET:
            field_dict["output"] = output

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.link_check_report_v1 import LinkCheckReportV1

        d = dict(src_dict)
        status = CourseOptimizerStatusEnum(d.pop("status"))

        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)

                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("created_at"))

        def _parse_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error = _parse_error(d.pop("error"))

        def _parse_output(data: object) -> LinkCheckReportV1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                output_type_1 = LinkCheckReportV1.from_dict(data)

                return output_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinkCheckReportV1 | None | Unset, data)

        output = _parse_output(d.pop("output", UNSET))

        link_check_v1 = cls(
            status=status,
            created_at=created_at,
            error=error,
            output=output,
        )

        link_check_v1.additional_properties = d
        return link_check_v1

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
