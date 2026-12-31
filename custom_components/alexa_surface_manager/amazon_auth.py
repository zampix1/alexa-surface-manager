"""Independent Amazon enrollment. Only a refresh token and identity persist."""

from __future__ import annotations

import asyncio
from collections.abc import Callable, Mapping
from contextlib import contextmanager
import re
import time
from typing import Any
from urllib.parse import parse_qsl, urlencode, urlsplit

from homeassistant.exceptions import HomeAssistantError
from yarl import URL

AUTH = "amazon_auth"
MARKETPLACES = (
    "amazon.ca", "amazon.co.jp", "amazon.co.uk", "amazon.com", "amazon.com.au",
    "amazon.com.br", "amazon.com.mx", "amazon.de", "amazon.es", "amazon.fr",
    "amazon.in", "amazon.it",
)
_TIMEOUT = 30
_COOKIE_TTL = 600


def enrollment_domain(market: str) -> str:
    """The Alexa sign-in form returns HTTP 404 on the Italian storefront."""
    if market not in MARKETPLACES:
        raise ValueError("Unsupported marketplace")
    return "amazon.com" if market == "amazon.it" else market


def login_url(flow: Any, market: str) -> str:
    """Keep the SDK-generated challenge and callback together on the sign-in host."""
    host = f"www.{enrollment_domain(market)}"
    url = urlsplit(flow.oauth_url)
    query = parse_qsl(url.query, keep_blank_values=True)
    callbacks = [v for k, v in query if k == "openid.return_to"]
    if (url.scheme != "https" or url.netloc != host or url.path != "/ap/register"
            or url.fragment or callbacks != [f"https://{host}/ap/maplanding"]):
        raise ValueError("Unexpected sign-in destination")
    if market == "amazon.it":
        query = [(k, v) for k, v in query if k != "language"]
        query.append(("language", "it_IT"))
        return url._replace(query=urlencode(query, safe=":/")).geturl()
    return flow.oauth_url


async def async_library(hass: Any) -> Any:
    """Load on first cloud use, after Core has resolved other integrations' requirements."""
    from homeassistant.helpers.importlib import async_import_module

    try:
        return await async_import_module(hass, "alexapy")
    except ImportError:
        # A conflicting or incomplete shared install must follow the same
        # setup guidance as a library missing the enrollment API.
        return None


def supported_library(alexapy: Any) -> bool:
    """A conflicting version must never fall back to another login method."""
    return all(hasattr(alexapy, api) for api in (
        "EnrollmentFlow", "TokenManager", "DeviceCredentials", "AuthTerminalError", "EnrollmentError",
    ))


def valid_auth(data: Any) -> bool:
    """Check stored data before it can determine a token destination."""
    return (
        isinstance(data, Mapping)
        and data.get("domain") in MARKETPLACES
        and isinstance(data.get("serial"), str)
        and bool(re.fullmatch(r"[a-fA-F0-9]{32}", data["serial"]))
        and isinstance(data.get("refresh_token"), str)
        and bool(data["refresh_token"].strip())
        and (data.get("customer_id") is None or isinstance(data["customer_id"], str))
    )


class _AuthTransport:
    """Permit alexapy's four enrollment/token POSTs only, without redirects."""

    def __init__(self, http: Any, domain: str) -> None:
        self.http = http
        issuer = enrollment_domain(domain)
        self.endpoints = {
            f"https://api.{issuer}/auth/register",
            f"https://api.{issuer}/auth/token",
            f"https://api.{issuer}/auth/deregister",
            f"https://www.{domain}/ap/exchangetoken/cookies",
        }

    def post(self, url: str, **kwargs: Any) -> Any:
        if url not in self.endpoints:
            raise ValueError("Invalid enrollment endpoint")
        return self.http.post(url, allow_redirects=False, **kwargs)


def _new_session(hass: Any) -> Any:
    """Isolate cookies while sharing the Home Assistant connector."""
    from homeassistant.helpers.aiohttp_client import async_create_clientsession

    return async_create_clientsession(hass, auto_cleanup=False)


@contextmanager
def _transport(hass: Any, domain: str):
    if domain not in MARKETPLACES:
        raise ValueError("Unsupported marketplace")
    http = _new_session(hass)
    try:
        yield _AuthTransport(http, domain)
    finally:
        http.detach()


class InvalidRedirect(ValueError):
    """The pasted URL was rejected locally, before contacting the provider."""


async def async_register(
    hass: Any, flow: Any, pasted: str, *, market: str, alexapy: Any,
) -> dict[str, Any]:
    """Accept only the redirect for this enrollment. Never request the pasted URL."""
    try:
        if flow.domain != enrollment_domain(market) or not isinstance(pasted, str) or len(pasted) > 16384:
            raise ValueError
        url = urlsplit(pasted.strip())
        if (url.scheme != "https" or url.netloc != f"www.{flow.domain}"
                or url.path != "/ap/maplanding" or url.fragment):
            raise ValueError
        code = flow.parse_redirect_url(pasted)
    except (ValueError, TypeError, alexapy.EnrollmentError):
        raise InvalidRedirect("invalid_redirect") from None
    with _transport(hass, market) as transport:
        async with asyncio.timeout(_TIMEOUT):
            device = await flow.async_register(transport, code)
    # mac_dms is not required for the GraphQL API. Never persist it.
    auth = {
        "domain": market,
        "serial": flow.serial,
        "customer_id": device.customer_id,
        "refresh_token": device.refresh_token,
    }
    if not valid_auth(auth):
        raise ValueError("invalid_auth")
    return auth


def _manager(alexapy: Any, auth: Mapping[str, Any], *, regional: bool = False) -> Any:
    """Use the issuer for device tokens and the selected marketplace for cookies."""
    domain = auth["domain"] if regional else enrollment_domain(auth["domain"])
    credentials = alexapy.DeviceCredentials(
        refresh_token=auth["refresh_token"], domain=domain,
        serial=auth["serial"], customer_id=auth.get("customer_id"),
    )
    return alexapy.TokenManager(credentials)


async def async_revoke(hass: Any, auth: Any) -> bool:
    """Best-effort removal of ASM's own enrollment. Never expose API errors."""
    if not auth:
        return True
    if not valid_auth(auth):
        return False
    try:
        alexapy = await async_library(hass)
        if not supported_library(alexapy):
            return False
        with _transport(hass, auth["domain"]) as transport:
            async with asyncio.timeout(_TIMEOUT):
                manager = _manager(alexapy, auth)
                await manager.async_refresh_access_token(transport)
                return await manager.async_deregister(transport)
    except Exception:  # noqa: BLE001 - token errors can contain private details
        return False


class AmazonSession:
    """A short-lived cookie jar scoped to one Alexa web host."""

    def __init__(self, http: Any, origin: str, source: AmazonSessions) -> None:
        self.http = http
        self.origin = origin
        self.source = source

    async def close(self) -> None:
        self.http.detach()

    async def request(self, method: str, path: str, data: Any) -> Any:
        # A batch or retry may outlive the entry that started it.
        self.source.ensure_active()
        from alexapy.const import PITANGUI_API_USER_AGENT

        csrf = self.http.cookie_jar.filter_cookies(URL(self.origin)).get("csrf")
        if not csrf or not csrf.value:
            self.source.clear()
            raise HomeAssistantError("Alexa session unavailable: missing CSRF cookie")
        async with asyncio.timeout(_TIMEOUT):
            async with self.http.request(
                method, self.origin + path, json=data, allow_redirects=False,
                headers={"csrf": csrf.value, "Referer": self.origin + "/spa/index.html",
                         "User-Agent": PITANGUI_API_USER_AGENT},
            ) as response:
                if response.status in (401, 403):
                    self.source.clear()
                # Buffer before release to bound the complete request.
                await response.read()
                return response


class AmazonSessions:
    """Reuse only a short-lived cookie snapshot within one ASM client."""

    def __init__(self, *, active: Callable[[], bool] | None = None) -> None:
        self._active = active
        self._lock = asyncio.Lock()
        self.clear()

    def ensure_active(self) -> None:
        """Reject a replaced or unloaded registration before using its session."""
        if self._active is not None and not self._active():
            self.clear()
            raise HomeAssistantError("Alexa session unavailable: reconfigure Alexa Surface Manager") from None

    def clear(self) -> None:
        self._cookies: dict[str, str] = {}
        self._expires = 0.0

    async def _refresh(
        self, hass: Any, alexapy: Any, auth: Mapping[str, Any], http: Any, origin: str,
    ) -> None:
        domain = auth["domain"]
        manager = _manager(alexapy, auth)
        with _transport(hass, domain) as transport:
            await manager.async_refresh_access_token(transport)
            self.ensure_active()
            if enrollment_domain(domain) != domain:
                manager = _manager(alexapy, auth, regional=True)
            received = await manager.async_exchange_cookies(transport)
        self.ensure_active()
        cookies = received.get(f".{domain}", {})
        if not any(k != "csrf" and v for k, v in cookies.items()):
            raise ValueError("Missing session cookies")
        http.cookie_jar.update_cookies(cookies, URL(origin))
        if not cookies.get("csrf"):
            for path in ("/spa/index.html", "/api/language", "/api/strings"):
                self.ensure_active()
                async with http.get(origin + path, allow_redirects=False) as response:
                    if response.status in (401, 403, 429) or response.status >= 500:
                        break
                if http.cookie_jar.filter_cookies(URL(origin)).get("csrf"):
                    break
        self.ensure_active()
        current = http.cookie_jar.filter_cookies(URL(origin))
        if not current.get("csrf") or not current["csrf"].value:
            raise ValueError("Missing CSRF")
        self._cookies = {key: cookie.value for key, cookie in current.items()}
        self._expires = time.monotonic() + _COOKIE_TTL

    async def open(self, hass: Any, auth: Mapping[str, Any], entry: Any) -> AmazonSession:
        alexapy = await async_library(hass)
        if not supported_library(alexapy):
            raise HomeAssistantError("Installed alexapy version does not support ASM sign-in")
        if not valid_auth(auth):
            raise HomeAssistantError("Alexa session unavailable: reconfigure Alexa Surface Manager")
        origin = f"https://alexa.{auth['domain']}"
        http = _new_session(hass)
        try:
            async with asyncio.timeout(_TIMEOUT), self._lock:
                self.ensure_active()
                if time.monotonic() >= self._expires:
                    self.clear()
                    await self._refresh(hass, alexapy, auth, http, origin)
                else:
                    http.cookie_jar.update_cookies(self._cookies, URL(origin))
                return AmazonSession(http, origin, self)
        except BaseException as exc:
            http.detach()
            if not isinstance(exc, Exception):
                raise
            self.ensure_active()
            if isinstance(exc, alexapy.AuthTerminalError):
                if entry is not None and entry.data.get(AUTH) == auth:
                    entry.async_start_reauth(hass)
                raise HomeAssistantError("Alexa session unavailable: reconfigure Alexa Surface Manager") from None
            raise HomeAssistantError("Amazon sign-in temporarily unavailable. Try again later.") from None
