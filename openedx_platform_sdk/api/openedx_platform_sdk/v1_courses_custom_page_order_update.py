from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.custom_page_order_v1 import CustomPageOrderV1
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    course_key: str,
    *,
    body: CustomPageOrderV1,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/authoring/v1/courses/{course_key}/custom_page_order/".format(
            course_key=quote(str(course_key), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | ErrorResponse | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | ErrorResponse]:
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
    body: CustomPageOrderV1,
) -> Response[Any | ErrorResponse]:
    """Reorder a course's custom pages

     Puts the course's custom pages in the order of their usage keys in custom_pages. Custom pages left
    out follow those listed, in their current order; built-in tabs keep their usual places. When a
    request is refused, nothing is changed. Besides a body that is not an object holding the list
    custom_pages, a request is refused with 400 and one of these messages: under custom_pages, 'Each
    item must be the usage key of a custom page.' when an item is not a string holding a usage key,
    'Each item must be the usage key of a custom page of this course.' when an item names no custom page
    of this course, and 'Each custom page may be listed only once.' when a page is named twice; under
    non_field_errors, 'The custom pages could not be reordered. Their order is unchanged.' when the
    course's tabs cannot be saved in the new order.

    Args:
        course_key (str):
        body (CustomPageOrderV1): A new order for a course's custom pages.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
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
    body: CustomPageOrderV1,
) -> Any | ErrorResponse | None:
    """Reorder a course's custom pages

     Puts the course's custom pages in the order of their usage keys in custom_pages. Custom pages left
    out follow those listed, in their current order; built-in tabs keep their usual places. When a
    request is refused, nothing is changed. Besides a body that is not an object holding the list
    custom_pages, a request is refused with 400 and one of these messages: under custom_pages, 'Each
    item must be the usage key of a custom page.' when an item is not a string holding a usage key,
    'Each item must be the usage key of a custom page of this course.' when an item names no custom page
    of this course, and 'Each custom page may be listed only once.' when a page is named twice; under
    non_field_errors, 'The custom pages could not be reordered. Their order is unchanged.' when the
    course's tabs cannot be saved in the new order.

    Args:
        course_key (str):
        body (CustomPageOrderV1): A new order for a course's custom pages.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse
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
    body: CustomPageOrderV1,
) -> Response[Any | ErrorResponse]:
    """Reorder a course's custom pages

     Puts the course's custom pages in the order of their usage keys in custom_pages. Custom pages left
    out follow those listed, in their current order; built-in tabs keep their usual places. When a
    request is refused, nothing is changed. Besides a body that is not an object holding the list
    custom_pages, a request is refused with 400 and one of these messages: under custom_pages, 'Each
    item must be the usage key of a custom page.' when an item is not a string holding a usage key,
    'Each item must be the usage key of a custom page of this course.' when an item names no custom page
    of this course, and 'Each custom page may be listed only once.' when a page is named twice; under
    non_field_errors, 'The custom pages could not be reordered. Their order is unchanged.' when the
    course's tabs cannot be saved in the new order.

    Args:
        course_key (str):
        body (CustomPageOrderV1): A new order for a course's custom pages.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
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
    body: CustomPageOrderV1,
) -> Any | ErrorResponse | None:
    """Reorder a course's custom pages

     Puts the course's custom pages in the order of their usage keys in custom_pages. Custom pages left
    out follow those listed, in their current order; built-in tabs keep their usual places. When a
    request is refused, nothing is changed. Besides a body that is not an object holding the list
    custom_pages, a request is refused with 400 and one of these messages: under custom_pages, 'Each
    item must be the usage key of a custom page.' when an item is not a string holding a usage key,
    'Each item must be the usage key of a custom page of this course.' when an item names no custom page
    of this course, and 'Each custom page may be listed only once.' when a page is named twice; under
    non_field_errors, 'The custom pages could not be reordered. Their order is unchanged.' when the
    course's tabs cannot be saved in the new order.

    Args:
        course_key (str):
        body (CustomPageOrderV1): A new order for a course's custom pages.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse
    """

    return (
        await asyncio_detailed(
            course_key=course_key,
            client=client,
            body=body,
        )
    ).parsed
