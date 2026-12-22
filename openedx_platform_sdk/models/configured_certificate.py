from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.configured_certificate_signatory import ConfiguredCertificateSignatory


T = TypeVar("T", bound="ConfiguredCertificate")


@_attrs_define
class ConfiguredCertificate:
    """A certificate configured for the course, with its signatories.

    Courses imported from other sources can hold a certificate missing a field.
    Such a certificate is returned with ``null`` for the missing value, ``false``
    for a missing active flag and an empty signatory list, rather than failing
    the whole response.

        Attributes:
            course_title (str | Unset): Course title printed on the certificate. Absent when none is stored.
            description (None | str | Unset): Description of the certificate. Null when the stored certificate has none.
            editing (bool | Unset): Whether the certificate was left open for editing in Studio. Absent when none is stored.
            id (int | None | Unset): Identifier of the certificate, unique within its course. Null when the stored
                certificate has none.
            is_active (bool | Unset): Whether the certificate is active for the course. False when the stored certificate
                has no flag. Default: False.
            name (None | str | Unset): Name of the certificate. Null when the stored certificate has none.
            signatories (list[ConfiguredCertificateSignatory] | None | Unset): People who sign the certificate, in display
                order. Empty when the stored certificate has none.
            version (int | None | Unset): Version of the certificate's stored schema. Null when the stored certificate has
                none.
    """

    course_title: str | Unset = UNSET
    description: None | str | Unset = UNSET
    editing: bool | Unset = UNSET
    id: int | None | Unset = UNSET
    is_active: bool | Unset = False
    name: None | str | Unset = UNSET
    signatories: list[ConfiguredCertificateSignatory] | None | Unset = UNSET
    version: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        course_title = self.course_title

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        editing = self.editing

        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        is_active = self.is_active

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        signatories: list[dict[str, Any]] | None | Unset
        if isinstance(self.signatories, Unset):
            signatories = UNSET
        elif isinstance(self.signatories, list):
            signatories = []
            for signatories_type_0_item_data in self.signatories:
                signatories_type_0_item = signatories_type_0_item_data.to_dict()
                signatories.append(signatories_type_0_item)

        else:
            signatories = self.signatories

        version: int | None | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if course_title is not UNSET:
            field_dict["course_title"] = course_title
        if description is not UNSET:
            field_dict["description"] = description
        if editing is not UNSET:
            field_dict["editing"] = editing
        if id is not UNSET:
            field_dict["id"] = id
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if name is not UNSET:
            field_dict["name"] = name
        if signatories is not UNSET:
            field_dict["signatories"] = signatories
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.configured_certificate_signatory import ConfiguredCertificateSignatory

        d = dict(src_dict)
        course_title = d.pop("course_title", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        editing = d.pop("editing", UNSET)

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        is_active = d.pop("is_active", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_signatories(data: object) -> list[ConfiguredCertificateSignatory] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                signatories_type_0 = []
                _signatories_type_0 = data
                for signatories_type_0_item_data in _signatories_type_0:
                    signatories_type_0_item = ConfiguredCertificateSignatory.from_dict(signatories_type_0_item_data)

                    signatories_type_0.append(signatories_type_0_item)

                return signatories_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ConfiguredCertificateSignatory] | None | Unset, data)

        signatories = _parse_signatories(d.pop("signatories", UNSET))

        def _parse_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        version = _parse_version(d.pop("version", UNSET))

        configured_certificate = cls(
            course_title=course_title,
            description=description,
            editing=editing,
            id=id,
            is_active=is_active,
            name=name,
            signatories=signatories,
            version=version,
        )

        configured_certificate.additional_properties = d
        return configured_certificate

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
