<p align="center">
  <img src="docs/assets/lunatap-logo.svg" width="112" alt="Lunatap logo">
</p>

<h1 align="center">Lunatap</h1>

<p align="center">
  <b>Let your AI agent test your iOS app.</b><br>
  Your coding agent builds the app, taps through it on a simulator or an iPhone,<br>
  checks every screen, and brings back the logs and network calls as evidence.<br>
  <sub>Works with any iOS app: SwiftUI, UIKit, React Native, Flutter and Expo.</sub>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache%202.0-blue" alt="License: Apache 2.0"></a>
  <img src="https://img.shields.io/badge/macOS-Xcode%2015%2B-147EFB?logo=xcode&logoColor=white" alt="macOS with Xcode 15+">
  <img src="https://img.shields.io/badge/iOS-simulator%20%7C%20iPhone-black?logo=apple" alt="iOS simulator and iPhone">
  <img src="https://img.shields.io/badge/MCP-server-8A63D2" alt="MCP server">
  <img src="https://img.shields.io/badge/python-3.12%2B-3776AB?logo=python&logoColor=white" alt="Python 3.12+">
</p>

<p align="center"><sub>WORKS WITH</sub></p>
<p align="center">
  <img src="docs/assets/badges/claude-code.svg" alt="Claude Code" height="28">
  <img src="docs/assets/badges/cursor.svg" alt="Cursor" height="28">
  <img src="docs/assets/badges/codex.svg" alt="Codex" height="28">
  <img src="docs/assets/badges/windsurf.svg" alt="Windsurf" height="28">
  <img src="docs/assets/badges/vs-code.svg" alt="VS Code" height="28">
  <img src="docs/assets/badges/antigravity.svg" alt="Antigravity" height="28">
  <img src="docs/assets/badges/cline.svg" alt="Cline" height="28">
  <img src="docs/assets/badges/roo-code.svg" alt="Roo Code" height="28">
  <img src="docs/assets/badges/openclaw.svg" alt="OpenClaw" height="28">
  <img src="docs/assets/badges/command-code.svg" alt="Command Code" height="28">
</p>
<p align="center"><sub>and any other MCP client</sub></p>

<p align="center">
  <a href="https://parvez2017.github.io/lunatap/">Website</a> ·
  <a href="#install">Install</a> ·
  <a href="#see-it-work">Demo</a> ·
  <a href="#what-your-agent-can-do">Tools</a> ·
  <a href="#examples">Examples</a> ·
  <a href="docs/ios.md">iOS guide</a> ·
  <a href="#roadmap">Roadmap</a>
</p>

---

## Install

On a Mac with Xcode, run:

```bash
curl -fsSL https://raw.githubusercontent.com/Parvez2017/lunatap/main/install.sh | bash
```

That one command sets everything up, then adds Lunatap to every AI coding tool it finds on your Mac: Claude Code, Cursor, Codex, Windsurf, VS Code, Antigravity, Cline, Roo Code and OpenClaw. Restart your IDE and ask its agent:

> *Open Settings on the simulator and tell me the iOS version.*

<details>
<summary><b>What the installer does, and its options</b></summary>

<br>

The installer:

1. checks for macOS and Xcode 15 or later;
2. installs [uv](https://docs.astral.sh/uv/), which also brings Python 3.12, if you don't have it;
3. puts Lunatap in `~/.lunatap`;
4. on Xcode 15–26, builds WebDriverAgent for simulators;
5. registers the MCP server with your IDEs (it's listed as `artemis` for now);
6. adds a `lunatap` command.

Run it again to update. Options go after `bash -s --`:

```bash
curl -fsSL https://raw.githubusercontent.com/Parvez2017/lunatap/main/install.sh | bash -s -- --ide cursor
```

| Option | Effect |
|---|---|
| `--ide <name>` | Only this tool: `claude`, `cursor`, `codex`, `windsurf`, `vscode`, `antigravity`, `cline`, `roo`, `openclaw` or `all`. Repeatable. |
| `--dir <path>` | Install somewhere other than `~/.lunatap`. |
| `--skip-wda` | Don't build WebDriverAgent now. |
| `--no-mcp` | Install without touching any IDE. |

**Command Code and other MCP clients.** Any tool that runs a local (stdio) MCP server can use Lunatap. Install with `--no-mcp`, then add this server to the tool's MCP settings:

```json
{
  "lunatap": {
    "command": "~/.lunatap/.venv/bin/python",
    "args": ["-m", "mcp_server"],
    "cwd": "~/.lunatap",
    "env": { "PYTHONPATH": "~/.lunatap", "PYTHONUNBUFFERED": "1" }
  }
}
```

Use full paths if the tool doesn't expand `~`. `lunatap mcp --generate-config all` prints ready-made entries for the supported tools.

**From source** (for contributors):

```bash
git clone https://github.com/Parvez2017/lunatap.git && cd lunatap
uv sync --dev
uv run lunatap mcp --install claude
```

</details>

## See it work

<table>
<tr>
<td width="55%" valign="top">

**You ask:**

> *Build the Lunar Brew example, order a large Moonlight Latte with oat milk, check the price and the cart total, then place the order. Make it a walkthrough video.*

**Your agent calls:**

```python
mobile_build(path="examples/LunarBrew")
mobile_walkthrough(action="start",
    name="Lunatap orders a Moonlight Latte")
mobile_act(action="tap", target="Moonlight Latte")
mobile_act(action="tap", target="Large")
mobile_act(action="tap", target="Oat milk")
mobile_assert(text="$6.70")             # PASS
mobile_act(action="tap", target="Add to cart")
mobile_act(action="tap", target="Cart")
mobile_act(action="tap", target="Place order")
mobile_assert(text="Order confirmed")   # PASS
mobile_walkthrough(action="stop")
```

**You get** a captioned `walkthrough.mp4`, a screenshot of every step and a `steps.md`. The video on the right is exactly that file, recorded by Lunatap.

</td>
<td width="45%" align="center" valign="top">
<img src="docs/assets/demo.gif" width="300" alt="Lunatap ordering a large Moonlight Latte with oat milk in the Lunar Brew example app on an iPhone simulator, with a caption for each step">
</td>
</tr>
</table>

## Why Lunatap

<table>
<tr>
<td width="33%" valign="top">

**🔁 Code → build → test**<br>
`mobile_build` builds your Xcode project, returns compiler errors as `file:line`, and relaunches the app. Your agent fixes code and checks the result in one loop.

</td>
<td width="33%" valign="top">

**👀 Sees what's really there**<br>
The accessibility tree plus on-device text recognition. Elements hidden behind floating bars are dropped, and a tap is refused if the screen moved since the agent last looked.

</td>
<td width="33%" valign="top">

**🧾 Evidence with every step**<br>
Each action reports the app's log lines and HTTP calls made during it, so a failing step carries the reason with it.

</td>
</tr>
<tr>
<td valign="top">

**🔂 Record once, replay in CI**<br>
Save a path as a flow and replay it on every build with `lunatap flow run`. The run fails at the first broken step.

</td>
<td valign="top">

**🎬 Walkthrough videos**<br>
Turn any session into a captioned MP4 with idle moments cut out, ready to share with your team.

</td>
<td valign="top">

**🤖 Or let it run alone**<br>
Hand over a goal in plain English, and Lunatap's own agent plans, acts and verifies it with Gemini, OpenAI or a local model.

</td>
</tr>
</table>

It runs on **simulators** (Xcode 15 and later) and **real iPhones and iPads** with a free Apple developer account, and finds **map pins** that aren't in the accessibility tree.

## What your agent can do

| Tool | What it does |
|---|---|
| `mobile_build` | Build the app from source for a simulator, install it, start its logs and launch it |
| `mobile_observe` | Numbered list of everything on screen, plus the page title (`detect="markers"` adds map pins) |
| `mobile_act` | `tap`, `type`, `swipe`, `long_press`, `press_key`, `open_app`, `open_link`, `alert`, `wait`. Each reply includes the new screen. |
| `mobile_do_step` | One plain-language step ("Open General settings"), resolved and verified by Lunatap |
| `mobile_assert` / `mobile_wait_for` | Check that text is, or isn't, on screen |
| `mobile_logs` | The app's log, lined up with each step |
| `mobile_net` | HTTP traffic through mitmproxy, lined up with each step |
| `mobile_flow` | Record a path, save it, replay it, on several simulators at once |
| `mobile_walkthrough` | Record a captioned video of the session |
| `mobile_run_task` | Hand a whole goal to Lunatap's own agent |
| `mobile_diagnose` | Find out what's wrong with the setup, and fix what it can |

The harness tools need no model key, because your IDE's agent does the thinking. Only `mobile_run_task` calls a model of its own (see [Models](#models)).

## Examples

<details>
<summary><b>Build your app and see the change</b></summary>

<br>

```bash
lunatap build ~/code/MyApp            # finds the .xcworkspace or .xcodeproj and the scheme
lunatap build ~/code/MyApp --watch    # rebuild and relaunch on every save
```

From your IDE:

> *Add a "Reset" button under the counter, build the app and check that it sets the count back to 0.*

```python
mobile_build(path="~/code/MyApp")     # build → install → start logs → launch
# BUILD FAILED … ContentView.swift:17: cannot convert value of type 'String' to expected argument type 'Int'
mobile_build(path="~/code/MyApp")     # after the fix: built in 2s, relaunched
mobile_act(action="tap", target="Reset")
mobile_assert(text="Tapped 0 times")
```

Builds go to `~/Library/Caches/lunatap/DerivedData`, so Xcode's own build folder is untouched. Simulators only for now.

</details>

<details>
<summary><b>Reproduce a bug with logs and network evidence</b></summary>

<br>

> *Capture logs and network for com.example.shop, add an item to the cart and check out. Tell me what the server said when checkout failed.*

```python
mobile_logs(action="start", bundle_id="com.example.shop")
mobile_net(action="start")            # runs mitmproxy; the reply has the one-time proxy setup
mobile_act(action="tap", target="Add to cart")
mobile_act(action="tap", target="Checkout")      # the reply counts this step's log lines and requests
mobile_logs(action="read", since_step=2, grep="error|403")
mobile_net(action="read", since_step=2, failed_only=True)    # the failing call and the server's reason
```

Network capture needs `brew install mitmproxy`.

</details>

<details>
<summary><b>Record a flow and replay it in CI</b></summary>

<br>

```python
mobile_flow(action="record", name="login")
mobile_act(action="tap", target="Sign in")
mobile_act(action="type", target="Email", text="qa@example.com")
mobile_act(action="tap", target="Continue")
mobile_assert(text="Welcome back")
mobile_flow(action="save")
```

```bash
lunatap flow run login --device-serial <UDID>
lunatap flow run flows/               # every flow in a folder; exits 1 on the first failure

# the same flow on several simulators at once: build once, install everywhere
lunatap flow run examples/LunarBrew/flows/ --project examples/LunarBrew \
  --devices "iPhone 17 Pro Max, iPhone 17e, iPad Pro 11-inch (M5)"
```

```
PASS  iPhone 17 Pro Max      iOS 26.5   83.0s  1 flow(s), 9/9 step(s)
PASS  iPhone 17e             iOS 26.5  102.6s  1 flow(s), 9/9 step(s)
PASS  iPad Pro 11-inch (M5)  iOS 26.5  122.0s  1 flow(s), 9/9 step(s)
3/3 device(s) passed
```

Missing simulators are created; add `@ iOS 18` to a name to pick a runtime. From your IDE, `mobile_flow(action="run", name="examples/LunarBrew/flows/lunar-order.json", devices=[...], project="examples/LunarBrew")` does the same.

A replay checks the screen titles it recorded, so a step that lands on the wrong screen fails. Set `LUNATAP_FLOWS_DIR` to keep flows in your app's repository.

</details>

<details>
<summary><b>Tap pins on a map</b></summary>

<br>

```python
mobile_observe(detect="markers")
# adds elements such as "grey pin (100%)", "green icon (90%)", "cluster of 57+ grey pins (76%)"
mobile_act(action="tap", target=41)   # tap one by its index
```

Each marker has a kind (`pin`, `icon`, or `cluster of N+`) and a confidence. Confidence is lower on satellite imagery.

</details>

<details>
<summary><b>Run a whole task unattended</b></summary>

<br>

```bash
# Flash: one model in a fast observe → act loop
lunatap run "Turn on Dark Mode in Settings and confirm it is on" \
  --platform ios --standalone --device-serial <UDID> --profile flash

# Pro: keeps a plan, checks each action before it runs, verifies checkpoints
lunatap run "Create an account, log out and log back in" \
  --platform ios --standalone --device-serial <UDID> --profile pro
```

Every run saves a trace with screenshots and a screen recording. Browse traces with `lunatap ui` or `lunatap trace`.

</details>

<details>
<summary><b>Use it from Python</b></summary>

<br>

```python
import asyncio
from lunatap.sdk import Agent
from lunatap.sdk.builders import AgentConfigBuilder

async def main():
    agent = Agent(config=AgentConfigBuilder().for_ios_device("<SIMULATOR-UDID>").build())
    try:
        await agent.init()
        print(await agent.run_task(goal="Open Settings and report the iOS version", profile="flash"))
    finally:
        await agent.clean()

asyncio.run(main())
```

</details>

## Models

Only the autonomous agent (`mobile_run_task`, `lunatap run`) and the internal summarizers call a model. Put one setup in `~/.lunatap/.env`:

| Provider | `.env` |
|---|---|
| Gemini | `GOOGLE_API_KEY=…` |
| OpenAI | `OPENAI_API_KEY=sk-…` and `LUNATAP_LLM_PRESET=openai` |
| OpenAI-compatible (OpenRouter, LM Studio, vLLM, LiteLLM, …) | `LUNATAP_LLM_PRESET=openai-compatible`, `OPENAI_BASE_URL=…`, `LUNATAP_LLM_MODEL=…` |
| Ollama | `LUNATAP_LLM_PRESET=local-ollama` with a vision model that calls tools, such as `qwen3-vl` |
| Anthropic | `ANTHROPIC_API_KEY=…`, then set the models in `config/artemis.jsonc` |

The model must accept images and support tool calling.

## Real iPhones

```bash
lunatap doctor        # checks pairing, Developer Mode and WebDriverAgent signing
```

To set up a phone:

1. Pair it in Xcode and turn on Developer Mode.
2. Sign WebDriverAgent with your Apple team; a free account works.
3. Trust the developer certificate on the phone.

The [iOS guide](docs/ios.md#webdriveragent-setup-one-time-per-device) walks through each step. Pass the phone's UDID explicitly: Lunatap never picks a real device on its own.

## How it works

```
  Your AI IDE (Claude Code, Cursor, Codex …)        lunatap CLI · Python SDK · web console
               │  MCP                                            │
     harness tools: your agent steers               autonomous agent: Lunatap steers
     build · observe · act · assert                 Flash: observe → act loop
     logs · net · flow · walkthrough                Pro:   plan → safety check → act → verify
               └──────────────────────┬──────────────────────────┘
                           iOS drivers (lunatap/drivers/ios)
              WebDriverAgent: simulators on Xcode 15–26, real devices
              Xcode device tools: simulators on Xcode 27
```

Each observation merges the accessibility tree with Apple Vision text recognition into one numbered list. Before tapping, Lunatap checks the pixels around the target haven't moved since the agent looked. Every run keeps a trace in `traces/`. Contributor notes are in [CLAUDE.md](CLAUDE.md).

## Troubleshooting

Run `lunatap doctor`, or ask your agent to call `mobile_diagnose`. Either one checks Python, the config, model keys, the device and WebDriverAgent signing, and lists the fixes in order. Common cases are in the [iOS guide](docs/ios.md#troubleshooting).

## Roadmap

**Shipped in 0.1**

- Simulators on Xcode 15–27, plus real iPhones and iPads
- Build from source with `--watch`
- Observe, act and assert, with a pixel check before each tap
- Logs and network capture for each step
- Flows replayed from the CLI, on several simulators in parallel
- Walkthrough videos and map-pin detection
- An autonomous agent on Gemini, OpenAI, OpenAI-compatible servers or Ollama

**Next**

1. **Simulator controls:** a 9:41 status bar, location, permissions, push notifications, appearance.
2. **App Store screenshots and previews** at Apple's exact sizes, with device frames and captions.
3. **Real-device consent:** a phone stays view-only until its owner allows control.
4. **One-command device setup:** sign and trust WebDriverAgent, and re-sign before free-team certificates expire.
5. **A CI template:** a GitHub Actions workflow that boots a simulator, builds, replays `flows/` and reports JUnit.
6. **Export flows as XCUITest** to keep in your app's repository.
7. **Builds for real devices,** and walkthroughs recorded on them.

**Later:** cloud real devices (an Appium backend for device farms), visual diffs between builds, and a Claude Code plugin.

Ideas and pull requests are welcome. [Open an issue](https://github.com/Parvez2017/lunatap/issues).

## Contributing

```bash
make test        # hermetic unit tests: no device or model key needed
make lint        # ruff + quality ratchet
make typecheck   # pyright
```

See [CONTRIBUTING.md](CONTRIBUTING.md). Report security issues privately as described in [SECURITY.md](SECURITY.md).

## Credits

Built by [Md Parvej Hosen](https://www.linkedin.com/in/parvej2017/), Founding Engineer at Flight Technologies Inc.

Lunatap began as a fork of [Artemis](https://github.com/google/artemis) by Google, and includes code from [Mobile-Use](https://github.com/minitap-ai/mobile-use) by Minitap. Both are under Apache 2.0; see [NOTICE](NOTICE). The first iOS support came from [Artemis #175](https://github.com/google/artemis/pull/175) by banggaoo.

## License

[Apache License 2.0](LICENSE)
