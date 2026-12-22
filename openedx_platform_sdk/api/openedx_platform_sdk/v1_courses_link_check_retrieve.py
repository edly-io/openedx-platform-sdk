from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.link_check_v1 import LinkCheckV1
from ...models.v1_courses_link_check_retrieve_view import V1CoursesLinkCheckRetrieveView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    course_key: str,
    *,
    view: V1CoursesLinkCheckRetrieveView | Unset = V1CoursesLinkCheckRetrieveView.MINIMAL,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_view: str | Unset = UNSET
    if not isinstance(view, Unset):
        json_view = view.value

    params["view"] = json_view

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/authoring/v1/courses/{course_key}/link_check/".format(
            course_key=quote(str(course_key), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | LinkCheckV1 | None:
    if response.status_code == 200:
        response_200 = LinkCheckV1.from_dict(response.json())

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
) -> Response[ErrorResponse | LinkCheckV1]:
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
    view: V1CoursesLinkCheckRetrieveView | Unset = V1CoursesLinkCheckRetrieveView.MINIMAL,
) -> Response[ErrorResponse | LinkCheckV1]:
    """Get the latest check of a course's links

     Returns the state of the latest link check of the course that the requester may see: their own runs,
    or anyone's for a superuser. The state is Uninitiated when there is none. The error member of a run
    that failed is the fixed message 'The link check could not be completed.'. view=full adds the links
    the run flagged, for a run that succeeded.

    Args:
        course_key (str):
        view (V1CoursesLinkCheckRetrieveView | Unset):  Default:
            V1CoursesLinkCheckRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | LinkCheckV1]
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
    view: V1CoursesLinkCheckRetrieveView | Unset = V1CoursesLinkCheckRetrieveView.MINIMAL,
) -> ErrorResponse | LinkCheckV1 | None:
    """Get the latest check of a course's links

     Returns the state of the latest link check of the course that the requester may see: their own runs,
    or anyone's for a superuser. The state is Uninitiated when there is none. The error member of a run
    that failed is the fixed message 'The link check could not be completed.'. view=full adds the links
    the run flagged, for a run that succeeded.

    Args:
        course_key (str):
        view (V1CoursesLinkCheckRetrieveView | Unset):  Default:
            V1CoursesLinkCheckRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | LinkCheckV1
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
    view: V1CoursesLinkCheckRetrieveView | Unset = V1CoursesLinkCheckRetrieveView.MINIMAL,
) -> Response[ErrorResponse | LinkCheckV1]:
    """Get the latest check of a course's links

     Returns the state of the latest link check of the course that the requester may see: their own runs,
    or anyone's for a superuser. The state is Uninitiated when there is none. The error member of a run
    that failed is the fixed message 'The link check could not be completed.'. view=full adds the links
    the run flagged, for a run that succeeded.

    Args:
        course_key (str):
        view (V1CoursesLinkCheckRetrieveView | Unset):  Default:
            V1CoursesLinkCheckRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | LinkCheckV1]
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
    view: V1CoursesLinkCheckRetrieveView | Unset = V1CoursesLinkCheckRetrieveView.MINIMAL,
) -> ErrorResponse | LinkCheckV1 | None:
    """Get the latest check of a course's links

     Returns the state of the latest link check of the course that the requester may see: their own runs,
    or anyone's for a superuser. The state is Uninitiated when there is none. The error member of a run
    that failed is the fixed message 'The link check could not be completed.'. view=full adds the links
    the run flagged, for a run that succeeded.

    Args:
        course_key (str):
        view (V1CoursesLinkCheckRetrieveView | Unset):  Default:
            V1CoursesLinkCheckRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | LinkCheckV1
    """

    return (
        await asyncio_detailed(
            course_key=course_key,
            client=client,
            view=view,
        )
    ).parsed
