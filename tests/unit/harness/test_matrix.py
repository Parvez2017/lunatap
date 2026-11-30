# Copyright 2026 The Lunatap Authors
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Flows on several simulators at once: device specs, matching, the summary, isolation."""

import threading

import pytest

from lunatap.harness import matrix
from lunatap.harness.flows import FlowResult
from lunatap.harness.matrix import DeviceRun, describe_matrix, parse_devices, pick_simulator

IOS_26 = "com.apple.CoreSimulator.SimRuntime.iOS-26-5"
IOS_18 = "com.apple.CoreSimulator.SimRuntime.iOS-18-6"
SIMS = [
    {"udid": "AAAAAAAA-0000-0000-0000-000000000001", "name": "iPhone 17 Pro", "state": "Shutdown", "runtime": IOS_18},
    {"udid": "AAAAAAAA-0000-0000-0000-000000000002", "name": "iPhone 17 Pro", "state": "Shutdown", "runtime": IOS_26},
    {"udid": "AAAAAAAA-0000-0000-0000-000000000003", "name": "iPad Pro 11-inch (M5)", "state": "Booted", "runtime": IOS_26},
]  # fmt: skip


def test_device_lists_split_on_commas_outside_parentheses():
    assert parse_devices("iPhone 17 Pro, iPad Pro 11-inch (M5), iPhone 17e") == [
        "iPhone 17 Pro",
        "iPad Pro 11-inch (M5)",
        "iPhone 17e",
    ]
    assert parse_devices("iPad (A16, Wi-Fi), iPhone 17e") == ["iPad (A16, Wi-Fi)", "iPhone 17e"]
    assert parse_devices(["iPhone 17e ", ""]) == ["iPhone 17e"]


def test_a_name_picks_the_newest_runtime():
    assert pick_simulator("iPhone 17 Pro", SIMS)["runtime"] == IOS_26


def test_a_version_pins_the_runtime():
    assert pick_simulator("iPhone 17 Pro @ iOS 18", SIMS)["runtime"] == IOS_18
    assert pick_simulator("iPhone 17 Pro @ iOS 17", SIMS) is None


def test_a_udid_picks_that_simulator():
    assert pick_simulator(SIMS[0]["udid"].lower(), SIMS) is SIMS[0]


def test_names_match_case_insensitively():
    assert pick_simulator("ipad pro 11-inch (m5)", SIMS) is SIMS[2]


def _result(name, passed, steps, total=9):
    return FlowResult(name, passed, steps, total, 12.0)


def test_the_summary_has_one_line_per_device_and_the_failure():
    runs = [
        DeviceRun("iPhone 17 Pro", "U1", "iPhone 17 Pro", IOS_26, [_result("order", True, 9)], seconds=40),
        DeviceRun("iPad", "U2", "iPad Pro 11-inch (M5)", IOS_26, [_result("order", False, 6)], seconds=55),
        DeviceRun("iPhone 17e", "U3", "iPhone 17e", IOS_26, error="RuntimeError: WDA did not start", seconds=90),
    ]  # fmt: skip
    text = describe_matrix(runs)
    lines = text.splitlines()
    assert (
        lines[0].startswith("PASS  iPhone 17 Pro")
        and "iOS 26.5" in lines[0]
        and "9/9 step(s)" in lines[0]
    )
    assert lines[1].startswith("FAIL  iPad Pro 11-inch (M5)") and "6/9" in lines[1]
    assert lines[2].startswith("FAIL  iPhone 17e") and "WDA did not start" in lines[2]
    assert "1/3 device(s) passed" in text
    assert "iPad Pro 11-inch (M5): FAIL flow 'order'" in text


@pytest.mark.asyncio
async def test_each_device_runs_on_its_own_thread_and_a_failure_stays_local(monkeypatch, tmp_path):
    flow = tmp_path / "order.json"
    flow.write_text('{"name": "order", "steps": []}')
    runs = [DeviceRun(spec, f"U{i}", spec, IOS_26) for i, spec in enumerate(["A", "B", "C"])]
    threads = set()

    async def resolve(specs):
        return runs

    async def booted(udid):
        return None

    async def no_app(*args):
        return None

    class Session:
        def __init__(self, udid):
            self.udid = udid

        async def close(self):
            return None

    async def open_session(udid):
        threads.add(threading.get_ident())
        if udid == "U1":
            raise RuntimeError("WDA did not start")
        return Session(udid)

    async def run_flow(session, flow):
        return _result(flow.name, True, 0, 0)

    monkeypatch.setattr(matrix, "resolve_devices", resolve)
    monkeypatch.setattr(matrix.builder, "ensure_booted", booted)
    monkeypatch.setattr(matrix, "prepare_app", no_app)
    monkeypatch.setattr(matrix, "_open_session", open_session)
    monkeypatch.setattr(matrix, "run_flow", run_flow)

    done = await matrix.run_matrix([flow], ["A", "B", "C"])
    assert [r.passed for r in done] == [True, False, True]
    assert "WDA did not start" in done[1].error
    assert len(threads) == 3  # one thread (and event loop) per device


@pytest.mark.asyncio
async def test_no_devices_is_explained():
    with pytest.raises(matrix.MatrixError, match="No devices"):
        await matrix.resolve_devices([])
