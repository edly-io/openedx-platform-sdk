from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.previous_run_link_update_v1 import PreviousRunLinkUpdateV1
from ...models.v1_courses_previous_run_link_update_retrieve_view import V1CoursesPreviousRunLinkUpdateRetrieveView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    course_key: str,
    *,
    view: V1CoursesPreviousRunLinkUpdateRetrieveView | Unset = V1CoursesPreviousRunLinkUpdateRetrieveView.MINIMAL,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_view: str | Unset = UNSET
    if not isinstance(view, Unset):
        json_view = view.value

    params["view"] = json_view

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/authoring/v1/courses/{course_key}/previous_run_link_update/".format(
            course_key=quote(str(course_key), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | PreviousRunLinkUpdateV1 | None:
    if response.status_code == 200:
        response_200 = PreviousRunLinkUpdateV1.from_dict(response.json())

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
) -> Response[ErrorResponse | PreviousRunLinkUpdateV1]:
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
    view: V1CoursesPreviousRunLinkUpdateRetrieveView | Unset = V1CoursesPreviousRunLinkUpdateRetrieveView.MINIMAL,
) -> Response[ErrorResponse | PreviousRunLinkUpdateV1]:
    """Get the latest update of a course's links to its previous run

     Returns the state of the latest such update of the course that the requester may see: their own
    runs, or anyone's for a superuser. The state is Uninitiated when there is none. view=full adds the
    outcome of each link of a run that succeeded; a link that could not be changed carries the fixed
    message 'The link could not be updated.'.

    Args:
        course_key (str):
        view (V1CoursesPreviousRunLinkUpdateRetrieveView | Unset):  Default:
            V1CoursesPreviousRunLinkUpdateRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PreviousRunLinkUpdateV1]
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
    view: V1CoursesPreviousRunLinkUpdateRetrieveView | Unset = V1CoursesPreviousRunLinkUpdateRetrieveView.MINIMAL,
) -> ErrorResponse | PreviousRunLinkUpdateV1 | None:
    """Get the latest update of a course's links to its previous run

     Returns the state of the latest such update of the course that the requester may see: their own
    runs, or anyone's for a superuser. The state is Uninitiated when there is none. view=full adds the
    outcome of each link of a run that succeeded; a link that could not be changed carries the fixed
    message 'The link could not be updated.'.

    Args:
        course_key (str):
        view (V1CoursesPreviousRunLinkUpdateRetrieveView | Unset):  Default:
            V1CoursesPreviousRunLinkUpdateRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PreviousRunLinkUpdateV1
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
    view: V1CoursesPreviousRunLinkUpdateRetrieveView | Unset = V1CoursesPreviousRunLinkUpdateRetrieveView.MINIMAL,
) -> Response[ErrorResponse | PreviousRunLinkUpdateV1]:
    """Get the latest update of a course's links to its previous run

     Returns the state of the latest such update of the course that the requester may see: their own
    runs, or anyone's for a superuser. The state is Uninitiated when there is none. view=full adds the
    outcome of each link of a run that succeeded; a link that could not be changed carries the fixed
    message 'The link could not be updated.'.

    Args:
        course_key (str):
        view (V1CoursesPreviousRunLinkUpdateRetrieveView | Unset):  Default:
            V1CoursesPreviousRunLinkUpdateRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PreviousRunLinkUpdateV1]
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
    view: V1CoursesPreviousRunLinkUpdateRetrieveView | Unset = V1CoursesPreviousRunLinkUpdateRetrieveView.MINIMAL,
) -> ErrorResponse | PreviousRunLinkUpdateV1 | None:
    """Get the latest update of a course's links to its previous run

     Returns the state of the latest such update of the course that the requester may see: their own
    runs, or anyone's for a superuser. The state is Uninitiated when there is none. view=full adds the
    outcome of each link of a run that succeeded; a link that could not be changed carries the fixed
    message 'The link could not be updated.'.

    Args:
        course_key (str):
        view (V1CoursesPreviousRunLinkUpdateRetrieveView | Unset):  Default:
            V1CoursesPreviousRunLinkUpdateRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PreviousRunLinkUpdateV1
    """

    return (
        await asyncio_detailed(
            course_key=course_key,
            client=client,
            view=view,
        )
    ).parsed
