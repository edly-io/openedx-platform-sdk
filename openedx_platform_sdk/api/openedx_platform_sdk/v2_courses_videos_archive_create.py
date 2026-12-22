from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.video_archive_request import VideoArchiveRequest
from ...types import Response


def _get_kwargs(
    course_key: str,
    *,
    body: VideoArchiveRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/authoring/v2/courses/{course_key}/videos_archive/".format(
            course_key=quote(str(course_key), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ErrorResponse | None:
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

    if response.status_code == 406:
        response_406 = ErrorResponse.from_dict(response.json())

        return response_406

    if response.status_code == 415:
        response_415 = ErrorResponse.from_dict(response.json())

        return response_415

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ErrorResponse]:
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
    body: VideoArchiveRequest,
) -> Response[ErrorResponse]:
    """Download chosen videos of a course as one zip archive

     Fetches the requested videos of the course and streams them back as a single zip archive. The
    archive is built for this request only and is not stored. Every address must be one of the course's
    encoded video files, as the course's video listing reports them, and one the server may fetch: by
    default an HTTPS address on a public network. A request naming any other address is refused as a
    whole before anything is fetched. Requests are rate-limited per user.

    Args:
        course_key (str):
        body (VideoArchiveRequest): The videos to bundle into one archive.

            Expects the parsed ``course_key`` of the course in its context.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse]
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
    body: VideoArchiveRequest,
) -> ErrorResponse | None:
    """Download chosen videos of a course as one zip archive

     Fetches the requested videos of the course and streams them back as a single zip archive. The
    archive is built for this request only and is not stored. Every address must be one of the course's
    encoded video files, as the course's video listing reports them, and one the server may fetch: by
    default an HTTPS address on a public network. A request naming any other address is refused as a
    whole before anything is fetched. Requests are rate-limited per user.

    Args:
        course_key (str):
        body (VideoArchiveRequest): The videos to bundle into one archive.

            Expects the parsed ``course_key`` of the course in its context.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse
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
    body: VideoArchiveRequest,
) -> Response[ErrorResponse]:
    """Download chosen videos of a course as one zip archive

     Fetches the requested videos of the course and streams them back as a single zip archive. The
    archive is built for this request only and is not stored. Every address must be one of the course's
    encoded video files, as the course's video listing reports them, and one the server may fetch: by
    default an HTTPS address on a public network. A request naming any other address is refused as a
    whole before anything is fetched. Requests are rate-limited per user.

    Args:
        course_key (str):
        body (VideoArchiveRequest): The videos to bundle into one archive.

            Expects the parsed ``course_key`` of the course in its context.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse]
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
    body: VideoArchiveRequest,
) -> ErrorResponse | None:
    """Download chosen videos of a course as one zip archive

     Fetches the requested videos of the course and streams them back as a single zip archive. The
    archive is built for this request only and is not stored. Every address must be one of the course's
    encoded video files, as the course's video listing reports them, and one the server may fetch: by
    default an HTTPS address on a public network. A request naming any other address is refused as a
    whole before anything is fetched. Requests are rate-limited per user.

    Args:
        course_key (str):
        body (VideoArchiveRequest): The videos to bundle into one archive.

            Expects the parsed ``course_key`` of the course in its context.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse
    """

    return (
        await asyncio_detailed(
            course_key=course_key,
            client=client,
            body=body,
        )
    ).parsed
