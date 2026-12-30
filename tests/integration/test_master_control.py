"""Behavioral regressions for bounded control with an in-memory port."""

import asyncio
import copy
import importlib.util
import unittest

from asm_test_paths import COMPONENT

_spec = importlib.util.spec_from_file_location("asm_master_control_test", COMPONENT / "master_control.py")
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
MasterController = _module.MasterController
MasterControlError = _module.MasterControlError

MASTER, POWER, BULB = "light.fixture_master", "switch.fixture_power", "light.fixture_bulb"


class Port:
    """Synthetic HA state machine. Only simulated reports update bulb state."""

    def __init__(self, power="off"):
        self.states = {
            POWER: {"state": power, "changed": 1, "attributes": {}},
            BULB: {"state": "on", "reported": 2, "attributes": {"color_mode": "hs", "hs_color": [0, 65.7]}},
        }
        self.calls = []
        self.fail_action = None
        self.auto_reconnect = True
        self.auto_report = True
        self.time = 2

    def state(self, entity):
        return copy.deepcopy(self.states[entity])

    def power(self, state):
        self.time += 1
        self.states[POWER].update(state=state, changed=self.time)

    def publish(self, state="on", **attrs):
        self.time += 1
        self.states[BULB].update(state=state, reported=self.time)
        self.states[BULB]["attributes"].update(attrs)

    async def call(self, domain, service, data):
        self.calls.append((domain, service, data))
        if self.fail_action == (domain, service):
            raise RuntimeError("Channel is closed")
        state = "on" if service == "turn_on" else "off"
        if data["entity_id"] == POWER:
            self.power(state)
            if self.auto_reconnect and state == "on":
                self.publish("off")
        elif self.auto_report:
            self.publish(state)


class MasterControlTest(unittest.IsolatedAsyncioTestCase):
    def controller(self, **kwargs):
        config = {"readiness_timeout": .03, "read_timeout": .1, "feedback_timeout": .03, "state_timeout": .02}
        config.update(kwargs)
        return MasterController(**config)

    async def control(self, controller, port, operation="turn_on", payload=None):
        return await controller.control(MASTER, POWER, BULB, operation, payload or {}, port)

    def simulated(self, on_tick=None, **options):
        # Deadlines and partial reports must not depend on host scheduling.
        elapsed = 0.0

        async def sleep(delay):
            nonlocal elapsed
            elapsed += delay
            await asyncio.sleep(0)
            if on_tick:
                on_tick(elapsed)

        return self.controller(clock=lambda: elapsed, sleep=sleep, **options)

    async def test_matter_refuses_to_switch_on_with_unconfirmed_power(self):
        for value in ("unknown", "unavailable"):
            port = Port(power=value)
            with self.subTest(power=value), self.assertRaisesRegex(MasterControlError, "power_unavailable"):
                await self.control(self.controller(), port)
            self.assertEqual(port.calls, [])

    async def test_stale_report_older_than_or_equal_to_relay_cannot_prove_readiness(self):
        for stamp in (None, 2, 3):
            port = Port()
            port.auto_reconnect = False
            port.states[BULB]["reported"] = stamp
            with self.subTest(stamp=stamp), self.assertRaisesRegex(MasterControlError, "readiness_timeout"):
                await self.control(self.simulated(), port)
            self.assertEqual(port.calls, [("switch", "turn_on", {"entity_id": POWER})])

    async def test_new_on_inherits_unfinished_startup_despite_cached_on(self):
        port = Port()
        port.auto_reconnect = False
        waiting, release = asyncio.Event(), asyncio.Event()

        async def wait(_):
            waiting.set()
            await release.wait()

        controller = self.controller(sleep=wait)
        first = asyncio.create_task(self.control(controller, port))
        await asyncio.wait_for(waiting.wait(), 1)
        second = asyncio.create_task(self.control(controller, port, payload={"brightness": 90}))
        await asyncio.sleep(0)
        port.publish("off", brightness=90)
        release.set()
        old, latest = await asyncio.gather(first, second)
        self.assertEqual(old["status"], "superseded")
        self.assertTrue(latest["readiness_verified"])
        self.assertEqual(port.calls, [("switch", "turn_on", {"entity_id": POWER}),
                                      ("light", "turn_on", {"entity_id": BULB, "brightness": 90})])

    async def test_cancelled_relay_activation_requires_read_before_next_command(self):
        controller, port = self.controller(), Port()
        port.auto_reconnect = False
        activated = asyncio.Event()
        call = port.call

        async def pause_after_relay(domain, service, data):
            await call(domain, service, data)
            if domain == "switch":
                activated.set()
                await asyncio.Event().wait()

        port.call = pause_after_relay
        first = asyncio.create_task(self.control(controller, port))
        await asyncio.wait_for(activated.wait(), 1)
        first.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await first
        self.assertEqual(port.states[POWER]["state"], "on")
        with self.assertRaisesRegex(MasterControlError, "readiness_timeout"):
            await self.control(controller, port)
        self.assertEqual(len(port.calls), 1)
        port.publish("off")
        self.assertTrue((await self.control(controller, port))["readiness_verified"])
        self.assertEqual([call[:2] for call in port.calls], [("switch", "turn_on"), ("light", "turn_on")])

    async def test_readiness_timeout_keeps_blocking_until_pair_recovers(self):
        controller, port = self.simulated(), Port()
        port.auto_reconnect = False
        for _ in range(2):
            with self.assertRaisesRegex(MasterControlError, "readiness_timeout"):
                await self.control(controller, port)
        self.assertEqual(port.calls, [("switch", "turn_on", {"entity_id": POWER})])
        port.publish("off")
        self.assertTrue((await self.control(controller, port))["readiness_verified"])

    async def test_fast_power_return_rechecks_only_the_switched_pair(self):
        controller, port = self.simulated(), Port("on")
        await self.control(controller, port, "turn_off")
        port.power("on")
        other = Port("on")
        self.assertEqual((await self.control(controller, other))["status"], "on")
        with self.assertRaisesRegex(MasterControlError, "readiness_timeout"):
            await self.control(controller, port)
        self.assertEqual(len(port.calls), 2)
        port.publish("on")
        self.assertTrue((await self.control(controller, port))["readiness_verified"])

    async def test_relay_on_without_feedback_stops_before_read_or_bulb_command(self):
        port = Port()
        async def call(domain, service, data):
            port.calls.append((domain, service, data))
        port.call = call
        with self.assertRaises(MasterControlError) as caught:
            await self.control(self.controller(), port)
        self.assertEqual(caught.exception.code, "power_on_verification_failed")
        self.assertEqual(port.calls, [("switch", "turn_on", {"entity_id": POWER})])

    async def test_power_drop_during_startup_stops_before_bulb_command(self):
        port = Port()
        port.auto_reconnect = False
        with self.assertRaisesRegex(MasterControlError, "power_on_verification_failed"):
            await self.control(self.simulated(lambda _: port.power("off")), port)
        self.assertEqual(port.calls, [("switch", "turn_on", {"entity_id": POWER})])

    async def test_unavailable_bulb_needs_recovery_even_with_relay_on(self):
        port = Port("on")
        port.publish("unavailable")
        result = await self.control(self.simulated(lambda _: port.publish("on")), port)
        self.assertTrue(result["readiness_verified"])
        self.assertEqual(port.calls, [("light", "turn_on", {"entity_id": BULB})])

    async def test_unavailable_bulb_without_ha_recovery_receives_no_command(self):
        port = Port("on")
        port.states[BULB]["state"] = "unavailable"
        with self.assertRaises(MasterControlError) as caught:
            await self.control(self.controller(), port)
        self.assertEqual(caught.exception.code, "readiness_timeout")
        self.assertFalse(port.calls)

    async def test_already_unpowered_bulb_does_not_receive_off_even_with_cached_state(self):
        for state in ("on", "off", "unavailable"):
            with self.subTest(bulb=state):
                port = Port("off")
                port.states[BULB]["state"] = state
                result = await self.control(self.simulated(), port, "turn_off")
                self.assertEqual(result["status"], "power_only_off")
                self.assertEqual(result["warnings"][0]["code"], "power_already_off")
                self.assertEqual(port.calls, [("switch", "turn_off", {"entity_id": POWER})])

    async def test_power_cycle_between_polls_cannot_confirm_previous_request(self):
        port = Port("on")
        port.auto_report = False

        def cycle(_):
            port.power("off")
            port.power("on")
            port.publish(brightness=99)

        with self.assertRaisesRegex(MasterControlError, "power_on_verification_failed"):
            await self.control(self.simulated(cycle, feedback_timeout=.2), port, payload={"brightness": 99})
        self.assertEqual(port.calls, [("light", "turn_on", {"entity_id": BULB, "brightness": 99})])

    async def test_invalid_reported_color_is_rejected_before_tolerance_or_wraparound(self):
        for actual in ([720, 100], [-1, 100], [0, 101], [0, -1]):
            with self.subTest(actual=actual):
                expected = [0, 100 if actual[1] > 0 else 0]
                port = Port("on")
                port.publish(color_mode="hs", hs_color=actual)
                with self.assertRaisesRegex(MasterControlError, "ha_feedback_timeout"):
                    await self.control(self.simulated(), port, payload={"hs_color": expected})
                self.assertEqual(len(port.calls), 1)

    async def test_matter_reconnect_after_a_minute_waits_for_stable_readiness(self):
        port = Port()
        port.platform = "matter"
        port.auto_reconnect = False
        elapsed = 0

        def tick(now):
            nonlocal elapsed
            elapsed = now
            if now >= 111 and port.states[BULB]["state"] != "off":
                port.publish("off")
            elif 110.5 <= now < 111:
                port.publish("unavailable")
            elif 110 <= now < 110.5:
                port.publish("off")

        controller = self.simulated(tick)
        result = await self.control(controller, port)
        self.assertEqual(result["status"], "on")
        self.assertGreaterEqual(elapsed, 113.5)
        self.assertLess(elapsed, 114)
        self.assertEqual([x[0] for x in port.calls], ["switch", "light"])
        previous = elapsed
        await self.control(controller, port)
        self.assertEqual(elapsed, previous)

    async def test_matter_stabilization_cannot_extend_deadline_or_send_to_stale_bulb(self):
        port = Port()
        port.platform = "matter"
        ticks = []
        controller = self.simulated(ticks.append, matter_readiness_timeout=1)
        with self.assertRaisesRegex(MasterControlError, "readiness_timeout"):
            await self.control(controller, port)
        self.assertAlmostEqual(ticks[-1], 1)
        self.assertEqual([x[0] for x in port.calls], ["switch"])

    async def test_off_during_matter_stabilization_prevents_bulb_turn_on(self):
        port = Port()
        port.platform = "matter"
        started, resume = asyncio.Event(), asyncio.Event()

        async def pause(_):
            started.set()
            await resume.wait()

        controller = self.controller(sleep=pause)
        on = asyncio.create_task(self.control(controller, port))
        await asyncio.wait_for(started.wait(), 1)
        off = asyncio.create_task(self.control(controller, port, "turn_off"))
        await asyncio.sleep(0)
        resume.set()
        results = await asyncio.gather(on, off)
        self.assertEqual([r["status"] for r in results], ["superseded", "off"])
        self.assertNotIn(("light", "turn_on"), [x[:2] for x in port.calls])
        self.assertEqual(port.states[POWER]["state"], "off")

    async def test_matter_first_feedback_can_lag_behind_availability_without_resending(self):
        port = Port()
        port.platform = "matter"
        port.auto_report = False
        elapsed = 0

        def tick(now):
            nonlocal elapsed
            elapsed = now
            if now >= 53:
                port.publish(brightness=99)
            elif now >= 51:
                port.publish(brightness=11)

        result = await self.control(self.simulated(tick, feedback_timeout=6), port, payload={"brightness": 99})
        self.assertEqual(result["status"], "on")
        self.assertGreaterEqual(elapsed, 53)
        self.assertEqual([x[0] for x in port.calls], ["switch", "light"])

    async def test_matter_first_feedback_shares_startup_deadline_only_while_silent(self):
        for power, report, deadline in (("on", False, 6), ("off", False, 20), ("off", True, 8.5)):
            with self.subTest(power=power, report=report):
                port = Port(power)
                port.platform = "matter"
                port.auto_report = report
                ticks = []
                controller = self.simulated(ticks.append, matter_readiness_timeout=20, feedback_timeout=6)
                with self.assertRaisesRegex(MasterControlError, "ha_feedback_timeout"):
                    await self.control(controller, port, payload={"brightness": 123})
                self.assertAlmostEqual(ticks[-1], deadline, delta=.06)
                self.assertEqual(sum(call[0] == "light" for call in port.calls), 1)

    async def test_unavailable_bulb_off_reports_only_verified_relay_cut(self):
        port = Port("on")
        port.states[BULB]["state"] = "unavailable"
        result = await self.control(self.controller(), port, "turn_off")
        self.assertEqual(result["status"], "power_only_off")
        self.assertEqual(result["warnings"][0]["code"], "bulb_unavailable")
        self.assertEqual(port.calls, [("switch", "turn_off", {"entity_id": POWER})])
        self.assertEqual(port.states[POWER]["state"], "off")

    async def test_combined_rgb_and_level_require_one_consistent_final_state(self):
        for change in ("relay", "bulb", "color", "level", "ok"):
            with self.subTest(change=change):
                port = Port("on")
                port.auto_report = False

                def publish(elapsed):
                    if elapsed < .1:
                        port.publish(hs_color=[240, 100], brightness=20)
                    else:
                        port.publish("off" if change == "bulb" else "on",
                                     brightness=10 if change == "level" else 123,
                                     color_mode="color_temp" if change == "color" else "hs")
                        if change == "relay":
                            port.power("off")

                data = {"rgb_color": [0, 0, 255], "brightness": 123}
                controller = self.simulated(publish, feedback_timeout=.2)
                if change == "ok":
                    self.assertEqual((await self.control(controller, port, payload=data))["status"], "on")
                else:
                    code = "power_on_verification_failed" if change == "relay" else "ha_feedback_timeout"
                    with self.assertRaisesRegex(MasterControlError, code):
                        await self.control(controller, port, payload=data)
                self.assertEqual(port.calls, [("light", "turn_on", {"entity_id": BULB, **data})])

    async def test_readiness_deadline_never_sends_bulb_command(self):
        ticks = []
        port = Port()
        port.auto_reconnect = False
        with self.assertRaisesRegex(MasterControlError, "readiness_timeout") as caught:
            await self.control(self.simulated(ticks.append, readiness_timeout=.22), port)
        self.assertAlmostEqual(ticks[-1], .22)
        self.assertFalse(caught.exception.outcome["readiness_verified"])
        self.assertEqual(len(port.calls), 1)

    async def test_missing_or_unavailable_bulb_cannot_prove_ready(self):
        for state in ("unknown", "unavailable", None):
            port = Port("on")
            port.publish(state)
            with self.subTest(state=state), self.assertRaisesRegex(MasterControlError, "readiness_timeout"):
                await self.control(self.simulated(), port)
            self.assertFalse(port.calls)

    async def test_stale_saturation_waits_for_matching_ha_report(self):
        port = Port("on")
        result = await self.control(self.simulated(lambda _: port.publish(hs_color=[0, 100])),
                                    port, payload={"hs_color": [0, 100]})
        self.assertEqual(result["status"], "on")
        self.assertFalse(result["refreshed"])
        self.assertEqual(len(port.calls), 1)

    async def test_white_to_color_waits_for_right_saturation_without_rewriting(self):
        for request in ({"rgb_color": [0, 0, 255]}, {"hs_color": [240, 100]}):
            with self.subTest(request=request):
                port = Port("on")
                port.publish(color_mode="color_temp", brightness=84, color_temp_kelvin=4000)

                def publish(elapsed):
                    port.publish(color_mode="hs", hs_color=[239.5, 35 if elapsed < .1 else 100])

                data = {**request, "brightness": 84}
                controller = self.simulated(publish, feedback_timeout=.2)
                result = await self.control(controller, port, payload=data)
                self.assertEqual(result["status"], "on")
                self.assertEqual(port.calls, [("light", "turn_on", {"entity_id": BULB, **data})])

    async def test_color_feedback_aborts_when_power_is_lost(self):
        port = Port("on")
        with self.assertRaisesRegex(MasterControlError, "power_on_verification_failed"):
            await self.control(self.simulated(lambda _: port.power("off")), port, payload={"hs_color": [240, 100]})
        self.assertEqual(len(port.calls), 1)

    async def test_unchanged_color_needs_new_report_even_when_it_matches(self):
        port = Port("on")
        port.auto_report = False
        port.publish(hs_color=[0, 100])
        with self.assertRaisesRegex(MasterControlError, "ha_feedback_timeout"):
            await self.control(self.simulated(), port, payload={"hs_color": [0, 100]})
        self.assertEqual(len(port.calls), 1)

    async def test_unknown_feedback_never_claims_verified_color(self):
        for value in (None, [], [True, 100], [240, None], [float("inf"), 100]):
            with self.subTest(value=value):
                port = Port("on")
                port.publish(hs_color=value)
                with self.assertRaisesRegex(MasterControlError, "ha_feedback_timeout"):
                    await self.control(self.simulated(), port, payload={"hs_color": [0, 100]})
                self.assertEqual(len(port.calls), 1)

    async def test_action_error_is_not_retried(self):
        port = Port("on")
        port.fail_action = ("light", "turn_on")
        with self.assertRaises(MasterControlError) as caught:
            await self.control(self.controller(), port)
        self.assertEqual(caught.exception.code, "action_failed")
        self.assertIsInstance(caught.exception.__cause__, RuntimeError)
        self.assertEqual(len(port.calls), 1)

    async def test_plain_on_does_not_claim_success_for_unchanged_off_state(self):
        port = Port("on")
        port.publish("off")
        port.auto_report = False
        with self.assertRaisesRegex(MasterControlError, "ha_feedback_timeout"):
            await self.control(self.simulated(), port)
        self.assertEqual(len(port.calls), 1)

    async def test_plain_on_accepts_fresh_feedback_without_second_command(self):
        port = Port("on")
        port.publish("off")
        result = await self.control(self.simulated(), port)
        self.assertEqual(result["status"], "on")
        self.assertTrue(result["readiness_verified"])
        self.assertEqual(len(port.calls), 1)

    async def test_off_cuts_power_even_when_bulb_off_fails(self):
        port = Port("on")
        port.fail_action = ("light", "turn_off")
        result = await self.control(self.controller(), port, "turn_off")
        self.assertEqual(result["status"], "power_only_off")
        self.assertEqual(result["warnings"][0]["code"], "bulb_off_failed")
        self.assertEqual(port.states[POWER]["state"], "off")

    async def test_relay_off_failure_is_a_typed_error_not_success(self):
        port = Port("on")
        port.fail_action = ("switch", "turn_off")
        with self.assertRaises(MasterControlError) as caught:
            await self.control(self.controller(), port, "turn_off")
        self.assertEqual(caught.exception.code, "action_failed")
        self.assertEqual(len(port.calls), 2)
        self.assertIsInstance(caught.exception.__cause__, RuntimeError)

    async def test_relay_off_success_response_with_unchanged_state_is_error(self):
        port = Port("on")
        async def call(domain, service, data):
            port.calls.append((domain, service, data))
        port.call = call
        with self.assertRaises(MasterControlError) as caught:
            await self.control(self.controller(), port, "turn_off")
        self.assertEqual(caught.exception.code, "power_off_verification_failed")
        self.assertEqual(len(port.calls), 2)

    async def test_relay_off_accepts_delayed_report_without_repeating_command(self):
        port = Port("on")
        tasks = []
        async def publish():
            await asyncio.sleep(.02)
            port.states[POWER]["state"] = "off"
        async def call(domain, service, data):
            port.calls.append((domain, service, data))
            if domain == "switch":
                tasks.append(asyncio.create_task(publish()))
            else:
                port.publish("off")
        port.call = call
        result = await self.control(self.controller(state_timeout=.08), port, "turn_off")
        await asyncio.gather(*tasks)
        self.assertEqual(result["status"], "off")
        self.assertEqual(port.states[POWER]["state"], "off")
        self.assertEqual(len(port.calls), 2)

    def test_state_timeout_must_be_finite_positive(self):
        for value in (0, -1, float("nan"), float("inf")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.controller(state_timeout=value)

    async def test_hanging_bulb_off_is_bounded_and_power_still_cut(self):
        port = Port("on")
        original = port.call
        async def call(domain, service, data):
            if domain == "light":
                port.calls.append((domain, service, data))
                await asyncio.sleep(1)
            else:
                await original(domain, service, data)
        port.call = call
        result = await self.control(self.controller(read_timeout=.01), port, "turn_off")
        self.assertEqual(result["status"], "power_only_off")
        self.assertEqual(result["warnings"][0]["error_type"], "TimeoutError")
        self.assertTrue(result["warnings"][0]["outcome_uncertain"])
        self.assertEqual(port.states[POWER]["state"], "off")
        self.assertEqual(len(port.calls), 2)

    async def test_cold_level_waits_for_reconnect_and_recent_brightness(self):
        port = Port()
        port.auto_reconnect = False
        controls_seen = []

        def publish(elapsed):
            controls_seen.append(len(port.calls))
            port.publish(brightness=40 if elapsed >= .14 else 97)

        result = await self.control(self.simulated(publish, readiness_timeout=.2, feedback_timeout=.2),
                                    port, payload={"brightness": 40})
        self.assertEqual(result["status"], "on")
        self.assertTrue(result["readiness_verified"])
        self.assertEqual(controls_seen, [1, 2, 2])
        self.assertEqual(port.calls, [("switch", "turn_on", {"entity_id": POWER}),
                                      ("light", "turn_on", {"entity_id": BULB, "brightness": 40})])

    async def test_cold_level_persistent_mismatch_remains_a_failure(self):
        port = Port()
        port.publish(brightness=97)
        with self.assertRaisesRegex(MasterControlError, "ha_feedback_timeout"):
            await self.control(self.simulated(), port, payload={"brightness": 40})
        self.assertEqual(len(port.calls), 2)

    async def test_ha_can_confirm_feedback_without_repeating_brightness(self):
        port = Port("on")
        result = await self.control(self.simulated(lambda _: port.publish(brightness=128)),
                                    port, payload={"brightness": 128})
        self.assertFalse(result["refreshed"])
        self.assertEqual(len(port.calls), 1)

    async def test_low_brightness_mismatch_does_not_trigger_second_write(self):
        for requested, reported in ((1, -1), (1, 0), (1, 4), (3, 6), (255, 256)):
            with self.subTest(requested=requested, reported=reported):
                port = Port("on")
                port.states[BULB]["attributes"]["brightness"] = reported
                with self.assertRaises(MasterControlError) as caught:
                    await self.control(self.controller(), port, payload={"brightness": requested})
                self.assertEqual(caught.exception.code, "ha_feedback_timeout")
                self.assertEqual(len(port.calls), 1)

    async def test_commanded_on_accepts_delayed_ha_state_without_resending(self):
        port = Port("on")
        port.auto_report = False
        port.publish("off")
        result = await self.control(self.simulated(lambda _: port.publish()), port)
        self.assertEqual(result["status"], "on")
        self.assertTrue(result["readiness_verified"])
        self.assertEqual(len(port.calls), 1)

    async def test_color_and_level_accept_debounced_ha_publication(self):
        cases = (({"hs_color": [0, 100]}, {"hs_color": [0, 100]}),
                 ({"color_temp_kelvin": 2700}, {"color_mode": "color_temp", "color_temp_kelvin": 2702}),
                 ({"brightness": 77}, {"brightness": 76}))
        for payload, attrs in cases:
            with self.subTest(payload=payload):
                port = Port("on")
                result = await self.control(self.simulated(lambda _: port.publish(**attrs)), port, payload=payload)
                self.assertEqual(result["status"], "on")
                self.assertEqual(len(port.calls), 1)

    async def test_persistent_mismatch_still_fails_at_bounded_settlement_deadline(self):
        for payload in ({}, {"hs_color": [240, 100]}, {"brightness": 77}):
            with self.subTest(payload=payload):
                port = Port("on")
                port.auto_report = False
                ticks = []
                with self.assertRaisesRegex(MasterControlError, "ha_feedback_timeout"):
                    await self.control(self.simulated(ticks.append, feedback_timeout=.12), port, payload=payload)
                self.assertAlmostEqual(ticks[-1], .12)
                self.assertEqual(len(port.calls), 1)

    async def test_off_supersedes_operation_waiting_for_ha_state_publication(self):
        await self.check_supersession({"brightness": 77})

    async def test_off_supersedes_color_during_feedback(self):
        await self.check_supersession({"hs_color": [240, 100]})

    async def check_supersession(self, payload):
        port = Port("on")
        waiting, release = asyncio.Event(), asyncio.Event()
        async def sleep(delay):
            if delay > 0:
                waiting.set()
                await release.wait()
            else:
                await asyncio.sleep(0)
        controller = self.controller(state_timeout=.15, sleep=sleep)
        first = asyncio.create_task(self.control(controller, port, payload=payload))
        await asyncio.wait_for(waiting.wait(), 1)
        off = asyncio.create_task(self.control(controller, port, "turn_off"))
        await asyncio.sleep(0)
        release.set()
        outcomes = await asyncio.gather(first, off)
        self.assertEqual([item["status"] for item in outcomes], ["superseded", "off"])
        self.assertEqual([call[:2] for call in port.calls],
                         [("light", "turn_on"), ("light", "turn_off"), ("switch", "turn_off")])
        self.assertEqual(port.states[POWER]["state"], "off")

    async def test_color_temperature_outside_tolerance_remains_error(self):
        port = Port("on")
        port.publish(color_mode="color_temp", color_temp_kelvin=5300)
        with self.assertRaisesRegex(MasterControlError, "ha_feedback_timeout"):
            await self.control(self.simulated(), port, payload={"color_temp_kelvin": 5500})
        self.assertEqual(len(port.calls), 1)

    async def test_off_supersedes_reconnecting_and_pending_on(self):
        port = Port()
        port.auto_reconnect = False
        started, finish = asyncio.Event(), asyncio.Event()

        async def wait(_):
            started.set()
            await finish.wait()

        controller = self.controller(sleep=wait)
        first = asyncio.create_task(self.control(controller, port))
        await started.wait()
        pending = asyncio.create_task(self.control(controller, port))
        await asyncio.sleep(0)
        off = asyncio.create_task(self.control(controller, port, "turn_off"))
        await asyncio.sleep(0)
        finish.set()
        outcomes = await asyncio.gather(first, pending, off)
        self.assertEqual([item["status"] for item in outcomes], ["superseded", "superseded", "off"])
        self.assertFalse(any(domain == "light" and service == "turn_on" for domain, service, _ in port.calls))
        self.assertEqual(port.states[POWER]["state"], "off")

    async def test_rgb_cct_and_brightness_tolerances(self):
        for payload, attrs in (({"rgb_color": [0, 0, 255]}, {"color_mode": "hs", "hs_color": [239.5, 100]}),
                               ({"hs_color": [359, 100]}, {"color_mode": "hs", "hs_color": [1, 99]}),
                               ({"color_temp_kelvin": 5500}, {"color_mode": "color_temp", "color_temp_kelvin": 5524}),
                               ({"brightness": 1}, {"brightness": 1}),
                               ({"brightness": 1}, {"brightness": 2}),
                               ({"brightness": 128}, {"brightness": 131}),
                               ({"brightness": 255}, {"brightness": 254})):
            with self.subTest(payload=payload):
                port = Port("on")
                port.states[BULB]["attributes"] = attrs
                result = await self.control(self.controller(), port, payload=payload)
                self.assertEqual(result["status"], "on")

    async def test_invalid_request_cannot_reach_port(self):
        for payload in ({"hs_color": [0, float("nan")]}, {"brightness": True}, {"brightness": 0}, {"arbitrary": 1},
                        {"rgb_color": [255, 0, 0], "color_temp_kelvin": 3000}):
            port = Port()
            with self.assertRaises(MasterControlError):
                await self.control(self.controller(), port, payload=payload)
            self.assertFalse(port.calls)
