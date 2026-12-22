from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.paginated_custom_page_v1_list import PaginatedCustomPageV1List
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    course_key: str,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["course_key"] = course_key

    params["page"] = page

    params["page_size"] = page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/authoring/v1/custom_pages/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | PaginatedCustomPageV1List | None:
    if response.status_code == 200:
        response_200 = PaginatedCustomPageV1List.from_dict(response.json())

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
) -> Response[ErrorResponse | PaginatedCustomPageV1List]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    course_key: str,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Response[ErrorResponse | PaginatedCustomPageV1List]:
    """List a course's custom pages

     Returns one page of the custom pages of the course named by course_key, in the order learners see
    them among the course's tabs. Built-in tabs such as progress or wiki are not custom pages and are
    not listed. A missing course_key, or one that is not the key of a course, is refused with 400 and an
    error under course_key.

    Args:
        course_key (str):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PaginatedCustomPageV1List]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        page=page,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    course_key: str,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> ErrorResponse | PaginatedCustomPageV1List | None:
    """List a course's custom pages

     Returns one page of the custom pages of the course named by course_key, in the order learners see
    them among the course's tabs. Built-in tabs such as progress or wiki are not custom pages and are
    not listed. A missing course_key, or one that is not the key of a course, is refused with 400 and an
    error under course_key.

    Args:
        course_key (str):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PaginatedCustomPageV1List
    """

    return sync_detailed(
        client=client,
        course_key=course_key,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    course_key: str,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Response[ErrorResponse | PaginatedCustomPageV1List]:
    """List a course's custom pages

     Returns one page of the custom pages of the course named by course_key, in the order learners see
    them among the course's tabs. Built-in tabs such as progress or wiki are not custom pages and are
    not listed. A missing course_key, or one that is not the key of a course, is refused with 400 and an
    error under course_key.

    Args:
        course_key (str):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PaginatedCustomPageV1List]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        page=page,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    course_key: str,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> ErrorResponse | PaginatedCustomPageV1List | None:
    """List a course's custom pages

     Returns one page of the custom pages of the course named by course_key, in the order learners see
    them among the course's tabs. Built-in tabs such as progress or wiki are not custom pages and are
    not listed. A missing course_key, or one that is not the key of a course, is refused with 400 and an
    error under course_key.

    Args:
        course_key (str):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PaginatedCustomPageV1List
    """

    return (
        await asyncio_detailed(
            client=client,
            course_key=course_key,
            page=page,
            page_size=page_size,
        )
    ).parsed
