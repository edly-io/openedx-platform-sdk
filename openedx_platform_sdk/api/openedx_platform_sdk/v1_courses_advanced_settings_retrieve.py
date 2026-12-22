from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.course_advanced_settings_v1 import CourseAdvancedSettingsV1
from ...models.error_response import ErrorResponse
from ...models.v1_courses_advanced_settings_retrieve_view import V1CoursesAdvancedSettingsRetrieveView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    course_key: str,
    *,
    fields: str | Unset = UNSET,
    view: V1CoursesAdvancedSettingsRetrieveView | Unset = V1CoursesAdvancedSettingsRetrieveView.MINIMAL,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["fields"] = fields

    json_view: str | Unset = UNSET
    if not isinstance(view, Unset):
        json_view = view.value

    params["view"] = json_view

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/authoring/v1/courses/{course_key}/advanced_settings/".format(
            course_key=quote(str(course_key), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CourseAdvancedSettingsV1 | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = CourseAdvancedSettingsV1.from_dict(response.json())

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
) -> Response[CourseAdvancedSettingsV1 | ErrorResponse]:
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
    fields: str | Unset = UNSET,
    view: V1CoursesAdvancedSettingsRetrieveView | Unset = V1CoursesAdvancedSettingsRetrieveView.MINIMAL,
) -> Response[CourseAdvancedSettingsV1 | ErrorResponse]:
    """Get a course's advanced settings

     Returns the course's advanced settings keyed by setting name, each with its value, its name as
    Studio shows it, its help text and whether it is deprecated. By default (view=minimal) the settings
    course authors edit in Studio are returned; view=full returns every setting of the course. fields
    narrows the response to the named settings.

    Args:
        course_key (str):
        fields (str | Unset):
        view (V1CoursesAdvancedSettingsRetrieveView | Unset):  Default:
            V1CoursesAdvancedSettingsRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CourseAdvancedSettingsV1 | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        fields=fields,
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
    fields: str | Unset = UNSET,
    view: V1CoursesAdvancedSettingsRetrieveView | Unset = V1CoursesAdvancedSettingsRetrieveView.MINIMAL,
) -> CourseAdvancedSettingsV1 | ErrorResponse | None:
    """Get a course's advanced settings

     Returns the course's advanced settings keyed by setting name, each with its value, its name as
    Studio shows it, its help text and whether it is deprecated. By default (view=minimal) the settings
    course authors edit in Studio are returned; view=full returns every setting of the course. fields
    narrows the response to the named settings.

    Args:
        course_key (str):
        fields (str | Unset):
        view (V1CoursesAdvancedSettingsRetrieveView | Unset):  Default:
            V1CoursesAdvancedSettingsRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CourseAdvancedSettingsV1 | ErrorResponse
    """

    return sync_detailed(
        course_key=course_key,
        client=client,
        fields=fields,
        view=view,
    ).parsed


async def asyncio_detailed(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
    fields: str | Unset = UNSET,
    view: V1CoursesAdvancedSettingsRetrieveView | Unset = V1CoursesAdvancedSettingsRetrieveView.MINIMAL,
) -> Response[CourseAdvancedSettingsV1 | ErrorResponse]:
    """Get a course's advanced settings

     Returns the course's advanced settings keyed by setting name, each with its value, its name as
    Studio shows it, its help text and whether it is deprecated. By default (view=minimal) the settings
    course authors edit in Studio are returned; view=full returns every setting of the course. fields
    narrows the response to the named settings.

    Args:
        course_key (str):
        fields (str | Unset):
        view (V1CoursesAdvancedSettingsRetrieveView | Unset):  Default:
            V1CoursesAdvancedSettingsRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CourseAdvancedSettingsV1 | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        fields=fields,
        view=view,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
    fields: str | Unset = UNSET,
    view: V1CoursesAdvancedSettingsRetrieveView | Unset = V1CoursesAdvancedSettingsRetrieveView.MINIMAL,
) -> CourseAdvancedSettingsV1 | ErrorResponse | None:
    """Get a course's advanced settings

     Returns the course's advanced settings keyed by setting name, each with its value, its name as
    Studio shows it, its help text and whether it is deprecated. By default (view=minimal) the settings
    course authors edit in Studio are returned; view=full returns every setting of the course. fields
    narrows the response to the named settings.

    Args:
        course_key (str):
        fields (str | Unset):
        view (V1CoursesAdvancedSettingsRetrieveView | Unset):  Default:
            V1CoursesAdvancedSettingsRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CourseAdvancedSettingsV1 | ErrorResponse
    """

    return (
        await asyncio_detailed(
            course_key=course_key,
            client=client,
            fields=fields,
            view=view,
        )
    ).parsed
