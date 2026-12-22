from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.course_outline_proctoring_setting import CourseOutlineProctoringSetting


T = TypeVar("T", bound="CourseOutlineProctoringError")


@_attrs_define
class CourseOutlineProctoringError:
    """A problem found in the course's stored proctoring settings.

    Attributes:
        key (str): Name of the advanced setting at fault, such as proctoring_provider.
        message (str): Description of the problem, for authors.
        model (CourseOutlineProctoringSetting): The stored advanced setting a proctoring problem was found in.
    """

    key: str
    message: str
    model: CourseOutlineProctoringSetting
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        message = self.message

        model = self.model.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "message": message,
                "model": model,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.course_outline_proctoring_setting import CourseOutlineProctoringSetting

        d = dict(src_dict)
        key = d.pop("key")

        message = d.pop("message")

        model = CourseOutlineProctoringSetting.from_dict(d.pop("model"))

        course_outline_proctoring_error = cls(
            key=key,
            message=message,
            model=model,
        )

        course_outline_proctoring_error.additional_properties = d
        return course_outline_proctoring_error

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
