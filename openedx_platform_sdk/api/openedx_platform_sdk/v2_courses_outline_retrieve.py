from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.course_outline import CourseOutline
from ...models.course_outline_full import CourseOutlineFull
from ...models.error_response import ErrorResponse
from ...models.v2_courses_outline_retrieve_view import V2CoursesOutlineRetrieveView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    course_key: str,
    *,
    depth: int | Unset = 2,
    show: str | Unset = UNSET,
    usage_key: str | Unset = UNSET,
    view: V2CoursesOutlineRetrieveView | Unset = V2CoursesOutlineRetrieveView.MINIMAL,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["depth"] = depth

    params["show"] = show

    params["usage_key"] = usage_key

    json_view: str | Unset = UNSET
    if not isinstance(view, Unset):
        json_view = view.value

    params["view"] = json_view

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/authoring/v2/courses/{course_key}/outline/".format(
            course_key=quote(str(course_key), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CourseOutline | CourseOutlineFull | ErrorResponse | None:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> CourseOutline | CourseOutlineFull:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_course_outline_read_type_0 = CourseOutline.from_dict(data)

                return componentsschemas_course_outline_read_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_course_outline_read_type_1 = CourseOutlineFull.from_dict(data)

            return componentsschemas_course_outline_read_type_1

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
) -> Response[CourseOutline | CourseOutlineFull | ErrorResponse]:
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
    depth: int | Unset = 2,
    show: str | Unset = UNSET,
    usage_key: str | Unset = UNSET,
    view: V2CoursesOutlineRetrieveView | Unset = V2CoursesOutlineRetrieveView.MINIMAL,
) -> Response[CourseOutline | CourseOutlineFull | ErrorResponse]:
    """Get a course's outline

     Returns the course outline as a tree of blocks, by default two levels deep: sections and their
    subsections. A block whose children lie below the requested depth carries children_url, which
    returns them one level deep. usage_key returns the tree under any container in the course outline,
    such as a section, subsection or unit. With view=full the response is the whole outline down to
    units with the course's release date, discussion and proctoring settings, rerun notification and the
    Studio addresses the outline page links to.

    Args:
        course_key (str):
        depth (int | Unset):  Default: 2.
        show (str | Unset):
        usage_key (str | Unset):
        view (V2CoursesOutlineRetrieveView | Unset):  Default:
            V2CoursesOutlineRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CourseOutline | CourseOutlineFull | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        depth=depth,
        show=show,
        usage_key=usage_key,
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
    depth: int | Unset = 2,
    show: str | Unset = UNSET,
    usage_key: str | Unset = UNSET,
    view: V2CoursesOutlineRetrieveView | Unset = V2CoursesOutlineRetrieveView.MINIMAL,
) -> CourseOutline | CourseOutlineFull | ErrorResponse | None:
    """Get a course's outline

     Returns the course outline as a tree of blocks, by default two levels deep: sections and their
    subsections. A block whose children lie below the requested depth carries children_url, which
    returns them one level deep. usage_key returns the tree under any container in the course outline,
    such as a section, subsection or unit. With view=full the response is the whole outline down to
    units with the course's release date, discussion and proctoring settings, rerun notification and the
    Studio addresses the outline page links to.

    Args:
        course_key (str):
        depth (int | Unset):  Default: 2.
        show (str | Unset):
        usage_key (str | Unset):
        view (V2CoursesOutlineRetrieveView | Unset):  Default:
            V2CoursesOutlineRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CourseOutline | CourseOutlineFull | ErrorResponse
    """

    return sync_detailed(
        course_key=course_key,
        client=client,
        depth=depth,
        show=show,
        usage_key=usage_key,
        view=view,
    ).parsed


async def asyncio_detailed(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
    depth: int | Unset = 2,
    show: str | Unset = UNSET,
    usage_key: str | Unset = UNSET,
    view: V2CoursesOutlineRetrieveView | Unset = V2CoursesOutlineRetrieveView.MINIMAL,
) -> Response[CourseOutline | CourseOutlineFull | ErrorResponse]:
    """Get a course's outline

     Returns the course outline as a tree of blocks, by default two levels deep: sections and their
    subsections. A block whose children lie below the requested depth carries children_url, which
    returns them one level deep. usage_key returns the tree under any container in the course outline,
    such as a section, subsection or unit. With view=full the response is the whole outline down to
    units with the course's release date, discussion and proctoring settings, rerun notification and the
    Studio addresses the outline page links to.

    Args:
        course_key (str):
        depth (int | Unset):  Default: 2.
        show (str | Unset):
        usage_key (str | Unset):
        view (V2CoursesOutlineRetrieveView | Unset):  Default:
            V2CoursesOutlineRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CourseOutline | CourseOutlineFull | ErrorResponse]
    """

    kwargs = _get_kwargs(
        course_key=course_key,
        depth=depth,
        show=show,
        usage_key=usage_key,
        view=view,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    course_key: str,
    *,
    client: AuthenticatedClient | Client,
    depth: int | Unset = 2,
    show: str | Unset = UNSET,
    usage_key: str | Unset = UNSET,
    view: V2CoursesOutlineRetrieveView | Unset = V2CoursesOutlineRetrieveView.MINIMAL,
) -> CourseOutline | CourseOutlineFull | ErrorResponse | None:
    """Get a course's outline

     Returns the course outline as a tree of blocks, by default two levels deep: sections and their
    subsections. A block whose children lie below the requested depth carries children_url, which
    returns them one level deep. usage_key returns the tree under any container in the course outline,
    such as a section, subsection or unit. With view=full the response is the whole outline down to
    units with the course's release date, discussion and proctoring settings, rerun notification and the
    Studio addresses the outline page links to.

    Args:
        course_key (str):
        depth (int | Unset):  Default: 2.
        show (str | Unset):
        usage_key (str | Unset):
        view (V2CoursesOutlineRetrieveView | Unset):  Default:
            V2CoursesOutlineRetrieveView.MINIMAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CourseOutline | CourseOutlineFull | ErrorResponse
    """

    return (
        await asyncio_detailed(
            course_key=course_key,
            client=client,
            depth=depth,
            show=show,
            usage_key=usage_key,
            view=view,
        )
    ).parsed
