# Microduck × V7RC Integration

[繁體中文](README.md) | [简体中文](README.zh-CN.md) | [English](README.en.md) | [日本語](README.ja.md)

Control the Microduck simulator with the V7RC app over Wi-Fi UDP and stream its 640×360 head camera. Includes a four-channel SRT bridge and an overlay showing input FPS, two joysticks, connection addresses, and camera frame counts.

## Download and install

**Current version: `0.1.0-preview.13`** · [GitHub Release](https://github.com/v7rc/microduck-v7rc/releases/tag/v0.1.0-preview.13)

| Platform | Installer | Checksum |
| --- | --- | --- |
| macOS 13+ · Apple Silicon / Intel | [MicroduckV7RC-0.1.0-preview.13-macOS-universal.dmg](https://github.com/v7rc/microduck-v7rc/releases/download/v0.1.0-preview.13/MicroduckV7RC-0.1.0-preview.13-macOS-universal.dmg) | [SHA256](https://github.com/v7rc/microduck-v7rc/releases/download/v0.1.0-preview.13/MicroduckV7RC-0.1.0-preview.13-macOS-universal.dmg.sha256) |
| Windows 11 x64 · WSL2 Ubuntu | [MicroduckV7RC-0.1.0-preview.13-Windows-x64.exe](https://github.com/v7rc/microduck-v7rc/releases/download/v0.1.0-preview.13/MicroduckV7RC-0.1.0-preview.13-Windows-x64.exe) | [SHA256](https://github.com/v7rc/microduck-v7rc/releases/download/v0.1.0-preview.13/MicroduckV7RC-0.1.0-preview.13-Windows-x64.exe.sha256) |

Open the downloaded installer, check prerequisites and confirm installation. Launch from the desktop icon after setup completes. This repository is public; Release installers can be downloaded without signing in to GitHub.

All five scenes started on Mac after updating Living Room II separately. The Windows installer passed automated tests. Full WSL2 installation and phone control still need verification on Windows hardware.

## Five built-in scenes

Open the console from the desktop shortcut, select a scene, and click **Start**. All five scenes work without a separate scene download.

| Scene | What to try |
| --- | --- |
| Free practice | Test forward motion, turns, and joystick curves in an open area. |
| S maze | Use the head camera to navigate bends, avoid boxes, and back out of dead ends. |
| 9 × 6 Grid Maze | Cross the white floor from the orange START cell at bottom left to the orange END cell at top right. |
| Living Room | Walk around the coffee table in a 4 × 3 m room and look for balls, blocks, scissors, and books. |
| Living Room II | Compare the same layout and starting position with rounded furniture, wood grain, fabric textures, and new lighting in the head camera view. |

The grid maze has a 300 mm pitch measured between wall centerlines. Walls are 3 mm thick and 400 mm high. The outer footprint is 2703 × 1803 mm (about 4.87 m²), excluding supports and bases. [Dimensions and wall coordinates (Traditional Chinese)](docs/microduck/grid-maze-build.md)

### Update scenes separately

Upgrade the program to preview.13 or later first. Stop the simulator, click **Check for updates**, install the scene pack if offered, and restart the scene. The console matches scenes by ID. It updates matching scenes, adds new ones, and keeps other installed scenes.

The optional Schema 2 pack contains only Living Room II, identical to the version bundled with preview.13. You can use it to test a scene update without reinstalling the program.

[Download scene pack](https://github.com/v7rc/microduck-v7rc/releases/download/v0.1.0-preview.13/microduck-scenes-merge.zip) · [SHA256](https://github.com/v7rc/microduck-v7rc/releases/download/v0.1.0-preview.13/microduck-scenes-merge.zip.sha256)

### Scene previews

Each pair shows the MuJoCo window on the left and a 640 × 360 frame received over UDP on the right. Click an image to enlarge it. The screenshots use 192.0.2.1 as an example. Connect your phone to the IP shown in your own simulator.

| Simulator window | Microduck head camera |
| --- | --- |
| **Free practice**<br>[![Free practice · Simulator window](docs/images/scenes/free-sim.jpg)](docs/images/scenes/free-sim.jpg) | **Free practice**<br>[![Free practice · Microduck head camera](docs/images/scenes/free-head.jpg)](docs/images/scenes/free-head.jpg) |
| **S maze**<br>[![S maze · Simulator window](docs/images/scenes/maze-sim.jpg)](docs/images/scenes/maze-sim.jpg) | **S maze**<br>[![S maze · Microduck head camera](docs/images/scenes/maze-head.jpg)](docs/images/scenes/maze-head.jpg) |
| **9 × 6 Grid Maze**<br>[![9 × 6 Grid Maze · Simulator window](docs/images/scenes/grid-maze-sim.jpg)](docs/images/scenes/grid-maze-sim.jpg) | **9 × 6 Grid Maze**<br>[![9 × 6 Grid Maze · Microduck head camera](docs/images/scenes/grid-maze-head.jpg)](docs/images/scenes/grid-maze-head.jpg) |
| **Living Room**<br>[![Living Room · Simulator window](docs/images/scenes/living-room-sim.jpg)](docs/images/scenes/living-room-sim.jpg) | **Living Room**<br>[![Living Room · Microduck head camera](docs/images/scenes/living-room-head.jpg)](docs/images/scenes/living-room-head.jpg) |
| **Living Room II**<br>[![Living Room II · Simulator window](docs/images/scenes/living-room-v2-sim.jpg)](docs/images/scenes/living-room-v2-sim.jpg) | **Living Room II**<br>[![Living Room II · Microduck head camera](docs/images/scenes/living-room-v2-head.jpg)](docs/images/scenes/living-room-v2-head.jpg) |

## Console and control comparisons

Open the console from the desktop shortcut to choose a scene. Use the keyboard, V7RC app, or your own UDP controller. The console can start, stop, and return the simulator to its starting point, show connection status, and display a stopwatch synchronized with the simulator (`mm:ss.mmm`). GitHub Releases supplies updates for the program, scenes, ONNX models, and control profiles. Versions that support Schema 2 can update control profiles independently.

The console has separate dropdowns for control curves and gait models. Choose the built-in curve, linear response, a downloaded control profile, or a compatible ONNX model, then start or return to the starting point to compare combinations in the same scene. The simulator shows its program version in the bottom left. Both installers let you choose Traditional Chinese, Simplified Chinese, English, or Japanese and remember that choice. The console uses a separate internal MuJoCo port to resolve inconsistent turning on the tested Mac.

## Licensing and commercial use

- The MuJoCo engine uses Apache-2.0, which permits commercial use. The installer downloads MuJoCo during setup. If you repackage or redistribute MuJoCo, include the full license text and retain applicable third-party notices. [MuJoCo LICENSE](https://raw.githubusercontent.com/google-deepmind/mujoco/3.10.0/LICENSE)
- The Microduck STL meshes identified by Pollen Robotics use CC BY-NC-SA 4.0. Obtain separate permission to use those meshes commercially, or use assets licensed for commercial use. [LICENSE-MODELS.md](https://github.com/pollen-robotics/microduck_rl/blob/bae39f5900b318f7e87fc485c30a31213cfa14eb/LICENSE-MODELS.md)
- The official ONNX policy weights downloaded at setup, microduck-policies v8, are labeled Apache-2.0 upstream. Other weights follow their own license terms. [microduck-policies v8](https://huggingface.co/pollen-robotics/microduck-policies/tree/v8)
- A formal license for this repository’s original integration code and scenes is pending. Third-party licenses apply to the material each license covers.

## Graphical installers and desktop launcher

Download the current unsigned preview from GitHub Releases. Use the universal DMG on macOS 13+, or the self-contained EXE on Windows 11 x64. Windows includes its .NET runtime; the simulator runs inside WSL2 Ubuntu. This is an online installer: initial downloads need internet and roughly 20 GB of free space, not a complete offline simulator bundle.

## Platforms and validation

macOS Apple Silicon has passed local simulation and phone control/video acceptance. Native Linux setup and launch paths are implemented; isolated container results are reported separately. Desktop graphics, GPU drivers and phone networking still require target-host acceptance. Windows 11 runs the Unix robot stack in WSL2 Ubuntu with WSLg and a PowerShell frontend. This is not native Windows robotd support; real Windows acceptance is pending.

## Quick start

Complete the installation guide on a new machine. The existing Louis Mac workspace can reuse sibling checkouts and tools with scripts/link-workspace; that command does not install a fresh machine. Run all relative commands below from the integration repository root.

```
scripts/microduck-sim serve
```

Leave the simulator terminal running and open a second terminal for the bridge. Connect the phone and computer to the same Wi-Fi router. Use the IPv4 address shown in the simulator for both app endpoints.

```sh
scripts/v7rc-bridge
```

## App settings and channels

Use the current LAN IPv4 address, not a fixed example address. Control: Wi-Fi UDP / SRT / 6188. Camera: UDP / 8800. Port 1234 is the computer’s outgoing video source port, not the camera destination configured in the app.

CH1 steering; CH2 forward/reverse; CH3 head pitch (inverted); CH4 head yaw. Range 1000–2000, neutral 1500. All four channels must return to neutral after startup, timeout or reconnection before control is armed again.

## Source and upstream projects

bridge/ contains control, camera, HUD and platform helpers; scripts/ contains setup and launch commands; windows/ contains the WSL frontend; tests/ contains checks. upstream-revisions.json pins upstream commits. Upstream repositories, .venv, .tools and .runtime are excluded from Git. Dependencies may be local clones or symlinks to existing checkouts. Only two upstream runtime launch lines are patched; physics and walking policies are unchanged.

## Known limitations

iOS camera subscriptions failed when the same iPhone provided Personal Hotspot; video passed on a shared Wi-Fi router. Low-speed walking, velocity tracking and straight-line accuracy have upstream limitations. Receiving UDP does not establish motion accuracy. CAMERA ON and TX FRAMES indicate an active subscription and host transmission; confirm the app display separately.

## Guides and tests

- [Installation guide](docs/INSTALL.en.md)
- [How to use — HTML](docs/how-to.html#en)
- [Validation](docs/validation/2026-11-06-cross-platform.md)

```sh
microduck_rl/.venv/bin/python -m unittest discover -s tests -v
```
