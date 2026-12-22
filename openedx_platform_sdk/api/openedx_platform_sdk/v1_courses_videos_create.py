from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.video_upload_request import VideoUploadRequest
from ...models.video_upload_response import VideoUploadResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    course_key: str,
    *,
    body: VideoUploadRequest | VideoUploadRequest | VideoUploadRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/authoring/v1/courses/{course_key}/videos/".format(
            course_key=quote(str(course_key), safe=""),
        ),
    }

    if isinstance(body, VideoUploadRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | VideoUploadResponse | None:
    if response.status_code == 201:
        response_201 = VideoUploadResponse.from_dict(response.json())

        return response_201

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
) -> Response[ErrorResponse | VideoUploadResponse]:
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
    body: VideoUploadRequest | VideoUploadRequest | VideoUploadRequest | Unset = UNSET,
) -> Response[ErrorResponse | VideoUploadResponse]:
    """Create upload slots for new course videos

     Registers one video per requested file and returns a short-lived pre-signed URL for each. Upload the
    file itself with a PUT to that URL; this endpoint does not receive file content. The returned
    identifiers address the videos from then on.

    Args:
        course_key (str):
        body (VideoUploadRequest): Request body for creating upload slots.
        body (VideoUploadRequest): Request body for creating upload slots.
        body (VideoUploadRequest): Request body for creating upload slots.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | VideoUploadResponse]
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
    body: VideoUploadRequest | VideoUploadRequest | VideoUploadRequest | Unset = UNSET,
) -> ErrorResponse | VideoUploadResponse | None:
    """Create upload slots for new course videos

     Registers one video per requested file and returns a short-lived pre-signed URL for each. Upload the
    file itself with a PUT to that URL; this endpoint does not receive file content. The returned
    identifiers address the videos from then on.

    Args:
        course_key (str):
        body (VideoUploadRequest): Request body for creating upload slots.
        body (VideoUploadRequest): Request body for creating upload slots.
        body (VideoUploadRequest): Request body for creating upload slots.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | VideoUploadResponse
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
    body: VideoUploadRequest | VideoUploadRequest | VideoUploadRequest | Unset = UNSET,
) -> Response[ErrorResponse | VideoUploadResponse]:
    """Create upload slots for new course videos

     Registers one video per requested file and returns a short-lived pre-signed URL for each. Upload the
    file itself with a PUT to that URL; this endpoint does not receive file content. The returned
    identifiers address the videos from then on.

    Args:
        course_key (str):
        body (VideoUploadRequest): Request body for creating upload slots.
        body (VideoUploadRequest): Request body for creating upload slots.
        body (VideoUploadRequest): Request body for creating upload slots.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | VideoUploadResponse]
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
    body: VideoUploadRequest | VideoUploadRequest | VideoUploadRequest | Unset = UNSET,
) -> ErrorResponse | VideoUploadResponse | None:
    """Create upload slots for new course videos

     Registers one video per requested file and returns a short-lived pre-signed URL for each. Upload the
    file itself with a PUT to that URL; this endpoint does not receive file content. The returned
    identifiers address the videos from then on.

    Args:
        course_key (str):
        body (VideoUploadRequest): Request body for creating upload slots.
        body (VideoUploadRequest): Request body for creating upload slots.
        body (VideoUploadRequest): Request body for creating upload slots.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | VideoUploadResponse
    """

    return (
        await asyncio_detailed(
            course_key=course_key,
            client=client,
            body=body,
        )
    ).parsed
