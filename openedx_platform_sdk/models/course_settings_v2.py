from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.course_settings_v2_credit_requirements import CourseSettingsV2CreditRequirements
    from ..models.prerequisite_course_v2 import PrerequisiteCourseV2


T = TypeVar("T", bound="CourseSettingsV2")


@_attrs_define
class CourseSettingsV2:
    """What Studio's course settings pages need to know about a course and the site.

    ``credit_requirements``, ``language_options`` and
    ``possible_pre_requisite_courses`` are returned only with ``view=full``.

        Attributes:
            about_page_editable (bool): Whether the course about page is edited in Studio, which it is not when a publishing
                service manages the course's organization.
            can_show_certificate_available_date_field (bool): Whether authors may set the date certificates become
                available: automatic certificate generation is on and the course is instructor-paced.
            content_experiments_enabled (bool): Whether content experiments are turned on in the course's advanced settings
                and installed on the site, so experiment group configurations apply to it.
            course_display_name (None | str): Name of the course, or null when it has none.
            course_display_name_with_default (str): Name of the course, or a name made from its key when it has none.
            credit_eligibility_enabled (bool): Whether credit eligibility is turned on for the site.
            enable_extended_course_details (bool): Whether the extended course details, such as instructors and learning
                outcomes, are edited for courses of this organization.
            enrollment_end_editable (bool): Whether the caller may change the enrollment end date: global staff always may,
                others only when no publishing service manages the course's organization.
            is_credit_course (bool): Whether the course offers credit. Always false while credit eligibility is off.
            is_entrance_exams_enabled (bool): Whether entrance exams are turned on for the site.
            is_prerequisite_courses_enabled (bool): Whether prerequisite courses are turned on for the site.
            licensing_enabled (bool): Whether authors may choose the license of course content.
            lms_link_for_about_page (str): Address learners use to reach the course about page.
            mfe_proctored_exam_settings_url (str): Path, within the authoring app, of the course's proctored exam settings
                page, or an empty string when that page is not served by the authoring app.
            platform_name (str): Name of the site.
            short_description_editable (bool): Whether the course's short description is edited in Studio for courses of
                this organization.
            show_min_grade_warning (bool): Whether to warn that the course is a credit course with no minimum grade for
                credit set.
            sidebar_html_enabled (bool): Whether authors may add HTML to the sidebar of the course about page.
            upgrade_deadline (datetime.datetime | None): When the course's verified mode stops being sold, or null when it
                has no such mode or no deadline.
            credit_requirements (CourseSettingsV2CreditRequirements | Unset): The course's credit requirements grouped by
                namespace, such as grade or proctored_exam. Returned only with view=full, and then only when credit eligibility
                is on and the course is a credit course.
            language_options (list[list[str]] | Unset): Languages a course may be taught in, as [code, name] pairs. Returned
                only with view=full.
            possible_pre_requisite_courses (list[PrerequisiteCourseV2] | Unset): Courses the caller may set as
                prerequisites: every course the caller may view in Studio except this one and courses still being created as
                reruns, oldest first. Returned only with view=full, and then only when prerequisite courses are on.
    """

    about_page_editable: bool
    can_show_certificate_available_date_field: bool
    content_experiments_enabled: bool
    course_display_name: None | str
    course_display_name_with_default: str
    credit_eligibility_enabled: bool
    enable_extended_course_details: bool
    enrollment_end_editable: bool
    is_credit_course: bool
    is_entrance_exams_enabled: bool
    is_prerequisite_courses_enabled: bool
    licensing_enabled: bool
    lms_link_for_about_page: str
    mfe_proctored_exam_settings_url: str
    platform_name: str
    short_description_editable: bool
    show_min_grade_warning: bool
    sidebar_html_enabled: bool
    upgrade_deadline: datetime.datetime | None
    credit_requirements: CourseSettingsV2CreditRequirements | Unset = UNSET
    language_options: list[list[str]] | Unset = UNSET
    possible_pre_requisite_courses: list[PrerequisiteCourseV2] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        about_page_editable = self.about_page_editable

        can_show_certificate_available_date_field = self.can_show_certificate_available_date_field

        content_experiments_enabled = self.content_experiments_enabled

        course_display_name: None | str
        course_display_name = self.course_display_name

        course_display_name_with_default = self.course_display_name_with_default

        credit_eligibility_enabled = self.credit_eligibility_enabled

        enable_extended_course_details = self.enable_extended_course_details

        enrollment_end_editable = self.enrollment_end_editable

        is_credit_course = self.is_credit_course

        is_entrance_exams_enabled = self.is_entrance_exams_enabled

        is_prerequisite_courses_enabled = self.is_prerequisite_courses_enabled

        licensing_enabled = self.licensing_enabled

        lms_link_for_about_page = self.lms_link_for_about_page

        mfe_proctored_exam_settings_url = self.mfe_proctored_exam_settings_url

        platform_name = self.platform_name

        short_description_editable = self.short_description_editable

        show_min_grade_warning = self.show_min_grade_warning

        sidebar_html_enabled = self.sidebar_html_enabled

        upgrade_deadline: None | str
        if isinstance(self.upgrade_deadline, datetime.datetime):
            upgrade_deadline = self.upgrade_deadline.isoformat()
        else:
            upgrade_deadline = self.upgrade_deadline

        credit_requirements: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credit_requirements, Unset):
            credit_requirements = self.credit_requirements.to_dict() if not isinstance(self.credit_requirements, dict) else dict(self.credit_requirements)

        language_options: list[list[str]] | Unset = UNSET
        if not isinstance(self.language_options, Unset):
            language_options = []
            for language_options_item_data in self.language_options:
                language_options_item = language_options_item_data

                language_options.append(language_options_item)

        possible_pre_requisite_courses: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.possible_pre_requisite_courses, Unset):
            possible_pre_requisite_courses = []
            for possible_pre_requisite_courses_item_data in self.possible_pre_requisite_courses:
                possible_pre_requisite_courses_item = possible_pre_requisite_courses_item_data.to_dict()
                possible_pre_requisite_courses.append(possible_pre_requisite_courses_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "about_page_editable": about_page_editable,
                "can_show_certificate_available_date_field": can_show_certificate_available_date_field,
                "content_experiments_enabled": content_experiments_enabled,
                "course_display_name": course_display_name,
                "course_display_name_with_default": course_display_name_with_default,
                "credit_eligibility_enabled": credit_eligibility_enabled,
                "enable_extended_course_details": enable_extended_course_details,
                "enrollment_end_editable": enrollment_end_editable,
                "is_credit_course": is_credit_course,
                "is_entrance_exams_enabled": is_entrance_exams_enabled,
                "is_prerequisite_courses_enabled": is_prerequisite_courses_enabled,
                "licensing_enabled": licensing_enabled,
                "lms_link_for_about_page": lms_link_for_about_page,
                "mfe_proctored_exam_settings_url": mfe_proctored_exam_settings_url,
                "platform_name": platform_name,
                "short_description_editable": short_description_editable,
                "show_min_grade_warning": show_min_grade_warning,
                "sidebar_html_enabled": sidebar_html_enabled,
                "upgrade_deadline": upgrade_deadline,
            }
        )
        if credit_requirements is not UNSET:
            field_dict["credit_requirements"] = credit_requirements
        if language_options is not UNSET:
            field_dict["language_options"] = language_options
        if possible_pre_requisite_courses is not UNSET:
            field_dict["possible_pre_requisite_courses"] = possible_pre_requisite_courses

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.course_settings_v2_credit_requirements import CourseSettingsV2CreditRequirements
        from ..models.prerequisite_course_v2 import PrerequisiteCourseV2

        d = dict(src_dict)
        about_page_editable = d.pop("about_page_editable")

        can_show_certificate_available_date_field = d.pop("can_show_certificate_available_date_field")

        content_experiments_enabled = d.pop("content_experiments_enabled")

        def _parse_course_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        course_display_name = _parse_course_display_name(d.pop("course_display_name"))

        course_display_name_with_default = d.pop("course_display_name_with_default")

        credit_eligibility_enabled = d.pop("credit_eligibility_enabled")

        enable_extended_course_details = d.pop("enable_extended_course_details")

        enrollment_end_editable = d.pop("enrollment_end_editable")

        is_credit_course = d.pop("is_credit_course")

        is_entrance_exams_enabled = d.pop("is_entrance_exams_enabled")

        is_prerequisite_courses_enabled = d.pop("is_prerequisite_courses_enabled")

        licensing_enabled = d.pop("licensing_enabled")

        lms_link_for_about_page = d.pop("lms_link_for_about_page")

        mfe_proctored_exam_settings_url = d.pop("mfe_proctored_exam_settings_url")

        platform_name = d.pop("platform_name")

        short_description_editable = d.pop("short_description_editable")

        show_min_grade_warning = d.pop("show_min_grade_warning")

        sidebar_html_enabled = d.pop("sidebar_html_enabled")

        def _parse_upgrade_deadline(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                upgrade_deadline_type_0 = datetime.datetime.fromisoformat(data)

                return upgrade_deadline_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        upgrade_deadline = _parse_upgrade_deadline(d.pop("upgrade_deadline"))

        _credit_requirements = d.pop("credit_requirements", UNSET)
        credit_requirements: CourseSettingsV2CreditRequirements | Unset
        if isinstance(_credit_requirements, Unset):
            credit_requirements = UNSET
        else:
            credit_requirements = CourseSettingsV2CreditRequirements.from_dict(_credit_requirements)

        _language_options = d.pop("language_options", UNSET)
        language_options: list[list[str]] | Unset = UNSET
        if _language_options is not UNSET:
            language_options = []
            for language_options_item_data in _language_options:
                language_options_item = cast(list[str], language_options_item_data)

                language_options.append(language_options_item)

        _possible_pre_requisite_courses = d.pop("possible_pre_requisite_courses", UNSET)
        possible_pre_requisite_courses: list[PrerequisiteCourseV2] | Unset = UNSET
        if _possible_pre_requisite_courses is not UNSET:
            possible_pre_requisite_courses = []
            for possible_pre_requisite_courses_item_data in _possible_pre_requisite_courses:
                possible_pre_requisite_courses_item = PrerequisiteCourseV2.from_dict(
                    possible_pre_requisite_courses_item_data
                )

                possible_pre_requisite_courses.append(possible_pre_requisite_courses_item)

        course_settings_v2 = cls(
            about_page_editable=about_page_editable,
            can_show_certificate_available_date_field=can_show_certificate_available_date_field,
            content_experiments_enabled=content_experiments_enabled,
            course_display_name=course_display_name,
            course_display_name_with_default=course_display_name_with_default,
            credit_eligibility_enabled=credit_eligibility_enabled,
            enable_extended_course_details=enable_extended_course_details,
            enrollment_end_editable=enrollment_end_editable,
            is_credit_course=is_credit_course,
            is_entrance_exams_enabled=is_entrance_exams_enabled,
            is_prerequisite_courses_enabled=is_prerequisite_courses_enabled,
            licensing_enabled=licensing_enabled,
            lms_link_for_about_page=lms_link_for_about_page,
            mfe_proctored_exam_settings_url=mfe_proctored_exam_settings_url,
            platform_name=platform_name,
            short_description_editable=short_description_editable,
            show_min_grade_warning=show_min_grade_warning,
            sidebar_html_enabled=sidebar_html_enabled,
            upgrade_deadline=upgrade_deadline,
            credit_requirements=credit_requirements,
            language_options=language_options,
            possible_pre_requisite_courses=possible_pre_requisite_courses,
        )

        course_settings_v2.additional_properties = d
        return course_settings_v2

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
