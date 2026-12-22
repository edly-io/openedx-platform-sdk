from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.configured_certificate import ConfiguredCertificate


T = TypeVar("T", bound="CertificateSettings")


@_attrs_define
class CertificateSettings:
    """The certificate configuration of one course and the context Studio needs to edit it.

    Attributes:
        certificate_activation_handler_url (str): Studio address that activates or deactivates the course's
            certificates.
        certificate_web_view_url (None | str): Address of the course's certificate preview in the learning site. Null
            when the course has no mode that awards a certificate.
        certificates (list[ConfiguredCertificate] | None): Certificates configured for the course, in stored order.
        course_modes (list[str]): Slugs of the course's enrollment modes that can award a certificate. The audit mode is
            excluded.
        has_certificate_modes (bool): Whether the course has at least one enrollment mode that can award a certificate.
        is_active (bool): Whether the course's certificates are active.
        is_global_staff (bool): Whether the requester is a global staff member.
        course_number (str): Number of the course.
        course_title (str): Display name of the course.
        course_number_override (None | str): Course number shown in place of the course's own number. Null when none is
            set.
        can_manage (bool): Whether the requester may change the course's certificate configuration. Default: False.
    """

    certificate_activation_handler_url: str
    certificate_web_view_url: None | str
    certificates: list[ConfiguredCertificate] | None
    course_modes: list[str]
    has_certificate_modes: bool
    is_active: bool
    is_global_staff: bool
    course_number: str
    course_title: str
    course_number_override: None | str
    can_manage: bool = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        certificate_activation_handler_url = self.certificate_activation_handler_url

        certificate_web_view_url: None | str
        certificate_web_view_url = self.certificate_web_view_url

        certificates: list[dict[str, Any]] | None
        if isinstance(self.certificates, list):
            certificates = []
            for certificates_type_0_item_data in self.certificates:
                certificates_type_0_item = certificates_type_0_item_data.to_dict()
                certificates.append(certificates_type_0_item)

        else:
            certificates = self.certificates

        course_modes = self.course_modes

        has_certificate_modes = self.has_certificate_modes

        is_active = self.is_active

        is_global_staff = self.is_global_staff

        course_number = self.course_number

        course_title = self.course_title

        course_number_override: None | str
        course_number_override = self.course_number_override

        can_manage = self.can_manage

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "certificate_activation_handler_url": certificate_activation_handler_url,
                "certificate_web_view_url": certificate_web_view_url,
                "certificates": certificates,
                "course_modes": course_modes,
                "has_certificate_modes": has_certificate_modes,
                "is_active": is_active,
                "is_global_staff": is_global_staff,
                "course_number": course_number,
                "course_title": course_title,
                "course_number_override": course_number_override,
                "can_manage": can_manage,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.configured_certificate import ConfiguredCertificate

        d = dict(src_dict)
        certificate_activation_handler_url = d.pop("certificate_activation_handler_url")

        def _parse_certificate_web_view_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        certificate_web_view_url = _parse_certificate_web_view_url(d.pop("certificate_web_view_url"))

        def _parse_certificates(data: object) -> list[ConfiguredCertificate] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                certificates_type_0 = []
                _certificates_type_0 = data
                for certificates_type_0_item_data in _certificates_type_0:
                    certificates_type_0_item = ConfiguredCertificate.from_dict(certificates_type_0_item_data)

                    certificates_type_0.append(certificates_type_0_item)

                return certificates_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ConfiguredCertificate] | None, data)

        certificates = _parse_certificates(d.pop("certificates"))

        course_modes = cast(list[str], d.pop("course_modes"))

        has_certificate_modes = d.pop("has_certificate_modes")

        is_active = d.pop("is_active")

        is_global_staff = d.pop("is_global_staff")

        course_number = d.pop("course_number")

        course_title = d.pop("course_title")

        def _parse_course_number_override(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        course_number_override = _parse_course_number_override(d.pop("course_number_override"))

        can_manage = d.pop("can_manage")

        certificate_settings = cls(
            certificate_activation_handler_url=certificate_activation_handler_url,
            certificate_web_view_url=certificate_web_view_url,
            certificates=certificates,
            course_modes=course_modes,
            has_certificate_modes=has_certificate_modes,
            is_active=is_active,
            is_global_staff=is_global_staff,
            course_number=course_number,
            course_title=course_title,
            course_number_override=course_number_override,
            can_manage=can_manage,
        )

        certificate_settings.additional_properties = d
        return certificate_settings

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
