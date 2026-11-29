from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.automation import Automation
from ...models.automation_activate import AutomationActivate
from ...models.error import Error
from ...types import Unset


def _get_kwargs(
    automation_id: str,
    *,
    body: AutomationActivate,
    x_hermoso_user: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_hermoso_user, Unset):
        headers["X-Hermoso-User"] = x_hermoso_user

    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/automations/{automation_id}/activate".format(
            automation_id=quote(str(automation_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Automation | Error | None:
    if response.status_code == 200:
        response_200 = Automation.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Automation | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    automation_id: str,
    *,
    client: AuthenticatedClient,
    body: AutomationActivate,
    x_hermoso_user: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Automation | Error]:
    """Turn an automation on

     Through the engine's own gate: an ad rule that can raise spend needs `confirm` and `confirm_scope`;
    a boost automation needs `confirm`. Without them, the answer says what to show the person.

    Args:
        automation_id (str):
        x_hermoso_user (str | Unset):
        idempotency_key (str | Unset):
        body (AutomationActivate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Automation | Error]
    """

    kwargs = _get_kwargs(
        automation_id=automation_id,
        body=body,
        x_hermoso_user=x_hermoso_user,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    automation_id: str,
    *,
    client: AuthenticatedClient,
    body: AutomationActivate,
    x_hermoso_user: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Automation | Error | None:
    """Turn an automation on

     Through the engine's own gate: an ad rule that can raise spend needs `confirm` and `confirm_scope`;
    a boost automation needs `confirm`. Without them, the answer says what to show the person.

    Args:
        automation_id (str):
        x_hermoso_user (str | Unset):
        idempotency_key (str | Unset):
        body (AutomationActivate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Automation | Error
    """

    return sync_detailed(
        automation_id=automation_id,
        client=client,
        body=body,
        x_hermoso_user=x_hermoso_user,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    automation_id: str,
    *,
    client: AuthenticatedClient,
    body: AutomationActivate,
    x_hermoso_user: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Automation | Error]:
    """Turn an automation on

     Through the engine's own gate: an ad rule that can raise spend needs `confirm` and `confirm_scope`;
    a boost automation needs `confirm`. Without them, the answer says what to show the person.

    Args:
        automation_id (str):
        x_hermoso_user (str | Unset):
        idempotency_key (str | Unset):
        body (AutomationActivate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Automation | Error]
    """

    kwargs = _get_kwargs(
        automation_id=automation_id,
        body=body,
        x_hermoso_user=x_hermoso_user,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    automation_id: str,
    *,
    client: AuthenticatedClient,
    body: AutomationActivate,
    x_hermoso_user: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Automation | Error | None:
    """Turn an automation on

     Through the engine's own gate: an ad rule that can raise spend needs `confirm` and `confirm_scope`;
    a boost automation needs `confirm`. Without them, the answer says what to show the person.

    Args:
        automation_id (str):
        x_hermoso_user (str | Unset):
        idempotency_key (str | Unset):
        body (AutomationActivate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Automation | Error
    """

    return (
        await asyncio_detailed(
            automation_id=automation_id,
            client=client,
            body=body,
            x_hermoso_user=x_hermoso_user,
            idempotency_key=idempotency_key,
        )
    ).parsed
