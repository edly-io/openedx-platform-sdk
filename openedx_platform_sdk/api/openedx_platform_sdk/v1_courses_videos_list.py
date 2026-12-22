from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.paginated_course_video_representation_list import PaginatedCourseVideoRepresentationList
from ...models.v1_courses_videos_list_ordering import V1CoursesVideosListOrdering
from ...models.v1_courses_videos_list_view import V1CoursesVideosListView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    course_key: str,
    *,
    ordering: V1CoursesVideosListOrdering | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    view: V1CoursesVideosListView | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_ordering: str | Unset = UNSET
    if not isinstance(ordering, Unset):
        json_ordering = ordering.value

    params["ordering"] = json_ordering

    params["page"] = page

    params["page_size"] = page_size

    json_view: str | Unset = UNSET
    if not isinstance(view, Unset):
        json_view = view.value

    params["view"] = json_view

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/authoring/v1/courses/{course_key}/videos/".format(
            course_key=quote(str(course_key), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | PaginatedCourseVideoRepresentationList | None:
    if response.status_code == 200:
        response_200 = PaginatedCourseVideoRepresentationList.from_dict(response.json())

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
) -> Response[ErrorResponse | PaginatedCourseVideoRepresentationList]:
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
    ordering: V1CoursesVideosListOrdering | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    view: V1CoursesVideosListView | Unset = UNSET,
) -> Response[ErrorResponse | PaginatedCourseVideoRepresentationList]:
    """List the videos of a course

     Returns a paginated list of the videos attached to the course, newest first by default. Transcript
    details are resolved only for the videos on the requested page.

    Args:
        course_key (str):
        ordering (V1CoursesVideosListOrdering | Unset):
        page (int | Unset):
        page_size (int | Unset):
        view (V1CoursesVideosListView | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PaginatedCourseVideoRepresentationList]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        ordering=ordering,
        page=page,
        page_size=page_size,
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
    ordering: V1CoursesVideosListOrdering | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    view: V1CoursesVideosListView | Unset = UNSET,
) -> ErrorResponse | PaginatedCourseVideoRepresentationList | None:
    """List the videos of a course

     Returns a paginated list of the videos attached to the course, newest first by default. Transcript
    details are resolved only for the videos on the requested page.

    Args:
        course_key (str):
        ordering (V1CoursesVideosListOrdering | Unset):
        page (int | Unset):
        page_size (int | Unset):
        view (V1CoursesVideosListView | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PaginatedCourseVideoRepresentationList
    """

    return sync_detailed(
        course_key=course_key,
        client=client,
        ordering=ordering,
        page=page,
        page_size=page_size,
        view=view,
    ).parsed


async def asyncio_detailed(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
    ordering: V1CoursesVideosListOrdering | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    view: V1CoursesVideosListView | Unset = UNSET,
) -> Response[ErrorResponse | PaginatedCourseVideoRepresentationList]:
    """List the videos of a course

     Returns a paginated list of the videos attached to the course, newest first by default. Transcript
    details are resolved only for the videos on the requested page.

    Args:
        course_key (str):
        ordering (V1CoursesVideosListOrdering | Unset):
        page (int | Unset):
        page_size (int | Unset):
        view (V1CoursesVideosListView | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PaginatedCourseVideoRepresentationList]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        ordering=ordering,
        page=page,
        page_size=page_size,
        view=view,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
    ordering: V1CoursesVideosListOrdering | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    view: V1CoursesVideosListView | Unset = UNSET,
) -> ErrorResponse | PaginatedCourseVideoRepresentationList | None:
    """List the videos of a course

     Returns a paginated list of the videos attached to the course, newest first by default. Transcript
    details are resolved only for the videos on the requested page.

    Args:
        course_key (str):
        ordering (V1CoursesVideosListOrdering | Unset):
        page (int | Unset):
        page_size (int | Unset):
        view (V1CoursesVideosListView | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PaginatedCourseVideoRepresentationList
    """

    return (
        await asyncio_detailed(
            course_key=course_key,
            client=client,
            ordering=ordering,
            page=page,
            page_size=page_size,
            view=view,
        )
    ).parsed
