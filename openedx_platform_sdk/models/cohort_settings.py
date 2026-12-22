from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types

T = TypeVar("T", bound="CohortSettings")


@_attrs_define
class CohortSettings:
    """Course-level cohort configuration.

    Attributes:
        id (int | None): Identifier of the stored settings, or null when the course has none stored yet.
        is_cohorted (bool): Whether cohorts are enabled for this course.
    """

    id: int | None
    is_cohorted: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None
        id = self.id

        is_cohorted = self.is_cohorted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "is_cohorted": is_cohorted,
            }
        )

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if isinstance(self.id, int):
            files.append(("id", (None, str(self.id).encode(), "text/plain")))
        else:
            files.append(("id", (None, str(self.id).encode(), "text/plain")))

        files.append(("is_cohorted", (None, str(self.is_cohorted).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        id = _parse_id(d.pop("id"))

        is_cohorted = d.pop("is_cohorted")

        cohort_settings = cls(
            id=id,
            is_cohorted=is_cohorted,
        )

        cohort_settings.additional_properties = d
        return cohort_settings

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
