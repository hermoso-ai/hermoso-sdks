from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.workspace_checkout_link import WorkspaceCheckoutLink
from ...models.workspace_checkout_link_create import WorkspaceCheckoutLinkCreate
from ...types import Unset


def _get_kwargs(
    workspace_id: str,
    *,
    body: WorkspaceCheckoutLinkCreate,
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
        "url": "/v1/workspaces/{workspace_id}/checkout-links".format(
            workspace_id=quote(str(workspace_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | WorkspaceCheckoutLink | None:
    if response.status_code == 200:
        response_200 = WorkspaceCheckoutLink.from_dict(response.json())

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
) -> Response[Error | WorkspaceCheckoutLink]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    workspace_id: str,
    *,
    client: AuthenticatedClient,
    body: WorkspaceCheckoutLinkCreate,
    x_hermoso_user: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | WorkspaceCheckoutLink]:
    """A payment link that funds a workspace

     A hosted Stripe Checkout link (a credit pack by id, or a monthly plan) that pays into a separately
    billed brand’s own balance. Anyone with the link can pay; nothing is charged until they do. Admins
    and billing managers of the brand.

    Args:
        workspace_id (str):
        x_hermoso_user (str | Unset):
        idempotency_key (str | Unset):
        body (WorkspaceCheckoutLinkCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkspaceCheckoutLink]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        body=body,
        x_hermoso_user=x_hermoso_user,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace_id: str,
    *,
    client: AuthenticatedClient,
    body: WorkspaceCheckoutLinkCreate,
    x_hermoso_user: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Error | WorkspaceCheckoutLink | None:
    """A payment link that funds a workspace

     A hosted Stripe Checkout link (a credit pack by id, or a monthly plan) that pays into a separately
    billed brand’s own balance. Anyone with the link can pay; nothing is charged until they do. Admins
    and billing managers of the brand.

    Args:
        workspace_id (str):
        x_hermoso_user (str | Unset):
        idempotency_key (str | Unset):
        body (WorkspaceCheckoutLinkCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkspaceCheckoutLink
    """

    return sync_detailed(
        workspace_id=workspace_id,
        client=client,
        body=body,
        x_hermoso_user=x_hermoso_user,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    workspace_id: str,
    *,
    client: AuthenticatedClient,
    body: WorkspaceCheckoutLinkCreate,
    x_hermoso_user: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | WorkspaceCheckoutLink]:
    """A payment link that funds a workspace

     A hosted Stripe Checkout link (a credit pack by id, or a monthly plan) that pays into a separately
    billed brand’s own balance. Anyone with the link can pay; nothing is charged until they do. Admins
    and billing managers of the brand.

    Args:
        workspace_id (str):
        x_hermoso_user (str | Unset):
        idempotency_key (str | Unset):
        body (WorkspaceCheckoutLinkCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkspaceCheckoutLink]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        body=body,
        x_hermoso_user=x_hermoso_user,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace_id: str,
    *,
    client: AuthenticatedClient,
    body: WorkspaceCheckoutLinkCreate,
    x_hermoso_user: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Error | WorkspaceCheckoutLink | None:
    """A payment link that funds a workspace

     A hosted Stripe Checkout link (a credit pack by id, or a monthly plan) that pays into a separately
    billed brand’s own balance. Anyone with the link can pay; nothing is charged until they do. Admins
    and billing managers of the brand.

    Args:
        workspace_id (str):
        x_hermoso_user (str | Unset):
        idempotency_key (str | Unset):
        body (WorkspaceCheckoutLinkCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkspaceCheckoutLink
    """

    return (
        await asyncio_detailed(
            workspace_id=workspace_id,
            client=client,
            body=body,
            x_hermoso_user=x_hermoso_user,
            idempotency_key=idempotency_key,
        )
    ).parsed
