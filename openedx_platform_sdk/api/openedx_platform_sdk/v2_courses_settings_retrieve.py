from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.course_settings_v2 import CourseSettingsV2
from ...models.error_response import ErrorResponse
from ...models.v2_courses_settings_retrieve_view import V2CoursesSettingsRetrieveView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    course_key: str,
    *,
    view: V2CoursesSettingsRetrieveView | Unset = V2CoursesSettingsRetrieveView.MINIMAL,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_view: str | Unset = UNSET
    if not isinstance(view, Unset):
        json_view = view.value

    params["view"] = json_view

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/authoring/v2/courses/{course_key}/settings/".format(
            course_key=quote(str(course_key), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CourseSettingsV2 | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = CourseSettingsV2.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CourseSettingsV2 | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
    view: V2CoursesSettingsRetrieveView | Unset = V2CoursesSettingsRetrieveView.MINIMAL,
) -> Response[CourseSettingsV2 | ErrorResponse]:
    """Get a course's Studio settings

     Returns what the Studio settings pages need: whether the about page, enrollment end date and short
    description are edited in Studio, which site features are on (credit, entrance exams, prerequisite
    courses, licensing, content experiments), the course's name, about page address, proctored exam
    settings path and upgrade deadline. view=full adds the language list, the courses the caller may set
    as prerequisites (while prerequisite courses are on) and the course's credit requirements (for a
    credit course while credit eligibility is on).

    Args:
        course_key (str):
        view (V2CoursesSettingsRetrieveView | Unset):  Default:
            V2CoursesSettingsRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CourseSettingsV2 | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        view=view,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
    view: V2CoursesSettingsRetrieveView | Unset = V2CoursesSettingsRetrieveView.MINIMAL,
) -> CourseSettingsV2 | ErrorResponse | None:
    """Get a course's Studio settings

     Returns what the Studio settings pages need: whether the about page, enrollment end date and short
    description are edited in Studio, which site features are on (credit, entrance exams, prerequisite
    courses, licensing, content experiments), the course's name, about page address, proctored exam
    settings path and upgrade deadline. view=full adds the language list, the courses the caller may set
    as prerequisites (while prerequisite courses are on) and the course's credit requirements (for a
    credit course while credit eligibility is on).

    Args:
        course_key (str):
        view (V2CoursesSettingsRetrieveView | Unset):  Default:
            V2CoursesSettingsRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CourseSettingsV2 | ErrorResponse
    """

    return sync_detailed(
        course_key=course_key,
        client=client,
        view=view,
    ).parsed


async def asyncio_detailed(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
    view: V2CoursesSettingsRetrieveView | Unset = V2CoursesSettingsRetrieveView.MINIMAL,
) -> Response[CourseSettingsV2 | ErrorResponse]:
    """Get a course's Studio settings

     Returns what the Studio settings pages need: whether the about page, enrollment end date and short
    description are edited in Studio, which site features are on (credit, entrance exams, prerequisite
    courses, licensing, content experiments), the course's name, about page address, proctored exam
    settings path and upgrade deadline. view=full adds the language list, the courses the caller may set
    as prerequisites (while prerequisite courses are on) and the course's credit requirements (for a
    credit course while credit eligibility is on).

    Args:
        course_key (str):
        view (V2CoursesSettingsRetrieveView | Unset):  Default:
            V2CoursesSettingsRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CourseSettingsV2 | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        view=view,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
    view: V2CoursesSettingsRetrieveView | Unset = V2CoursesSettingsRetrieveView.MINIMAL,
) -> CourseSettingsV2 | ErrorResponse | None:
    """Get a course's Studio settings

     Returns what the Studio settings pages need: whether the about page, enrollment end date and short
    description are edited in Studio, which site features are on (credit, entrance exams, prerequisite
    courses, licensing, content experiments), the course's name, about page address, proctored exam
    settings path and upgrade deadline. view=full adds the language list, the courses the caller may set
    as prerequisites (while prerequisite courses are on) and the course's credit requirements (for a
    credit course while credit eligibility is on).

    Args:
        course_key (str):
        view (V2CoursesSettingsRetrieveView | Unset):  Default:
            V2CoursesSettingsRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CourseSettingsV2 | ErrorResponse
    """

    return (
        await asyncio_detailed(
            course_key=course_key,
            client=client,
            view=view,
        )
    ).parsed
