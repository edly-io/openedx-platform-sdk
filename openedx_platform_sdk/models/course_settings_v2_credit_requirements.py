from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.credit_requirement_v2 import CreditRequirementV2


T = TypeVar("T", bound="CourseSettingsV2CreditRequirements")


@_attrs_define
class CourseSettingsV2CreditRequirements:
    """The course's credit requirements grouped by namespace, such as grade or proctored_exam. Returned only with
    view=full, and then only when credit eligibility is on and the course is a credit course.

    """

    additional_properties: dict[str, list[CreditRequirementV2]] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = []
            for additional_property_item_data in prop:
                additional_property_item = additional_property_item_data.to_dict()
                field_dict[prop_name].append(additional_property_item)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.credit_requirement_v2 import CreditRequirementV2

        d = dict(src_dict)
        course_settings_v2_credit_requirements = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = []
            _additional_property = prop_dict
            for additional_property_item_data in _additional_property:
                additional_property_item = CreditRequirementV2.from_dict(additional_property_item_data)

                additional_property.append(additional_property_item)

            additional_properties[prop_name] = additional_property

        course_settings_v2_credit_requirements.additional_properties = additional_properties
        return course_settings_v2_credit_requirements

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> list[CreditRequirementV2]:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: list[CreditRequirementV2]) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
