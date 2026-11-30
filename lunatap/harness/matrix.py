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

"""Run saved flows on several simulators at once.

``--devices "iPhone 17 Pro, iPhone 17e, iPad Pro 11-inch (M5)"`` names the
devices; each is matched to an existing simulator (or created), booted, given
the app, and replays the flows in its own harness session, all in parallel.
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
import json
from pathlib import Path
import plistlib
import re
import time
from typing import Any, Callable

from lunatap.harness import build as builder
from lunatap.harness.flows import Flow, FlowResult, run_flow

_UDID_RE = re.compile(
    r"^[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12}$"
)
_SIMCTL_TIMEOUT = 120.0
#: What one device's run can fail with; it is reported for that device and the
#: other devices carry on.
_DEVICE_ERRORS = (
    OSError,
    RuntimeError,
    ValueError,
    LookupError,
    TimeoutError,
    asyncio.TimeoutError,
)


class MatrixError(RuntimeError):
    """The matrix could not start: an unknown device, no runtime, no app."""


@dataclass
class DeviceRun:
    spec: str
    udid: str = ""
    name: str = ""
    runtime: str = ""
    results: list[FlowResult] = field(default_factory=list)
    error: str | None = None
    seconds: float = 0.0

    @property
    def passed(self) -> bool:
        return self.error is None and bool(self.results) and all(r.passed for r in self.results)


# --- Devices -----------------------------------------------------------------


def parse_devices(text: str | list[str] | None) -> list[str]:
    """``"iPhone 17 Pro, iPad Pro 11-inch (M5)"`` → two specs; commas inside () are kept."""
    if not text:
        return []
    if isinstance(text, list):
        return [t.strip() for t in text if t and t.strip()]
    specs, depth, current = [], 0, ""
    for ch in text:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        if ch == "," and depth == 0:
            specs.append(current.strip())
            current = ""
        else:
            current += ch
    specs.append(current.strip())
    return [s for s in specs if s]


def _split_spec(spec: str) -> tuple[str, str | None]:
    """``"iPad Pro 11-inch (M5) @ iOS 26.5"`` → (name, "26.5")."""
    if "@" in spec:
        name, _, os_part = spec.partition("@")
        version = re.sub(r"(?i)^\s*ios\s*", "", os_part).strip()
        return name.strip(), version or None
    return spec.strip(), None


def _runtime_version(runtime_id: str) -> tuple[int, ...]:
    """``com.apple.CoreSimulator.SimRuntime.iOS-26-5`` → (26, 5)."""
    match = re.search(r"iOS-([\d-]+)$", runtime_id or "")
    return tuple(int(p) for p in match.group(1).split("-")) if match else ()


def _version_matches(runtime_id: str, wanted: str | None) -> bool:
    if not wanted:
        return True
    have = _runtime_version(runtime_id)
    want = tuple(int(p) for p in re.findall(r"\d+", wanted))
    return bool(want) and have[: len(want)] == want


def pick_simulator(spec: str, simulators: list[dict]) -> dict | None:
    """The existing simulator for ``spec``: by UDID, else by name on the newest matching iOS."""
    if _UDID_RE.match(spec.strip()):
        wanted = spec.strip().upper()
        return next((s for s in simulators if str(s.get("udid", "")).upper() == wanted), None)
    name, version = _split_spec(spec)
    matches = [
        s for s in simulators
        if str(s.get("name", "")).strip().lower() == name.lower() and _version_matches(str(s.get("runtime", "")), version)
    ]  # fmt: skip
    if not matches:
        return None
    # Prefer one that is already booted, then the newest runtime.
    return max(
        matches,
        key=lambda s: (s.get("state") == "Booted", _runtime_version(str(s.get("runtime", "")))),
    )


async def _simctl_json(*args: str) -> dict:
    code, out = await builder._run("xcrun", "simctl", "list", *args, "-j", timeout=_SIMCTL_TIMEOUT)
    if code != 0:
        raise MatrixError(f"simctl list {' '.join(args)} failed:\n{builder._tail(out)}")
    return json.loads(out[out.find("{") :])


async def create_simulator(spec: str) -> dict:
    """Create the simulator ``spec`` names, on the newest (or the requested) iOS runtime."""
    name, version = _split_spec(spec)
    types = (await _simctl_json("devicetypes")).get("devicetypes", [])
    device_type = next((t for t in types if str(t.get("name", "")).lower() == name.lower()), None)
    if device_type is None:
        close = [
            t["name"] for t in types if name.split(" ")[0].lower() in str(t.get("name", "")).lower()
        ]
        hint = f" Similar: {', '.join(close[:8])}." if close else ""
        raise MatrixError(f"No simulator device type named {name!r}.{hint}")
    runtimes = [
        r for r in (await _simctl_json("runtimes")).get("runtimes", [])
        if r.get("isAvailable") and ".iOS-" in str(r.get("identifier", "")) and _version_matches(r["identifier"], version)
    ]  # fmt: skip
    if not runtimes:
        raise MatrixError(
            f"No installed iOS runtime{f' {version}' if version else ''} for {name!r}."
        )
    runtime = max(runtimes, key=lambda r: _runtime_version(r["identifier"]))["identifier"]
    code, out = await builder._run(
        "xcrun", "simctl", "create", name, device_type["identifier"], runtime, timeout=_SIMCTL_TIMEOUT
    )  # fmt: skip
    udid = out.strip().splitlines()[-1].strip() if code == 0 and out.strip() else ""
    if not _UDID_RE.match(udid):
        raise MatrixError(f"Creating simulator {name!r} failed:\n{builder._tail(out)}")
    return {"udid": udid, "name": name, "state": "Shutdown", "runtime": runtime}


async def resolve_devices(specs: list[str]) -> list[DeviceRun]:
    """Match (or create) one simulator per spec; the same simulator is never used twice."""
    if not specs:
        raise MatrixError(
            "No devices given: pass names such as 'iPhone 17 Pro, iPad Pro 11-inch (M5)'."
        )
    from lunatap.drivers.ios.discovery import list_ios_simulators

    simulators = list(await list_ios_simulators(force_refresh=True) or [])
    runs: list[DeviceRun] = []
    taken: set[str] = set()
    for spec in specs:
        pool = [s for s in simulators if str(s.get("udid")).upper() not in taken]
        sim = pick_simulator(spec, pool)
        if sim is None:
            if _UDID_RE.match(spec.strip()):
                raise MatrixError(f"{spec} is not an available simulator on this Mac.")
            sim = await create_simulator(spec)
        taken.add(str(sim["udid"]).upper())
        runs.append(
            DeviceRun(
                spec=spec,
                udid=str(sim["udid"]),
                name=str(sim.get("name")),
                runtime=str(sim.get("runtime", "")),
            )
        )
    return runs


# --- App ---------------------------------------------------------------------


def bundle_id_of(app: Path) -> str:
    try:
        info = plistlib.loads((app / "Info.plist").read_bytes())
    except (OSError, plistlib.InvalidFileException, ValueError) as exc:
        raise MatrixError(f"Cannot read {app}/Info.plist: {exc}") from exc
    bundle = info.get("CFBundleIdentifier")
    if not bundle:
        raise MatrixError(f"{app} has no CFBundleIdentifier.")
    return str(bundle)


async def prepare_app(
    first_udid: str, app_path: str | None, project: str | None, scheme: str | None
) -> tuple[Path, str] | None:
    """A simulator ``.app`` and its bundle id: the one given, or one build of ``project``."""
    if app_path:
        app = Path(app_path).expanduser().resolve()
        if app.suffix != ".app" or not app.is_dir():
            raise MatrixError(f"{app} is not a simulator .app bundle.")
        return app, bundle_id_of(app)
    if project:
        proj = builder.find_project(project)
        chosen = await builder.choose_scheme(proj, scheme)
        result = await builder.build(proj, chosen, first_udid)
        if not result.ok or result.app_path is None or result.bundle_id is None:
            raise MatrixError(result.describe())
        return result.app_path, result.bundle_id
    return None


# --- Run ---------------------------------------------------------------------


async def _open_session(udid: str):
    from lunatap.harness.session import HarnessSession
    from lunatap.mcp.device_controllers import get_controller

    controller = await asyncio.to_thread(get_controller, device_serial=udid, target_platform="ios")
    session = HarnessSession(controller)
    await session.start()
    return session


async def _run_device(
    run: DeviceRun,
    flows: list[Flow],
    app: tuple[Path, str] | None,
    on_update: Callable[[DeviceRun, str], None] | None,
) -> DeviceRun:
    started = time.monotonic()
    note = on_update or (lambda _run, _msg: None)
    session = None
    try:
        note(run, "booting")
        await builder.ensure_booted(run.udid)
        if app is not None:
            note(run, "installing")
            await builder.install_and_launch(run.udid, app[0], app[1], launch=True)
        note(run, "connecting")
        session = await _open_session(run.udid)
        for flow in flows:
            note(run, f"running {flow.name}")
            result = await run_flow(session, flow)
            run.results.append(result)
            if not result.passed:
                break
            if app is not None and flow is not flows[-1]:
                # Each flow starts from a fresh launch of the app.
                await builder.install_and_launch(run.udid, app[0], app[1], launch=True)
                await session.observe()
    except _DEVICE_ERRORS as exc:
        run.error = f"{type(exc).__name__}: {exc}"
    finally:
        if session is not None:
            try:
                await session.close()
            except _DEVICE_ERRORS as exc:
                run.error = run.error or f"close failed: {exc}"
        run.seconds = time.monotonic() - started
        note(run, "passed" if run.passed else "failed")
    return run


async def run_matrix(
    flow_paths: list[Path],
    specs: list[str],
    app_path: str | None = None,
    project: str | None = None,
    scheme: str | None = None,
    on_update: Callable[[DeviceRun, str], None] | None = None,
) -> list[DeviceRun]:
    """Replay ``flow_paths`` on every device in ``specs`` in parallel."""
    flows = [Flow.load(path) for path in flow_paths]
    if not flows:
        raise MatrixError("No flows to run.")
    runs = await resolve_devices(specs)
    await builder.ensure_booted(runs[0].udid)
    app = await prepare_app(runs[0].udid, app_path, project, scheme)

    # One thread and event loop per device: a device connection makes blocking
    # calls, and on a shared loop each device waited for the one before it.
    def on_own_loop(run: DeviceRun) -> DeviceRun:
        return asyncio.run(_run_device(run, flows, app, on_update))

    return list(await asyncio.gather(*(asyncio.to_thread(on_own_loop, run) for run in runs)))


def describe_matrix(runs: list[DeviceRun]) -> str:
    """One line per device, then the first failure of each failing device."""
    width = max((len(r.name or r.spec) for r in runs), default=10)
    lines = []
    for run in runs:
        label = (run.name or run.spec).ljust(width)
        version = ".".join(map(str, _runtime_version(run.runtime))) or "?"
        if run.error:
            lines.append(
                f"FAIL  {label}  iOS {version}  {run.seconds:5.1f}s  error: {run.error.splitlines()[0]}"
            )
            continue
        steps = sum(r.steps_run for r in run.results)
        total = sum(r.total for r in run.results)
        status = "PASS" if run.passed else "FAIL"
        lines.append(
            f"{status}  {label}  iOS {version}  {run.seconds:5.1f}s  {len(run.results)} flow(s), {steps}/{total} step(s)"
        )
    passed = sum(r.passed for r in runs)
    lines.append(f"{passed}/{len(runs)} device(s) passed")
    for run in runs:
        failed = next((r for r in run.results if not r.passed), None)
        if failed is not None:
            lines.append(f"\n{run.name}: " + failed.describe())
    return "\n".join(lines)
