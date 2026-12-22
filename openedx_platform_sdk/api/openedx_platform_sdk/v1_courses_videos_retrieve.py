from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.course_video import CourseVideo
from ...models.course_video_minimal import CourseVideoMinimal
from ...models.error_response import ErrorResponse
from ...models.v1_courses_videos_retrieve_view import V1CoursesVideosRetrieveView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    course_key: str,
    edx_video_id: str,
    *,
    view: V1CoursesVideosRetrieveView | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_view: str | Unset = UNSET
    if not isinstance(view, Unset):
        json_view = view.value

    params["view"] = json_view

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/authoring/v1/courses/{course_key}/videos/{edx_video_id}/".format(
            course_key=quote(str(course_key), safe=""),
            edx_video_id=quote(str(edx_video_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CourseVideo | CourseVideoMinimal | ErrorResponse | None:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> CourseVideo | CourseVideoMinimal:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_course_video_representation_type_0 = CourseVideo.from_dict(data)

                return componentsschemas_course_video_representation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_course_video_representation_type_1 = CourseVideoMinimal.from_dict(data)

            return componentsschemas_course_video_representation_type_1

        response_200 = _parse_response_200(response.json())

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
) -> Response[CourseVideo | CourseVideoMinimal | ErrorResponse]:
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
    view: V1CoursesVideosRetrieveView | Unset = UNSET,
) -> Response[CourseVideo | CourseVideoMinimal | ErrorResponse]:
    """Get one video of a course

     Returns the video attached to the course under the given identifier.

    Args:
        course_key (str):
        edx_video_id (str):
        view (V1CoursesVideosRetrieveView | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CourseVideo | CourseVideoMinimal | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        edx_video_id=edx_video_id,
        view=view,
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
    view: V1CoursesVideosRetrieveView | Unset = UNSET,
) -> CourseVideo | CourseVideoMinimal | ErrorResponse | None:
    """Get one video of a course

     Returns the video attached to the course under the given identifier.

    Args:
        course_key (str):
        edx_video_id (str):
        view (V1CoursesVideosRetrieveView | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CourseVideo | CourseVideoMinimal | ErrorResponse
    """

    return sync_detailed(
        course_key=course_key,
        edx_video_id=edx_video_id,
        client=client,
        view=view,
    ).parsed


async def asyncio_detailed(
    course_key: str,
    edx_video_id: str,
    *,
    client: AuthenticatedClient | Client,
    view: V1CoursesVideosRetrieveView | Unset = UNSET,
) -> Response[CourseVideo | CourseVideoMinimal | ErrorResponse]:
    """Get one video of a course

     Returns the video attached to the course under the given identifier.

    Args:
        course_key (str):
        edx_video_id (str):
        view (V1CoursesVideosRetrieveView | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CourseVideo | CourseVideoMinimal | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        edx_video_id=edx_video_id,
        view=view,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    course_key: str,
    edx_video_id: str,
    *,
    client: AuthenticatedClient | Client,
    view: V1CoursesVideosRetrieveView | Unset = UNSET,
) -> CourseVideo | CourseVideoMinimal | ErrorResponse | None:
    """Get one video of a course

     Returns the video attached to the course under the given identifier.

    Args:
        course_key (str):
        edx_video_id (str):
        view (V1CoursesVideosRetrieveView | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CourseVideo | CourseVideoMinimal | ErrorResponse
    """

    return (
        await asyncio_detailed(
            course_key=course_key,
            edx_video_id=edx_video_id,
            client=client,
            view=view,
        )
    ).parsed
