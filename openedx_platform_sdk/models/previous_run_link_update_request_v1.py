from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.action_enum import ActionEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.link_to_update_v1 import LinkToUpdateV1


T = TypeVar("T", bound="PreviousRunLinkUpdateRequestV1")


@_attrs_define
class PreviousRunLinkUpdateRequestV1:
    """Which links to the previous run of the course to change.

    Attributes:
        action (ActionEnum): * `all` - all
            * `single` - single
        data (list[LinkToUpdateV1] | Unset): The links to change, as a link check reports them. Required, and not empty,
            when action is 'single'. Not read when action is 'all', so it is neither validated nor used then.
    """

    action: ActionEnum
    data: list[LinkToUpdateV1] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action = self.action.value

        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "action": action,
            }
        )
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.link_to_update_v1 import LinkToUpdateV1

        d = dict(src_dict)
        action = ActionEnum(d.pop("action"))

        _data = d.pop("data", UNSET)
        data: list[LinkToUpdateV1] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = LinkToUpdateV1.from_dict(data_item_data)

                data.append(data_item)

        previous_run_link_update_request_v1 = cls(
            action=action,
            data=data,
        )

        previous_run_link_update_request_v1.additional_properties = d
        return previous_run_link_update_request_v1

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
