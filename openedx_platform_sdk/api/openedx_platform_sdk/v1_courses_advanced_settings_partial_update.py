from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.course_advanced_settings_v1 import CourseAdvancedSettingsV1
from ...models.error_response import ErrorResponse
from ...models.patched_course_advanced_settings_update_v1 import PatchedCourseAdvancedSettingsUpdateV1
from ...types import UNSET, Response, Unset


def _get_kwargs(
    course_key: str,
    *,
    body: PatchedCourseAdvancedSettingsUpdateV1 | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/authoring/v1/courses/{course_key}/advanced_settings/".format(
            course_key=quote(str(course_key), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    body: PatchedCourseAdvancedSettingsUpdateV1 | Unset = UNSET,
) -> Response[CourseAdvancedSettingsV1 | ErrorResponse]:
    """Change some of a course's advanced settings

     Sets the value of each setting named in the body. Every value is validated before any is stored:
    when one is refused nothing is changed, and the error's errors member maps the name of each refused
    setting to a list of messages. A value that breaks one of the course's rules, such as the team size
    limit or a proctoring rule, is reported with that rule's message. A value that cannot be converted
    to the setting's type is reported with a message naming the type the setting takes: integer, number,
    true or false, date and time, list, object or text. Any other refused value is reported as 'The
    value is not valid for this setting.'. Settings that authors do not edit are ignored, and so are
    settings the course does not have. Returns the settings course authors edit in Studio, as stored.

    Args:
        course_key (str):
        body (PatchedCourseAdvancedSettingsUpdateV1 | Unset): New values for some of a course's
            advanced settings, keyed by setting name.

            Settings that authors do not edit are ignored, whatever their entry holds;
            settings the course does not have are ignored once their entry is valid.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CourseAdvancedSettingsV1 | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedCourseAdvancedSettingsUpdateV1 | Unset = UNSET,
) -> CourseAdvancedSettingsV1 | ErrorResponse | None:
    """Change some of a course's advanced settings

     Sets the value of each setting named in the body. Every value is validated before any is stored:
    when one is refused nothing is changed, and the error's errors member maps the name of each refused
    setting to a list of messages. A value that breaks one of the course's rules, such as the team size
    limit or a proctoring rule, is reported with that rule's message. A value that cannot be converted
    to the setting's type is reported with a message naming the type the setting takes: integer, number,
    true or false, date and time, list, object or text. Any other refused value is reported as 'The
    value is not valid for this setting.'. Settings that authors do not edit are ignored, and so are
    settings the course does not have. Returns the settings course authors edit in Studio, as stored.

    Args:
        course_key (str):
        body (PatchedCourseAdvancedSettingsUpdateV1 | Unset): New values for some of a course's
            advanced settings, keyed by setting name.

            Settings that authors do not edit are ignored, whatever their entry holds;
            settings the course does not have are ignored once their entry is valid.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CourseAdvancedSettingsV1 | ErrorResponse
    """

    return sync_detailed(
        course_key=course_key,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedCourseAdvancedSettingsUpdateV1 | Unset = UNSET,
) -> Response[CourseAdvancedSettingsV1 | ErrorResponse]:
    """Change some of a course's advanced settings

     Sets the value of each setting named in the body. Every value is validated before any is stored:
    when one is refused nothing is changed, and the error's errors member maps the name of each refused
    setting to a list of messages. A value that breaks one of the course's rules, such as the team size
    limit or a proctoring rule, is reported with that rule's message. A value that cannot be converted
    to the setting's type is reported with a message naming the type the setting takes: integer, number,
    true or false, date and time, list, object or text. Any other refused value is reported as 'The
    value is not valid for this setting.'. Settings that authors do not edit are ignored, and so are
    settings the course does not have. Returns the settings course authors edit in Studio, as stored.

    Args:
        course_key (str):
        body (PatchedCourseAdvancedSettingsUpdateV1 | Unset): New values for some of a course's
            advanced settings, keyed by setting name.

            Settings that authors do not edit are ignored, whatever their entry holds;
            settings the course does not have are ignored once their entry is valid.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CourseAdvancedSettingsV1 | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
    body: PatchedCourseAdvancedSettingsUpdateV1 | Unset = UNSET,
) -> CourseAdvancedSettingsV1 | ErrorResponse | None:
    """Change some of a course's advanced settings

     Sets the value of each setting named in the body. Every value is validated before any is stored:
    when one is refused nothing is changed, and the error's errors member maps the name of each refused
    setting to a list of messages. A value that breaks one of the course's rules, such as the team size
    limit or a proctoring rule, is reported with that rule's message. A value that cannot be converted
    to the setting's type is reported with a message naming the type the setting takes: integer, number,
    true or false, date and time, list, object or text. Any other refused value is reported as 'The
    value is not valid for this setting.'. Settings that authors do not edit are ignored, and so are
    settings the course does not have. Returns the settings course authors edit in Studio, as stored.

    Args:
        course_key (str):
        body (PatchedCourseAdvancedSettingsUpdateV1 | Unset): New values for some of a course's
            advanced settings, keyed by setting name.

            Settings that authors do not edit are ignored, whatever their entry holds;
            settings the course does not have are ignored once their entry is valid.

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
            body=body,
        )
    ).parsed
