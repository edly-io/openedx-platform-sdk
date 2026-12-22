from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cohort import Cohort
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    course_key: str,
    cohort_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/cohorts/v2/courses/{course_key}/cohorts/{cohort_id}/".format(
            course_key=quote(str(course_key), safe=""),
            cohort_id=quote(str(cohort_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Cohort | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = Cohort.from_dict(response.json())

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
) -> Response[Cohort | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    course_key: str,
    cohort_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Cohort | ErrorResponse]:
    """Read one cohort

     Course staff and instructors may call this, and so may the course's discussion administrators,
    moderators and community TAs.

    Args:
        course_key (str):
        cohort_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Cohort | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        cohort_id=cohort_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    course_key: str,
    cohort_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Cohort | ErrorResponse | None:
    """Read one cohort

     Course staff and instructors may call this, and so may the course's discussion administrators,
    moderators and community TAs.

    Args:
        course_key (str):
        cohort_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Cohort | ErrorResponse
    """

    return sync_detailed(
        course_key=course_key,
        cohort_id=cohort_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    course_key: str,
    cohort_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Cohort | ErrorResponse]:
    """Read one cohort

     Course staff and instructors may call this, and so may the course's discussion administrators,
    moderators and community TAs.

    Args:
        course_key (str):
        cohort_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Cohort | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        cohort_id=cohort_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    course_key: str,
    cohort_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Cohort | ErrorResponse | None:
    """Read one cohort

     Course staff and instructors may call this, and so may the course's discussion administrators,
    moderators and community TAs.

    Args:
        course_key (str):
        cohort_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Cohort | ErrorResponse
    """

    return (
        await asyncio_detailed(
            course_key=course_key,
            cohort_id=cohort_id,
            client=client,
        )
    ).parsed
