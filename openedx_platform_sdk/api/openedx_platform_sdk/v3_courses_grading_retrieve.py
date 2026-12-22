from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.authoring_grading_course_grading_read_v3 import AuthoringGradingCourseGradingReadV3
from ...models.error_response import ErrorResponse
from ...models.v3_courses_grading_retrieve_view import V3CoursesGradingRetrieveView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    course_key: str,
    *,
    view: V3CoursesGradingRetrieveView | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_view: str | Unset = UNSET
    if not isinstance(view, Unset):
        json_view = view.value

    params["view"] = json_view

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/authoring/v3/courses/{course_key}/grading/".format(
            course_key=quote(str(course_key), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AuthoringGradingCourseGradingReadV3 | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AuthoringGradingCourseGradingReadV3.from_dict(response.json())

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
) -> Response[AuthoringGradingCourseGradingReadV3 | ErrorResponse]:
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
    view: V3CoursesGradingRetrieveView | Unset = UNSET,
) -> Response[AuthoringGradingCourseGradingReadV3 | ErrorResponse]:
    """Get a course's grading settings

     Returns the course's grading policy. With view=full the response also lists the graded subsections
    of each assignment type, the default letter grade names, and the course's credit and proctoring
    context.

    Args:
        course_key (str):
        view (V3CoursesGradingRetrieveView | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthoringGradingCourseGradingReadV3 | ErrorResponse]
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
    view: V3CoursesGradingRetrieveView | Unset = UNSET,
) -> AuthoringGradingCourseGradingReadV3 | ErrorResponse | None:
    """Get a course's grading settings

     Returns the course's grading policy. With view=full the response also lists the graded subsections
    of each assignment type, the default letter grade names, and the course's credit and proctoring
    context.

    Args:
        course_key (str):
        view (V3CoursesGradingRetrieveView | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthoringGradingCourseGradingReadV3 | ErrorResponse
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
    view: V3CoursesGradingRetrieveView | Unset = UNSET,
) -> Response[AuthoringGradingCourseGradingReadV3 | ErrorResponse]:
    """Get a course's grading settings

     Returns the course's grading policy. With view=full the response also lists the graded subsections
    of each assignment type, the default letter grade names, and the course's credit and proctoring
    context.

    Args:
        course_key (str):
        view (V3CoursesGradingRetrieveView | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthoringGradingCourseGradingReadV3 | ErrorResponse]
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
    view: V3CoursesGradingRetrieveView | Unset = UNSET,
) -> AuthoringGradingCourseGradingReadV3 | ErrorResponse | None:
    """Get a course's grading settings

     Returns the course's grading policy. With view=full the response also lists the graded subsections
    of each assignment type, the default letter grade names, and the course's credit and proctoring
    context.

    Args:
        course_key (str):
        view (V3CoursesGradingRetrieveView | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthoringGradingCourseGradingReadV3 | ErrorResponse
    """

    return (
        await asyncio_detailed(
            course_key=course_key,
            client=client,
            view=view,
        )
    ).parsed
