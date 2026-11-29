from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.conversion_events_send import ConversionEventsSend
from ...models.conversion_send_result import ConversionSendResult
from ...models.error import Error
from ...types import Unset


def _get_kwargs(
    *,
    body: ConversionEventsSend,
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
        "url": "/v1/events",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConversionSendResult | Error | None:
    if response.status_code == 200:
        response_200 = ConversionSendResult.from_dict(response.json())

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
) -> Response[ConversionSendResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ConversionEventsSend,
    x_hermoso_user: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[ConversionSendResult | Error]:
    """Send conversion events to every destination

     Sends each event ONCE to every ad platform conversions API saved for the brand (GET
    /v1/events/destinations), or to the `destinations` given. Plain identifiers in, hashed per platform
    on our server; every platform gets the same `event_id` as its dedup key. Each destination reports on
    its own, read back from the platform. `validate_only` / `test_code` is a dry run that reaches only
    platforms with a mode that records nothing and skips the rest by name (never Meta, which keeps test
    events). `forward: false` stores events (page views, touches) without sending them. Non-test events
    are stored with identifiers hashed. Free.

    Args:
        x_hermoso_user (str | Unset):
        idempotency_key (str | Unset):
        body (ConversionEventsSend):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConversionSendResult | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_hermoso_user=x_hermoso_user,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: ConversionEventsSend,
    x_hermoso_user: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> ConversionSendResult | Error | None:
    """Send conversion events to every destination

     Sends each event ONCE to every ad platform conversions API saved for the brand (GET
    /v1/events/destinations), or to the `destinations` given. Plain identifiers in, hashed per platform
    on our server; every platform gets the same `event_id` as its dedup key. Each destination reports on
    its own, read back from the platform. `validate_only` / `test_code` is a dry run that reaches only
    platforms with a mode that records nothing and skips the rest by name (never Meta, which keeps test
    events). `forward: false` stores events (page views, touches) without sending them. Non-test events
    are stored with identifiers hashed. Free.

    Args:
        x_hermoso_user (str | Unset):
        idempotency_key (str | Unset):
        body (ConversionEventsSend):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConversionSendResult | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_hermoso_user=x_hermoso_user,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ConversionEventsSend,
    x_hermoso_user: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[ConversionSendResult | Error]:
    """Send conversion events to every destination

     Sends each event ONCE to every ad platform conversions API saved for the brand (GET
    /v1/events/destinations), or to the `destinations` given. Plain identifiers in, hashed per platform
    on our server; every platform gets the same `event_id` as its dedup key. Each destination reports on
    its own, read back from the platform. `validate_only` / `test_code` is a dry run that reaches only
    platforms with a mode that records nothing and skips the rest by name (never Meta, which keeps test
    events). `forward: false` stores events (page views, touches) without sending them. Non-test events
    are stored with identifiers hashed. Free.

    Args:
        x_hermoso_user (str | Unset):
        idempotency_key (str | Unset):
        body (ConversionEventsSend):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConversionSendResult | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_hermoso_user=x_hermoso_user,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: ConversionEventsSend,
    x_hermoso_user: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> ConversionSendResult | Error | None:
    """Send conversion events to every destination

     Sends each event ONCE to every ad platform conversions API saved for the brand (GET
    /v1/events/destinations), or to the `destinations` given. Plain identifiers in, hashed per platform
    on our server; every platform gets the same `event_id` as its dedup key. Each destination reports on
    its own, read back from the platform. `validate_only` / `test_code` is a dry run that reaches only
    platforms with a mode that records nothing and skips the rest by name (never Meta, which keeps test
    events). `forward: false` stores events (page views, touches) without sending them. Non-test events
    are stored with identifiers hashed. Free.

    Args:
        x_hermoso_user (str | Unset):
        idempotency_key (str | Unset):
        body (ConversionEventsSend):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConversionSendResult | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_hermoso_user=x_hermoso_user,
            idempotency_key=idempotency_key,
        )
    ).parsed
