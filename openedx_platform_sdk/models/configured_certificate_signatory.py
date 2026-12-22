from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfiguredCertificateSignatory")


@_attrs_define
class ConfiguredCertificateSignatory:
    """A person whose name and signature appear on a configured certificate.

    Courses imported from other sources can hold a signatory missing a field.
    Such a signatory is returned with ``null`` for the missing value rather
    than failing the whole response.

        Attributes:
            id (int | None | Unset): Identifier of the signatory, unique within its certificate. Null when the stored
                signatory has none.
            name (None | str | Unset): Full name of the signatory. Null when the stored signatory has none.
            organization (str | Unset): Organization the signatory represents. Absent when none is stored.
            signature_image_path (None | str | Unset): Course asset path of the image of the signatory's signature. Null
                when the stored signatory has none.
            title (None | str | Unset): Job title of the signatory. Null when the stored signatory has none.
    """

    id: int | None | Unset = UNSET
    name: None | str | Unset = UNSET
    organization: str | Unset = UNSET
    signature_image_path: None | str | Unset = UNSET
    title: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        organization = self.organization

        signature_image_path: None | str | Unset
        if isinstance(self.signature_image_path, Unset):
            signature_image_path = UNSET
        else:
            signature_image_path = self.signature_image_path

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if organization is not UNSET:
            field_dict["organization"] = organization
        if signature_image_path is not UNSET:
            field_dict["signature_image_path"] = signature_image_path
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        organization = d.pop("organization", UNSET)

        def _parse_signature_image_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signature_image_path = _parse_signature_image_path(d.pop("signature_image_path", UNSET))

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        configured_certificate_signatory = cls(
            id=id,
            name=name,
            organization=organization,
            signature_image_path=signature_image_path,
            title=title,
        )

        configured_certificate_signatory.additional_properties = d
        return configured_certificate_signatory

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
