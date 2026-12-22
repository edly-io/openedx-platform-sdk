from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.course_video_usage import CourseVideoUsage
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    course_key: str,
    edx_video_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/authoring/v2/courses/{course_key}/video_usages/{edx_video_id}/".format(
            course_key=quote(str(course_key), safe=""),
            edx_video_id=quote(str(edx_video_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CourseVideoUsage | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = CourseVideoUsage.from_dict(response.json())

        return response_200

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
) -> Response[CourseVideoUsage | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    course_key: str,
    edx_video_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[CourseVideoUsage | ErrorResponse]:
    """Get where a video is used in a course

     Returns one entry for every video component in the course that plays the video, including components
    in units that are not published yet. Each entry names the subsection, unit and component, and gives
    the Studio address of the unit.

    Args:
        course_key (str):
        edx_video_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CourseVideoUsage | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        edx_video_id=edx_video_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    course_key: str,
    edx_video_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> CourseVideoUsage | ErrorResponse | None:
    """Get where a video is used in a course

     Returns one entry for every video component in the course that plays the video, including components
    in units that are not published yet. Each entry names the subsection, unit and component, and gives
    the Studio address of the unit.

    Args:
        course_key (str):
        edx_video_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CourseVideoUsage | ErrorResponse
    """

    return sync_detailed(
        course_key=course_key,
        edx_video_id=edx_video_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    course_key: str,
    edx_video_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[CourseVideoUsage | ErrorResponse]:
    """Get where a video is used in a course

     Returns one entry for every video component in the course that plays the video, including components
    in units that are not published yet. Each entry names the subsection, unit and component, and gives
    the Studio address of the unit.

    Args:
        course_key (str):
        edx_video_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CourseVideoUsage | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        edx_video_id=edx_video_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    course_key: str,
    edx_video_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> CourseVideoUsage | ErrorResponse | None:
    """Get where a video is used in a course

     Returns one entry for every video component in the course that plays the video, including components
    in units that are not published yet. Each entry names the subsection, unit and component, and gives
    the Studio address of the unit.

    Args:
        course_key (str):
        edx_video_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CourseVideoUsage | ErrorResponse
    """

    return (
        await asyncio_detailed(
            course_key=course_key,
            edx_video_id=edx_video_id,
            client=client,
        )
    ).parsed
