# iOS guide

This guide gets Lunatap running on a simulator and on a real iPhone, step by step. For how the drivers work and every setting, see the [iOS reference](ios-reference.md).

**Contents**

1. [What you need](#1-what-you-need)
2. [Install](#2-install)
3. [Test on a simulator](#3-test-on-a-simulator)
4. [Build and test your own app](#4-build-and-test-your-own-app)
5. [Test on a real iPhone or iPad](#5-test-on-a-real-iphone-or-ipad)
6. [Prompts to try](#6-prompts-to-try)
7. [Troubleshooting](#troubleshooting)

## 1. What you need

- A Mac with **Xcode 15 or later**, installed from the App Store and opened once.
- An **iOS simulator runtime**: in Xcode, go to **Settings → Platforms** and install iOS.
- An AI IDE: **Claude Code, Cursor, Codex, Windsurf or VS Code**.

Check that the right Xcode is selected:

```bash
xcodebuild -version      # Xcode 15.0 or later
xcode-select -p          # should point inside Xcode.app, not CommandLineTools
```

If `xcode-select -p` shows `CommandLineTools`, run `sudo xcode-select -s /Applications/Xcode.app`.

## 2. Install

```bash
curl -fsSL https://raw.githubusercontent.com/Parvez2017/lunatap/main/install.sh | bash
```

The installer puts Lunatap in `~/.lunatap` and builds WebDriverAgent for simulators. It then adds the MCP server to every AI IDE it finds. **Restart your IDE afterwards** so it loads the server, which is listed as `artemis` for now.

Check the setup any time with:

```bash
lunatap doctor
```

## 3. Test on a simulator

1. **Boot a simulator.**

   ```bash
   open -a Simulator
   ```

   Pick a device from **File → Open Simulator** if you want a different one.

2. **Ask your IDE's agent:**

   > *Open Settings on the simulator and tell me the iOS version.*

   The agent calls `mobile_observe` and `mobile_act`. You'll see the simulator move.

3. **When it's done**, the agent should call `mobile_release_device`, or you can ask it to "release the device".

If several simulators are booted, Lunatap asks which one to use. Give it the UDID from:

```bash
xcrun simctl list devices booted
```

Each simulator gets its own WebDriverAgent port, so two simulators never get mixed up.

**Xcode 27 and later** drive simulators with Xcode's own device tools instead of WebDriverAgent. The first time, Xcode asks you to approve access for Lunatap: approve it from the Xcode MCP icon in the menu bar. Details are in [First-run Xcode approval](ios-reference.md#first-run-xcode-approval).

## 4. Build and test your own app

Point Lunatap at your app's folder. It builds the app for the booted simulator, installs it and launches it.

```bash
lunatap build ~/code/MyApp              # finds the .xcworkspace or .xcodeproj and the scheme
lunatap build ~/code/MyApp --watch      # rebuild and relaunch on every save
lunatap build . --scheme Staging        # pick a scheme when there are several
```

From your IDE, ask:

> *Build my app in ~/code/MyApp, sign in with test@example.com, and check that the home screen loads.*

The agent calls `mobile_build`, fixes any compiler errors it gets back, then taps through the app. Builds go to `~/Library/Caches/lunatap/DerivedData`, so Xcode's own build folder is untouched.

**React Native, Flutter and Expo** apps build the same way: point Lunatap at the project root and it builds the Xcode workspace in `ios/`. Run the framework's usual setup first: `pod install` in `ios/` for React Native, `flutter build ios --config-only` for Flutter, `npx expo prebuild` for Expo. Testing (tapping, checking, logs) works on any iOS app, whatever it's built with.

To try it before you point it at your own app, build an example app from this repository: `lunatap build ~/.lunatap/examples/LunarBrew`.

> Building for a real iPhone isn't supported yet. For a phone, build and install your app from Xcode as usual, then let Lunatap test it.

## 5. Test on a real iPhone or iPad

A real device takes about ten minutes to set up the first time. Lunatap drives it through **WebDriverAgent**, a small test-runner app that you sign with your Apple account and install on the phone.

### Prepare the phone

1. **Connect it** to the Mac with a cable and tap **Trust** on the phone.
2. **Turn on Developer Mode:** Settings → Privacy & Security → Developer Mode. The phone restarts.
3. **Turn off Auto-Lock while testing:** Settings → Display & Brightness → Auto-Lock → Never. A locked phone can't be tapped.
4. **Check that the Mac sees it:**

   ```bash
   xcrun devicectl list devices
   ```

   The phone should be listed as `connected` or `available (paired)`. Note its **identifier** (UDID).

### WebDriverAgent setup (one time per device)

You need an Apple account signed into Xcode (**Xcode → Settings → Accounts**). A free account works. Find your **Team ID** there, or in the Apple Developer portal.

```bash
git clone https://github.com/appium/WebDriverAgent.git
cd WebDriverAgent
xcodebuild build-for-testing -project WebDriverAgent.xcodeproj \
  -scheme WebDriverAgentRunner -destination id=<DEVICE-UDID> \
  -allowProvisioningUpdates DEVELOPMENT_TEAM=<TEAM-ID> \
  PRODUCT_BUNDLE_IDENTIFIER=com.<yourname>.WebDriverAgentRunner
xcrun devicectl device install app --device <DEVICE-UDID> \
  ~/Library/Developer/Xcode/DerivedData/WebDriverAgent-*/Build/Products/Debug-iphoneos/WebDriverAgentRunner-Runner.app
```

Then, on the phone:

1. **Trust your developer certificate:** Settings → General → VPN & Device Management → your Apple ID → Trust.
2. **Allow UI automation:** Settings → Developer → Enable UI Automation. The first run may also ask for your passcode once.

> **Free accounts:** the signature lasts 7 days. When it expires, `lunatap doctor` (or `mobile_diagnose`) says so and prints the exact command to re-sign. A paid developer account lasts a year.

### Use the phone

Lunatap never picks a real phone on its own, so always give its UDID:

> *Using the iPhone 00008140-…, open my app and go through sign-up.*

Before you start, check that the phone is ready:

```bash
lunatap doctor
```

Then:

- **Keep the phone unlocked** while it's being tested.
- **When you're done**, ask the agent to release the device.
- **Close the runner** by force-quitting WebDriverAgentRunner on the phone. It has no password of its own.

## 6. Prompts to try

- *Open Settings, go to General → About and tell me the iOS version.*
- *Build ~/code/MyApp, then add an item to the cart and check the total updates.*
- *Start log capture for com.example.app, reproduce the crash on the profile screen, and show me the errors from that step.*
- *Record a flow called "login": sign in with the test account and check the home screen says "Welcome".*
- *Make a walkthrough video of onboarding, from the welcome screen to the home screen.*
- *On the map, tap the cluster of pins near the centre and tell me what opens.*

## Troubleshooting

Start with `lunatap doctor`, or ask your agent to call `mobile_diagnose`. Both list what's wrong and the fix, in order.

| Problem | Fix |
|---|---|
| The IDE doesn't show Lunatap's tools | Restart the IDE. In Claude Code, run `/mcp` and reconnect. The server is listed as `artemis`. |
| "No simulator is booted" | `open -a Simulator`, or pass the simulator's UDID. |
| "Several simulators are booted" | Pass the UDID of the one you mean (`xcrun simctl list devices booted`). |
| `xcode-select -p` shows CommandLineTools | `sudo xcode-select -s /Applications/Xcode.app` |
| Simulator WebDriverAgent missing (Xcode 15–26) | `bash ~/.lunatap/scripts/setup_ios_wda_simulator.sh` |
| Xcode 27 asks for approval / "access denied" | Approve Lunatap from the Xcode MCP icon in the menu bar, choosing **Always Allow** if offered. |
| Phone not found | Reconnect the cable, tap **Trust**, and check `xcrun devicectl list devices`. |
| "No WebDriverAgent server answers" (phone) | Install the runner ([setup above](#webdriveragent-setup-one-time-per-device)), and trust the developer certificate on the phone. |
| "Not authorized for performing UI testing actions" | Settings → Developer → Enable UI Automation, unlock the phone, then retry. Restarts can reset this. |
| Taps do nothing on the phone | Unlock it and set Auto-Lock to Never. |
| Signature expired (free account, every 7 days) | Run the re-sign command that `lunatap doctor` prints. |
| A build fails | The reply lists the errors as `file:line: message`; the full log path is at the end. |

More cases, and what each error means, are in the [iOS reference](ios-reference.md#troubleshooting).
