"""Bounded relay/bulb control through an injected application port."""

from __future__ import annotations

import asyncio
import colorsys
import math
import re
import time
from typing import Any, Callable, Protocol


class MasterControlPort(Protocol):
    def state(self, entity_id: str) -> dict[str, Any]: ...

    async def call(self, domain: str, service: str, data: dict[str, Any]) -> None: ...


class MasterControlError(Exception):
    """A failed operation, retaining its cause and structured outcome."""

    def __init__(self, code: str, outcome: dict[str, Any]) -> None:
        super().__init__(code)
        self.code = code
        self.outcome = dict(outcome, status="error", error=code)


class _Superseded(Exception):
    pass


class MasterController:
    """Serialize each physical pair; a newer request invalidates older work.

    Every bulb must report its state to HA. No device reads are forced
    and no command is retried after an uncertain result.
    """

    def __init__(self, *, readiness_timeout: float = 25.0, matter_readiness_timeout: float = 120.0,
                 read_timeout: float = 4.0,
                 state_timeout: float = 2.0,
                 feedback_timeout: float = 6.0, clock=time.monotonic, sleep=asyncio.sleep) -> None:
        if any(not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0
               for value in (readiness_timeout, matter_readiness_timeout, read_timeout, state_timeout, feedback_timeout)):
            raise ValueError("timeouts must be positive")
        self.readiness_timeout = readiness_timeout
        self.matter_readiness_timeout = matter_readiness_timeout
        self.read_timeout = read_timeout
        self.state_timeout = state_timeout
        self.feedback_timeout = feedback_timeout
        self._clock = clock
        self._sleep = sleep
        self._locks: dict[tuple[str, str], asyncio.Lock] = {}
        self._generations: dict[tuple[str, str], int] = {}

    def invalidate(self) -> None:
        """Stop pending steps on configuration changes without resending actions."""
        for pair in self._generations:
            self._generations[pair] += 1

    async def control(self, master_entity: str, power_entity: str, feature_entity: str,
                      operation: str, payload: dict[str, Any], port: MasterControlPort) -> dict[str, Any]:
        outcome = {"status": "pending", "refreshed": False, "feedback": "ha_state",
                   "readiness_verified": False, "warnings": []}
        self._validate(master_entity, power_entity, feature_entity, operation, payload, outcome)
        payload = {key: list(value) if isinstance(value, (list, tuple)) else value
                   for key, value in payload.items()}
        pair = (power_entity, feature_entity)
        generation = self._generations.get(pair, 0) + 1
        self._generations[pair] = generation

        def current() -> None:
            if self._generations[pair] != generation:
                raise _Superseded

        try:
            async with self._locks.setdefault(pair, asyncio.Lock()):
                current()
                if operation == "turn_off":
                    await self._off(power_entity, feature_entity, port, current, outcome)
                else:
                    def powered() -> bool:
                        return port.state(power_entity).get("state") == "on"

                    if port.state(power_entity)["state"] not in {"on", "off"}:
                        raise MasterControlError("power_unavailable", outcome)
                    switching_on = not powered()
                    if switching_on:
                        await port.call(power_entity.split(".", 1)[0], "turn_on", {"entity_id": power_entity})
                        if not await self._settled(powered, current):
                            raise MasterControlError("power_on_verification_failed", outcome)
                    # Always require a bulb report later than the current
                    # power transition, including after cancellation or restart.
                    await self._ha_on(power_entity, feature_entity, payload, port, current, outcome,
                                      switching_on=switching_on)
                    outcome["status"] = "on"
                return outcome
        except _Superseded:
            return dict(outcome, status="superseded")
        except MasterControlError:
            raise
        except Exception as err:
            raise MasterControlError("action_failed", outcome) from err

    async def _ha_on(self, power: str, feature: str, payload: dict[str, Any],
                     port: MasterControlPort, current, outcome: dict[str, Any], *, switching_on: bool) -> None:
        """Only inspect the state machine. Never force a cloud update or resend."""
        def ready() -> bool:
            relay = port.state(power)
            if relay.get("state") != "on":
                raise MasterControlError("power_on_verification_failed", outcome)
            bulb = port.state(feature)
            stamp = bulb.get("reported")
            since = relay.get("changed")
            return (bulb.get("state") in {"on", "off"} and stamp is not None
                    and since is not None and stamp > since)

        current()
        # Switched Matter lights can take more than a minute to rejoin.
        # The first available report can also precede command readiness.
        matter = getattr(port, "platform", None) == "matter"
        timeout = self.matter_readiness_timeout if matter else self.readiness_timeout
        deadline = self._clock() + timeout
        cold_start = switching_on or not ready()
        if cold_start:
            stable_after = None
            cycle = None

            def reconnected() -> bool:
                nonlocal stable_after, cycle
                if not ready():
                    stable_after = None
                    return False
                if not matter:
                    return True
                changed = port.state(power)["changed"]
                if stable_after is None or cycle != changed:
                    cycle = changed
                    stable_after = self._clock() + 2.5
                return self._clock() >= stable_after

            if not await self._settled(reconnected, current, deadline=deadline):
                raise MasterControlError("readiness_timeout", outcome)
        outcome["readiness_verified"] = True
        # A relay cycle between polls can leave the power state "on" again.
        # Reports from the new cycle cannot confirm this command.
        power_changed = port.state(power)["changed"]
        previous = port.state(feature)["reported"]
        await port.call("light", "turn_on", {"entity_id": feature, **payload})

        def fresh_report() -> bool:
            if port.state(power).get("changed") != power_changed:
                raise MasterControlError("power_on_verification_failed", outcome)
            return ready() and port.state(feature)["reported"] > previous

        # A rejoining bulb may initially appear available but publish no
        # updates for a while. Share the remaining startup budget with that
        # first report, then allow the usual interval for partial values.
        if matter and cold_start:
            first_deadline = max(deadline, self._clock() + self.feedback_timeout)
            if not await self._settled(fresh_report, current, deadline=first_deadline):
                raise MasterControlError("ha_feedback_timeout", outcome)

        def confirmed() -> bool:
            if not fresh_report():
                return False
            state = port.state(feature)
            return (state["state"] == "on"
                    and ("brightness" not in payload or self._matches_level(state, payload))
                    and (not payload.keys() & {"color_temp_kelvin", "hs_color", "rgb_color"}
                         or self.matches_color(state, payload)))

        if not await self._settled(confirmed, current, deadline=self._clock() + self.feedback_timeout):
            raise MasterControlError("ha_feedback_timeout", outcome)

    async def _settled(self, matches: Callable[[], bool], current: Callable[[], None],
                       *, deadline: float | None = None) -> bool:
        """Wait for HA state publication while allowing a newer operation to supersede this one."""
        if deadline is None:
            deadline = self._clock() + self.state_timeout
        while True:
            current()
            if matches():
                return True
            remaining = deadline - self._clock()
            if remaining <= 0:
                return False
            await self._sleep(min(0.05, remaining))

    async def _off(self, power: str, feature: str, port: MasterControlPort, current,
                   outcome: dict[str, Any]) -> None:
        failed = False
        try:
            initial = port.state(feature)
            if port.state(power).get("state") == "off":
                # A disconnected bulb may still have a cached "on" state.
                failed = True
                outcome["warnings"].append({"code": "power_already_off", "outcome_uncertain": True})
            elif initial.get("state") not in {"on", "off"}:
                failed = True
                outcome["warnings"].append({"code": "bulb_unavailable", "outcome_uncertain": True})
            else:
                await asyncio.wait_for(port.call("light", "turn_off", {"entity_id": feature}), self.read_timeout)

                def confirmed_off() -> bool:
                    state = port.state(feature)
                    return (state.get("state") == "off" and state.get("reported") is not None
                            and initial.get("reported") is not None and state["reported"] > initial["reported"])

                if not await self._settled(confirmed_off, current):
                    failed = True
                    outcome["warnings"].append({"code": "bulb_off_unconfirmed", "outcome_uncertain": True})
        except _Superseded:
            raise
        except Exception as err:
            failed = True
            outcome["warnings"].append({"code": "bulb_off_failed", "error_type": type(err).__name__,
                                        "outcome_uncertain": isinstance(err, TimeoutError)})
        current()
        # Cutting power must still happen when the bulb command failed.
        await port.call(power.split(".", 1)[0], "turn_off", {"entity_id": power})
        current()
        await self._sleep(0)
        current()
        deadline = self._clock() + self.state_timeout
        while port.state(power).get("state") != "off":
            remaining = deadline - self._clock()
            if remaining <= 0:
                raise MasterControlError("power_off_verification_failed", outcome)
            await self._sleep(min(0.05, remaining))
            current()
        outcome["status"] = "power_only_off" if failed else "off"

    @staticmethod
    def _number(value: Any) -> bool:
        return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)

    @classmethod
    def _validate(cls, master, power, feature, operation, payload, outcome) -> None:
        valid_entities = all(isinstance(value, str) and re.fullmatch(pattern, value)
                             for value, pattern in ((master, r"light\.[a-z0-9_]+"),
                                                    (power, r"(?:switch|light)\.[a-z0-9_]+"),
                                                    (feature, r"light\.[a-z0-9_]+")))
        valid = valid_entities and len({master, power, feature}) == 3
        valid = valid and isinstance(operation, str) and operation in {"turn_on", "turn_off"} and isinstance(payload, dict)
        if not valid:
            raise MasterControlError("invalid_request", outcome)
        if set(payload) - {"brightness", "hs_color", "rgb_color", "color_temp_kelvin"}:
            raise MasterControlError("invalid_payload", outcome)
        color_keys = set(payload) & {"hs_color", "rgb_color", "color_temp_kelvin"}
        valid = len(color_keys) <= 1 and (operation != "turn_off" or not payload)
        for key, value in payload.items():
            if key == "brightness":
                valid = valid and type(value) is int and 1 <= value <= 255
            elif key == "color_temp_kelvin":
                valid = valid and type(value) is int and value > 0
            elif key == "hs_color":
                valid = valid and isinstance(value, (list, tuple)) and len(value) == 2
                valid = valid and all(cls._number(v) for v in value) and 0 <= value[0] <= 360 and 0 <= value[1] <= 100
            else:
                valid = valid and isinstance(value, (list, tuple)) and len(value) == 3
                valid = valid and all(type(v) is int and 0 <= v <= 255 for v in value)
        if not valid:
            raise MasterControlError("invalid_payload", outcome)

    @classmethod
    def matches_color(cls, state: dict[str, Any], payload: dict[str, Any]) -> bool:
        attrs = state.get("attributes") or {}
        if "color_temp_kelvin" in payload:
            actual, expected = attrs.get("color_temp_kelvin"), payload["color_temp_kelvin"]
            return (attrs.get("color_mode") == "color_temp" and cls._number(actual)
                    and abs(actual - expected) <= max(50, expected * 0.01))
        if attrs.get("color_mode") not in {"hs", "rgb", "rgbw", "rgbww", "xy"}:
            return False
        actual = attrs.get("hs_color")
        if not isinstance(actual, (list, tuple)) or len(actual) != 2 or not all(cls._number(v) for v in actual):
            return False
        if not (0 <= actual[0] <= 360 and 0 <= actual[1] <= 100):
            return False
        expected = payload.get("hs_color")
        if expected is None:
            hue, saturation, _ = colorsys.rgb_to_hsv(*(v / 255 for v in payload["rgb_color"]))
            expected = (hue * 360, saturation * 100)
        hue_error = abs((actual[0] - expected[0] + 180) % 360 - 180)
        return abs(actual[1] - expected[1]) <= 2 and (expected[1] <= 2 or hue_error <= 3)

    @classmethod
    def _matches_level(cls, state: dict[str, Any], payload: dict[str, Any]) -> bool:
        actual = (state.get("attributes") or {}).get("brightness")
        if not cls._number(actual) or not 1 <= actual <= 255:
            return False
        expected = payload["brightness"]
        # Near the minimum, allow one step of Matter/HA rounding. The usual
        # three-step tolerance would accept quadruple the requested level.
        tolerance = 1 if min(actual, expected) <= 3 else 3
        return abs(actual - expected) <= tolerance
