from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.authoring_grading_course_grading_v3 import AuthoringGradingCourseGradingV3
from ...models.error_response import ErrorResponse
from ...models.patchedauthoring_grading_course_grading_update_v3 import PatchedauthoringGradingCourseGradingUpdateV3
from ...types import UNSET, Response, Unset


def _get_kwargs(
    course_key: str,
    *,
    body: PatchedauthoringGradingCourseGradingUpdateV3 | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/authoring/v3/courses/{course_key}/grading/".format(
            course_key=quote(str(course_key), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AuthoringGradingCourseGradingV3 | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AuthoringGradingCourseGradingV3.from_dict(response.json())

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
) -> Response[AuthoringGradingCourseGradingV3 | ErrorResponse]:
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
    body: PatchedauthoringGradingCourseGradingUpdateV3 | Unset = UNSET,
) -> Response[AuthoringGradingCourseGradingV3 | ErrorResponse]:
    """Update a course's grading settings

     Changes the fields present in the body and leaves the others as stored. graders replaces every
    assignment type. A null grace_period or minimum_grade_credit leaves that field unchanged. Unknown
    fields are ignored. Returns the stored policy.

    Args:
        course_key (str):
        body (PatchedauthoringGradingCourseGradingUpdateV3 | Unset): A change to a course's
            grading policy.

            Every field is optional, and a field left out keeps its stored value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthoringGradingCourseGradingV3 | ErrorResponse]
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
    body: PatchedauthoringGradingCourseGradingUpdateV3 | Unset = UNSET,
) -> AuthoringGradingCourseGradingV3 | ErrorResponse | None:
    """Update a course's grading settings

     Changes the fields present in the body and leaves the others as stored. graders replaces every
    assignment type. A null grace_period or minimum_grade_credit leaves that field unchanged. Unknown
    fields are ignored. Returns the stored policy.

    Args:
        course_key (str):
        body (PatchedauthoringGradingCourseGradingUpdateV3 | Unset): A change to a course's
            grading policy.

            Every field is optional, and a field left out keeps its stored value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthoringGradingCourseGradingV3 | ErrorResponse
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
    body: PatchedauthoringGradingCourseGradingUpdateV3 | Unset = UNSET,
) -> Response[AuthoringGradingCourseGradingV3 | ErrorResponse]:
    """Update a course's grading settings

     Changes the fields present in the body and leaves the others as stored. graders replaces every
    assignment type. A null grace_period or minimum_grade_credit leaves that field unchanged. Unknown
    fields are ignored. Returns the stored policy.

    Args:
        course_key (str):
        body (PatchedauthoringGradingCourseGradingUpdateV3 | Unset): A change to a course's
            grading policy.

            Every field is optional, and a field left out keeps its stored value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthoringGradingCourseGradingV3 | ErrorResponse]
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
    body: PatchedauthoringGradingCourseGradingUpdateV3 | Unset = UNSET,
) -> AuthoringGradingCourseGradingV3 | ErrorResponse | None:
    """Update a course's grading settings

     Changes the fields present in the body and leaves the others as stored. graders replaces every
    assignment type. A null grace_period or minimum_grade_credit leaves that field unchanged. Unknown
    fields are ignored. Returns the stored policy.

    Args:
        course_key (str):
        body (PatchedauthoringGradingCourseGradingUpdateV3 | Unset): A change to a course's
            grading policy.

            Every field is optional, and a field left out keeps its stored value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthoringGradingCourseGradingV3 | ErrorResponse
    """

    return (
        await asyncio_detailed(
            course_key=course_key,
            client=client,
            body=body,
        )
    ).parsed
