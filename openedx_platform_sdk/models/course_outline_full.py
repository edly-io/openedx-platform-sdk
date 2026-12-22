from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.course_outline_deprecated_blocks import CourseOutlineDeprecatedBlocks
    from ..models.course_outline_full_course_structure import CourseOutlineFullCourseStructure
    from ..models.course_outline_full_discussions_settings import CourseOutlineFullDiscussionsSettings
    from ..models.course_outline_initial_state import CourseOutlineInitialState
    from ..models.course_outline_proctoring_error import CourseOutlineProctoringError


T = TypeVar("T", bound="CourseOutlineFull")


@_attrs_define
class CourseOutlineFull:
    """The course outline with everything the Studio outline page shows beside it.

    Attributes:
        course_release_date (str): Course start date formatted for display, or "Set Date" when no start date is set.
        course_structure (CourseOutlineFullCourseStructure): The whole outline down to units, as the Studio outline
            builder produces it: the course block, whose child_info.children holds its sections, and so on down to units and
            to components placed directly in a section or subsection. child_info is an object with category, display_name
            and children on the course, sections and subsections, with children only on other containers, and is absent on
            units and components. By default each block carries the keys that create_xblock_info in
            cms/djangoapps/contentstore/xblock_storage_handlers/view_handlers.py produces. Operators may replace that
            builder through the OVERRIDE_CREATE_XBLOCK_INFO setting, and several keys appear or disappear with
            configuration, so the exact set of keys on a block is not part of this contract.
        deprecated_blocks_info (CourseOutlineDeprecatedBlocks): Blocks of deprecated types that the course still uses.
        discussions_incontext_feedback_url (str): Address where authors give feedback on in-context discussions. Empty
            when not configured.
        discussions_incontext_learnmore_url (str): Address of the in-context discussions documentation. Empty when not
            configured.
        discussions_settings (CourseOutlineFullDiscussionsSettings): The course's discussion settings as stored, plus
            discussion_configuration_url, the address of the discussion configuration page. A course that was never
            configured carries enable_in_context, enable_graded_units and unit_level_visibility. A configured course may
            also carry provider_type, provider, posting_restrictions and an object of settings named after its provider.
        initial_state (CourseOutlineInitialState | None): The block requested with show and the blocks to expand. Null
            without show or when no outline block has that key.
        language_code (str): Language the response is written in.
        lms_link (None | str): Address of the course in the LMS. Null when no LMS address is configured.
        mfe_proctored_exam_settings_url (str): Address of the course's proctored exam settings. Empty when proctoring is
            not available.
        notification_dismiss_url (None | str): Studio address that dismisses the rerun notification. Null when there is
            none.
        proctoring_errors (list[CourseOutlineProctoringError]): Problems found in the course's stored proctoring
            settings.
        reindex_link (None | str): Studio address that reindexes the course for search. Null when search indexing is off
            or the requester may not reindex the course.
        rerun_notification_id (int | None): Identifier of the course rerun status still shown to authors. Null when
            there is none.
        advance_settings_url (str): Studio address of the course's advanced settings.
        is_custom_relative_dates_active (bool): Always true: custom relative due dates are always enabled. Deprecated,
            will be removed.
        created_on (datetime.datetime | None): When the course was created. Null when the course has no overview record.
    """

    course_release_date: str
    course_structure: CourseOutlineFullCourseStructure
    deprecated_blocks_info: CourseOutlineDeprecatedBlocks
    discussions_incontext_feedback_url: str
    discussions_incontext_learnmore_url: str
    discussions_settings: CourseOutlineFullDiscussionsSettings
    initial_state: CourseOutlineInitialState | None
    language_code: str
    lms_link: None | str
    mfe_proctored_exam_settings_url: str
    notification_dismiss_url: None | str
    proctoring_errors: list[CourseOutlineProctoringError]
    reindex_link: None | str
    rerun_notification_id: int | None
    advance_settings_url: str
    is_custom_relative_dates_active: bool
    created_on: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.course_outline_initial_state import CourseOutlineInitialState

        course_release_date = self.course_release_date

        course_structure = self.course_structure.to_dict()

        deprecated_blocks_info = self.deprecated_blocks_info.to_dict()

        discussions_incontext_feedback_url = self.discussions_incontext_feedback_url

        discussions_incontext_learnmore_url = self.discussions_incontext_learnmore_url

        discussions_settings = self.discussions_settings.to_dict()

        initial_state: dict[str, Any] | None
        if isinstance(self.initial_state, CourseOutlineInitialState):
            initial_state = self.initial_state.to_dict()
        else:
            initial_state = self.initial_state

        language_code = self.language_code

        lms_link: None | str
        lms_link = self.lms_link

        mfe_proctored_exam_settings_url = self.mfe_proctored_exam_settings_url

        notification_dismiss_url: None | str
        notification_dismiss_url = self.notification_dismiss_url

        proctoring_errors = []
        for proctoring_errors_item_data in self.proctoring_errors:
            proctoring_errors_item = proctoring_errors_item_data.to_dict()
            proctoring_errors.append(proctoring_errors_item)

        reindex_link: None | str
        reindex_link = self.reindex_link

        rerun_notification_id: int | None
        rerun_notification_id = self.rerun_notification_id

        advance_settings_url = self.advance_settings_url

        is_custom_relative_dates_active = self.is_custom_relative_dates_active

        created_on: None | str
        if isinstance(self.created_on, datetime.datetime):
            created_on = self.created_on.isoformat()
        else:
            created_on = self.created_on

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "course_release_date": course_release_date,
                "course_structure": course_structure,
                "deprecated_blocks_info": deprecated_blocks_info,
                "discussions_incontext_feedback_url": discussions_incontext_feedback_url,
                "discussions_incontext_learnmore_url": discussions_incontext_learnmore_url,
                "discussions_settings": discussions_settings,
                "initial_state": initial_state,
                "language_code": language_code,
                "lms_link": lms_link,
                "mfe_proctored_exam_settings_url": mfe_proctored_exam_settings_url,
                "notification_dismiss_url": notification_dismiss_url,
                "proctoring_errors": proctoring_errors,
                "reindex_link": reindex_link,
                "rerun_notification_id": rerun_notification_id,
                "advance_settings_url": advance_settings_url,
                "is_custom_relative_dates_active": is_custom_relative_dates_active,
                "created_on": created_on,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.course_outline_deprecated_blocks import CourseOutlineDeprecatedBlocks
        from ..models.course_outline_full_course_structure import CourseOutlineFullCourseStructure
        from ..models.course_outline_full_discussions_settings import CourseOutlineFullDiscussionsSettings
        from ..models.course_outline_initial_state import CourseOutlineInitialState
        from ..models.course_outline_proctoring_error import CourseOutlineProctoringError

        d = dict(src_dict)
        course_release_date = d.pop("course_release_date")

        course_structure = CourseOutlineFullCourseStructure.from_dict(d.pop("course_structure"))

        deprecated_blocks_info = CourseOutlineDeprecatedBlocks.from_dict(d.pop("deprecated_blocks_info"))

        discussions_incontext_feedback_url = d.pop("discussions_incontext_feedback_url")

        discussions_incontext_learnmore_url = d.pop("discussions_incontext_learnmore_url")

        discussions_settings = CourseOutlineFullDiscussionsSettings.from_dict(d.pop("discussions_settings"))

        def _parse_initial_state(data: object) -> CourseOutlineInitialState | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                initial_state_type_1 = CourseOutlineInitialState.from_dict(data)

                return initial_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CourseOutlineInitialState | None, data)

        initial_state = _parse_initial_state(d.pop("initial_state"))

        language_code = d.pop("language_code")

        def _parse_lms_link(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        lms_link = _parse_lms_link(d.pop("lms_link"))

        mfe_proctored_exam_settings_url = d.pop("mfe_proctored_exam_settings_url")

        def _parse_notification_dismiss_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        notification_dismiss_url = _parse_notification_dismiss_url(d.pop("notification_dismiss_url"))

        proctoring_errors = []
        _proctoring_errors = d.pop("proctoring_errors")
        for proctoring_errors_item_data in _proctoring_errors:
            proctoring_errors_item = CourseOutlineProctoringError.from_dict(proctoring_errors_item_data)

            proctoring_errors.append(proctoring_errors_item)

        def _parse_reindex_link(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reindex_link = _parse_reindex_link(d.pop("reindex_link"))

        def _parse_rerun_notification_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        rerun_notification_id = _parse_rerun_notification_id(d.pop("rerun_notification_id"))

        advance_settings_url = d.pop("advance_settings_url")

        is_custom_relative_dates_active = d.pop("is_custom_relative_dates_active")

        def _parse_created_on(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_on_type_0 = datetime.datetime.fromisoformat(data)

                return created_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_on = _parse_created_on(d.pop("created_on"))

        course_outline_full = cls(
            course_release_date=course_release_date,
            course_structure=course_structure,
            deprecated_blocks_info=deprecated_blocks_info,
            discussions_incontext_feedback_url=discussions_incontext_feedback_url,
            discussions_incontext_learnmore_url=discussions_incontext_learnmore_url,
            discussions_settings=discussions_settings,
            initial_state=initial_state,
            language_code=language_code,
            lms_link=lms_link,
            mfe_proctored_exam_settings_url=mfe_proctored_exam_settings_url,
            notification_dismiss_url=notification_dismiss_url,
            proctoring_errors=proctoring_errors,
            reindex_link=reindex_link,
            rerun_notification_id=rerun_notification_id,
            advance_settings_url=advance_settings_url,
            is_custom_relative_dates_active=is_custom_relative_dates_active,
            created_on=created_on,
        )

        course_outline_full.additional_properties = d
        return course_outline_full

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
