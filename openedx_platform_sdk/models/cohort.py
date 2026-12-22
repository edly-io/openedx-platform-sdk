from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.assignment_type_enum import AssignmentTypeEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="Cohort")


@_attrs_define
class Cohort:
    """Representation of a single cohort within a course.

    ``CourseUserGroup`` carries the name and membership, while the assignment
    type and content-group association live on related models, so the fields
    are declared explicitly rather than derived from one model.

        Attributes:
            id (int): Identifier of the cohort.
            name (str): Display name of the cohort.
            assignment_type (AssignmentTypeEnum): * `manual` - manual
                * `random` - random
            user_count (int): Number of actively enrolled learners in this cohort.
            user_partition_id (int | None | Unset): Identifier of the content group configuration this cohort is associated
                with.
            group_id (int | None | Unset): Identifier of the content group within the configuration. Send null to unlink.
                Requires user_partition_id when not null.
    """

    id: int
    name: str
    assignment_type: AssignmentTypeEnum
    user_count: int
    user_partition_id: int | None | Unset = UNSET
    group_id: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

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
        field_dict.update(
            {
                "id": id,
                "name": name,
                "assignment_type": assignment_type,
                "user_count": user_count,
            }
        )
        if user_partition_id is not UNSET:
            field_dict["user_partition_id"] = user_partition_id
        if group_id is not UNSET:
            field_dict["group_id"] = group_id

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("id", (None, str(self.id).encode(), "text/plain")))

        files.append(("name", (None, str(self.name).encode(), "text/plain")))

        files.append(("assignment_type", (None, str(self.assignment_type.value).encode(), "text/plain")))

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
        id = d.pop("id")

        name = d.pop("name")

        assignment_type = AssignmentTypeEnum(d.pop("assignment_type"))

        user_count = d.pop("user_count")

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

        cohort = cls(
            id=id,
            name=name,
            assignment_type=assignment_type,
            user_count=user_count,
            user_partition_id=user_partition_id,
            group_id=group_id,
        )

        cohort.additional_properties = d
        return cohort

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
