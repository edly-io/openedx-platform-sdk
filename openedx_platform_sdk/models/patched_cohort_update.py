from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.assignment_type_enum import AssignmentTypeEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedCohortUpdate")


@_attrs_define
class PatchedCohortUpdate:
    """Update payload for a cohort, where every field is optional.

    ``group_id`` is nullable and meaningful when explicitly set to null, which
    unlinks the content group association.

        Attributes:
            id (int | Unset): Identifier of the cohort.
            name (str | Unset): New display name of the cohort.
            assignment_type (AssignmentTypeEnum | Unset): * `manual` - manual
                * `random` - random
            user_count (int | Unset): Number of actively enrolled learners in this cohort.
            user_partition_id (int | None | Unset): Identifier of the content group configuration this cohort is associated
                with.
            group_id (int | None | Unset): Identifier of the content group within the configuration. Send null to unlink.
                Requires user_partition_id when not null.
    """

    id: int | Unset = UNSET
    name: str | Unset = UNSET
    assignment_type: AssignmentTypeEnum | Unset = UNSET
    user_count: int | Unset = UNSET
    user_partition_id: int | None | Unset = UNSET
    group_id: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        assignment_type: str | Unset = UNSET
        if not isinstance(self.assignment_type, Unset):
            assignment_type = self.assignment_type.value

        user_count = self.user_count

        user_partition_id: int | None | Unset
        if isinstance(self.user_partition_id, Unset):
            user_partition_id = UNSET
        else:
            user_partition_id = self.user_partition_id

        group_id: int | None | Unset
        if isinstance(self.group_id, Unset):
            group_id = UNSET
        else:
            group_id = self.group_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if assignment_type is not UNSET:
            field_dict["assignment_type"] = assignment_type
        if user_count is not UNSET:
            field_dict["user_count"] = user_count
        if user_partition_id is not UNSET:
            field_dict["user_partition_id"] = user_partition_id
        if group_id is not UNSET:
            field_dict["group_id"] = group_id

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.id, Unset):
            files.append(("id", (None, str(self.id).encode(), "text/plain")))

        if not isinstance(self.name, Unset):
            files.append(("name", (None, str(self.name).encode(), "text/plain")))

        if not isinstance(self.assignment_type, Unset):
            files.append(("assignment_type", (None, str(self.assignment_type.value).encode(), "text/plain")))

        if not isinstance(self.user_count, Unset):
            files.append(("user_count", (None, str(self.user_count).encode(), "text/plain")))

        if not isinstance(self.user_partition_id, Unset):
            if isinstance(self.user_partition_id, int):
                files.append(("user_partition_id", (None, str(self.user_partition_id).encode(), "text/plain")))
            else:
                files.append(("user_partition_id", (None, str(self.user_partition_id).encode(), "text/plain")))

        if not isinstance(self.group_id, Unset):
            if isinstance(self.group_id, int):
                files.append(("group_id", (None, str(self.group_id).encode(), "text/plain")))
            else:
                files.append(("group_id", (None, str(self.group_id).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        _assignment_type = d.pop("assignment_type", UNSET)
        assignment_type: AssignmentTypeEnum | Unset
        if isinstance(_assignment_type, Unset):
            assignment_type = UNSET
        else:
            assignment_type = AssignmentTypeEnum(_assignment_type)

        user_count = d.pop("user_count", UNSET)

        def _parse_user_partition_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user_partition_id = _parse_user_partition_id(d.pop("user_partition_id", UNSET))

        def _parse_group_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        group_id = _parse_group_id(d.pop("group_id", UNSET))

        patched_cohort_update = cls(
            id=id,
            name=name,
            assignment_type=assignment_type,
            user_count=user_count,
            user_partition_id=user_partition_id,
            group_id=group_id,
        )

        patched_cohort_update.additional_properties = d
        return patched_cohort_update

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
