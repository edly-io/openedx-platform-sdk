from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.cohort_membership_result_added_item import CohortMembershipResultAddedItem
    from ..models.cohort_membership_result_changed_item import CohortMembershipResultChangedItem


T = TypeVar("T", bound="CohortMembershipResult")


@_attrs_define
class CohortMembershipResult:
    """Outcome of an add-learners request, partitioned by what happened to each entry.

    Attributes:
        added (list[CohortMembershipResultAddedItem]): Learners placed in this cohort who were in no cohort before:
            username and email.
        changed (list[CohortMembershipResultChangedItem]): Learners moved here from another cohort: username, email and
            previous_cohort.
        present (list[str]): Entries already in this cohort.
        unknown (list[str]): Entries matching no user.
        preassigned (list[str]): Email addresses with no account yet, assigned to this cohort when they register.
        invalid (list[str]): Entries that are not valid email addresses.
        not_allowed (list[str]): Entries a site plugin refused to place in or move to this cohort. They stay where they
            were; the other entries are still processed.
    """

    added: list[CohortMembershipResultAddedItem]
    changed: list[CohortMembershipResultChangedItem]
    present: list[str]
    unknown: list[str]
    preassigned: list[str]
    invalid: list[str]
    not_allowed: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        added = []
        for added_item_data in self.added:
            added_item = added_item_data.to_dict()
            added.append(added_item)

        changed = []
        for changed_item_data in self.changed:
            changed_item = changed_item_data.to_dict()
            changed.append(changed_item)

        present = self.present

        unknown = self.unknown

        preassigned = self.preassigned

        invalid = self.invalid

        not_allowed = self.not_allowed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "added": added,
                "changed": changed,
                "present": present,
                "unknown": unknown,
                "preassigned": preassigned,
                "invalid": invalid,
                "not_allowed": not_allowed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cohort_membership_result_added_item import CohortMembershipResultAddedItem
        from ..models.cohort_membership_result_changed_item import CohortMembershipResultChangedItem

        d = dict(src_dict)
        added = []
        _added = d.pop("added")
        for added_item_data in _added:
            added_item = CohortMembershipResultAddedItem.from_dict(added_item_data)

            added.append(added_item)

        changed = []
        _changed = d.pop("changed")
        for changed_item_data in _changed:
            changed_item = CohortMembershipResultChangedItem.from_dict(changed_item_data)

            changed.append(changed_item)

        present = cast(list[str], d.pop("present"))

        unknown = cast(list[str], d.pop("unknown"))

        preassigned = cast(list[str], d.pop("preassigned"))

        invalid = cast(list[str], d.pop("invalid"))

        not_allowed = cast(list[str], d.pop("not_allowed"))

        cohort_membership_result = cls(
            added=added,
            changed=changed,
            present=present,
            unknown=unknown,
            preassigned=preassigned,
            invalid=invalid,
            not_allowed=not_allowed,
        )

        cohort_membership_result.additional_properties = d
        return cohort_membership_result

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
