import httpx
import pytest
import respx

from wepod import WepodClient
from wepod.client import DEFAULT_BASE_URL


@pytest.mark.asyncio
@respx.mock
async def test_auth_and_headers():
    respx.post(DEFAULT_BASE_URL + "oauth2/api/v4/auth/verify").mock(
        return_value=httpx.Response(200, json={"accessToken": "AT", "refreshToken": "RT"})
    )
    route = respx.get(DEFAULT_BASE_URL + "api/Wallet/getAccountCredit").mock(
        return_value=httpx.Response(200, json={"credit": 1000})
    )
    async with WepodClient() as z:
        await z.verify("1234", username="09120000000")
        assert z.session.access_token == "AT"
        out = await z.wallet.get_account_credit()
        assert out["credit"] == 1000
    req = route.calls.last.request
    assert req.headers["Authorization"] == "Bearer AT"
    assert req.headers["platform"] == "android"


@pytest.mark.asyncio
@respx.mock
async def test_namespaces_present():
    async with WepodClient() as z:
        for ns in ("loan", "wallet", "deposit", "digital_card", "oauth_user", "shaparak"):
            assert hasattr(z, ns)
        assert hasattr(z.loan, "get_contracts")


@pytest.mark.asyncio
@respx.mock
async def test_retry_500():
    route = respx.get(DEFAULT_BASE_URL + "api/Configuration/getClientVersion").mock(
        side_effect=[httpx.Response(500), httpx.Response(200, json={"v": "5.1.3"})]
    )
    async with WepodClient(max_retries=2) as z:
        out = await z.configuration.get_client_version()
    assert out == {"v": "5.1.3"}
    assert route.call_count == 2
