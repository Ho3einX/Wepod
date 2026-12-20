from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
from typing import Any, Optional

import httpx

from .endpoints import NAMESPACES
from .exceptions import (
    WepodAPIError,
    WepodAuthError,
    WepodError,
    WepodRateLimitError,
)

DEFAULT_BASE_URL = "https://api.wepod.ir/"
WEB_BASE_URL = "https://web.wepod.ir/"

__version__ = "0.1.0"


@dataclass
class DeviceInfo:
    device_name: str = "WepodPy"
    device_os: str = "Android"
    device_os_version: str = "13"
    app_version: str = "5.1.3"

    def as_body(self) -> dict:
        return {
            "deviceName": self.device_name,
            "deviceOs": self.device_os,
            "deviceOsVersion": self.device_os_version,
            "appVersion": self.app_version,
        }


@dataclass
class Session:
    access_token: Optional[str] = None
    refresh_token: Optional[str] = None
    device_id: Optional[str] = None
    key_id: Optional[str] = None
    extra: dict = field(default_factory=dict)


class WepodClient:

    def __init__(
        self,
        *,
        base_url: str = DEFAULT_BASE_URL,
        device: Optional[DeviceInfo] = None,
        session: Optional[Session] = None,
        language: str = "fa",
        timeout: float = 30.0,
        max_retries: int = 2,
        http2: bool = True,
        max_connections: int = 100,
        headers: Optional[dict] = None,
        verify: bool = True,
    ) -> None:
        self.base_url = base_url
        self._device = device or DeviceInfo()
        self.session = session or Session()
        self.language = language
        self.max_retries = max_retries
        self._extra_headers = headers or {}

        limits = httpx.Limits(
            max_connections=max_connections,
            max_keepalive_connections=max_connections,
        )
        self._http = httpx.AsyncClient(
            base_url=self.base_url,
            http2=http2,
            timeout=timeout,
            limits=limits,
            verify=verify,
        )

        for attr, cls in NAMESPACES.items():
            setattr(self, attr, cls(self))

    @property
    def device_info(self) -> DeviceInfo:
        return self._device

    async def __aenter__(self) -> "WepodClient":
        return self

    async def __aexit__(self, *exc) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        await self._http.aclose()

    def _build_headers(self, extra: Optional[dict] = None) -> dict:
        h = {
            "Accept": "application/json",
            "Content-Type": "application/json",
            "Accept-Language": self.language,
            "platform": "android",
            "version": self._device.app_version,
            "app-version": self._device.app_version,
            "User-Agent": f"WepodPy/{__version__}",
        }
        if self.session.device_id:
            h["deviceId"] = self.session.device_id
        if self.session.key_id:
            h["keyId"] = self.session.key_id
        if self.session.access_token:
            h["Authorization"] = f"Bearer {self.session.access_token}"
        h.update(self._extra_headers)
        if extra:
            h.update(extra)
        return h

    async def _request(
        self,
        method: str,
        path: str,
        *,
        json: Any = None,
        params: Optional[dict] = None,
        headers: Optional[dict] = None,
        raw: bool = False,
        **kw,
    ) -> Any:
        url = path if path.startswith("http") else path.lstrip("/")
        last_exc: Optional[Exception] = None
        for attempt in range(self.max_retries + 1):
            try:
                resp = await self._http.request(
                    method,
                    url,
                    json=json,
                    params=params,
                    headers=self._build_headers(headers),
                    **kw,
                )
            except httpx.TransportError as e:
                last_exc = e
                await asyncio.sleep(0.4 * (attempt + 1))
                continue

            if resp.status_code == 429:
                if attempt < self.max_retries:
                    await asyncio.sleep(float(resp.headers.get("Retry-After", 1.0)))
                    continue
                raise WepodRateLimitError(429, "Too Many Requests", _safe_json(resp))
            if resp.status_code in (401, 403):
                raise WepodAuthError(f"authentication failed ({resp.status_code})")
            if resp.status_code >= 500 and attempt < self.max_retries:
                await asyncio.sleep(0.5 * (attempt + 1))
                continue
            if resp.status_code >= 400:
                raise WepodAPIError(resp.status_code, resp.text[:500], _safe_json(resp))

            if raw:
                return resp
            return _safe_json(resp)

        raise WepodError(f"request failed after {self.max_retries + 1} tries: {last_exc}")

    async def call(self, method: str, path: str, **kw) -> Any:
        return await self._request(method.upper(), path, **kw)

    async def validate_username(self, username: str) -> Any:
        return await self._request(
            "POST", "oauth2/api/v4/auth/validateUsername", json={"username": username}
        )

    async def authorize(self, username: str, **extra) -> Any:
        body = {"username": username}
        body.update(extra)
        return await self._request("POST", "oauth2/api/v4/auth/authorize", json=body)

    async def verify(self, otp: str, **extra) -> Any:
        body = {"otp": otp}
        body.update(extra)
        data = await self._request("POST", "oauth2/api/v4/auth/verify", json=body)
        self._store_tokens(data)
        return data

    async def get_token_by_auth_code(self, auth_code: str, **extra) -> Any:
        body = {"authCode": auth_code}
        body.update(extra)
        data = await self._request(
            "POST", "oauth2/api/v4/token/getByAuthCode", json=body
        )
        self._store_tokens(data)
        return data

    async def refresh(self) -> Any:
        body = {"refreshToken": self.session.refresh_token}
        data = await self._request("POST", "oauth2/api/v4/token/refresh", json=body)
        self._store_tokens(data)
        return data

    async def logout(self) -> Any:
        return await self._request("POST", "oauth2/api/v4/device/logout", json={})

    def set_access_token(self, token: str, refresh: Optional[str] = None) -> None:
        self.session.access_token = token
        if refresh:
            self.session.refresh_token = refresh

    def _store_tokens(self, data: Any) -> None:
        for k in ("accessToken", "access_token", "token"):
            v = _dig(data, k) or _dig(data, "result", k)
            if v:
                self.session.access_token = v
                break
        for k in ("refreshToken", "refresh_token"):
            v = _dig(data, k) or _dig(data, "result", k)
            if v:
                self.session.refresh_token = v
                break

    @staticmethod
    async def gather(*coros):
        return await asyncio.gather(*coros)


def _safe_json(resp: httpx.Response) -> Any:
    try:
        return resp.json()
    except Exception:
        return resp.text


def _dig(data: Any, *keys) -> Any:
    cur = data
    for k in keys:
        if isinstance(cur, dict) and k in cur:
            cur = cur[k]
        else:
            return None
    return cur
