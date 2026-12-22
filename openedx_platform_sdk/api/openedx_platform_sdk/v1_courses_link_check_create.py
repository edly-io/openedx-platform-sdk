from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.course_optimizer_queued_run_v1 import CourseOptimizerQueuedRunV1
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    course_key: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/authoring/v1/courses/{course_key}/link_check/".format(
            course_key=quote(str(course_key), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CourseOptimizerQueuedRunV1 | ErrorResponse | None:
    if response.status_code == 202:
        response_202 = CourseOptimizerQueuedRunV1.from_dict(response.json())

        return response_202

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
) -> Response[CourseOptimizerQueuedRunV1 | ErrorResponse]:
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
) -> Response[CourseOptimizerQueuedRunV1 | ErrorResponse]:
    """Start a check of a course's links

     Queues a check of every link in the course and returns the state of the queued run. Read the result
    from this address.

    Args:
        course_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CourseOptimizerQueuedRunV1 | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
) -> CourseOptimizerQueuedRunV1 | ErrorResponse | None:
    """Start a check of a course's links

     Queues a check of every link in the course and returns the state of the queued run. Read the result
    from this address.

    Args:
        course_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CourseOptimizerQueuedRunV1 | ErrorResponse
    """

    return sync_detailed(
        course_key=course_key,
        client=client,
    ).parsed


async def asyncio_detailed(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[CourseOptimizerQueuedRunV1 | ErrorResponse]:
    """Start a check of a course's links

     Queues a check of every link in the course and returns the state of the queued run. Read the result
    from this address.

    Args:
        course_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CourseOptimizerQueuedRunV1 | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
) -> CourseOptimizerQueuedRunV1 | ErrorResponse | None:
    """Start a check of a course's links

     Queues a check of every link in the course and returns the state of the queued run. Read the result
    from this address.

    Args:
        course_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CourseOptimizerQueuedRunV1 | ErrorResponse
    """

    return (
        await asyncio_detailed(
            course_key=course_key,
            client=client,
        )
    ).parsed
