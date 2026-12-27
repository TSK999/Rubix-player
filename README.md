<div align="center">
  <img src="src-tauri/icons/app-icon.png" width="112" alt="Rubix Player icon" />
  <h1>Rubix Player</h1>
  <p>A music player for your own Navidrome library.</p>
  <p><a href="LICENSE">GPL-3.0</a> · Windows · iOS · Self-hosted</p>
  <p><a href="https://github.com/TSK999/Rubix-player/releases">Downloads</a> · <a href="#get-started">Get started</a> · <a href="https://github.com/TSK999/Rubix-player/issues">Report an issue</a></p>
</div>

Rubix Player connects to an existing Navidrome server so you can browse your own collection, stream music and customize your listening experience. It does not host or supply music, and a Rubix account is not required for normal Navidrome playback.

## Features

| Your collection | Your sound | Your interface |
| --- | --- | --- |
| Albums, artists, tracks, playlists and search | Desktop 10-band EQ and custom presets | Spectrum and waveform visualizers |
| Favorites and queue management | 0.5×–1.5× speed with optional pitch preservation | Charcoal and amber default theme, custom themes |
| Stream directly from Navidrome | Desktop reverb and audio information | Fullscreen, layouts, local image and GIF backgrounds |

- **Native iOS:** progressive streaming, explicit offline downloads, native audio controls and system media controls. Physical-device validation remains separate.
- **Desktop extras:** optional Discord Rich Presence and metadata draft export (does not edit music files).
- **Optional Connect:** private device discovery, remote controls and handoff, dependent on a compatible Rubix account backend.

## Downloads

The [0.5.1 public preview](docs/V0.5.1_PREVIEW.md) is prepared for Windows 10/11 x64 and iOS arm64. The matching packages will appear on [GitHub Releases](https://github.com/TSK999/Rubix-player/releases) once both build and validation workflows succeed.

| Platform | Package | Notes |
| --- | --- | --- |
| Windows | EXE installer or MSI | Unsigned preview; check the published SHA-256 checksum. |
| iOS | Device IPA | **Unsigned**; requires your own successful signing and sideloading arrangement. [Signing guide](docs/IOS_SIGNING.md) |

Not a stable release or App Store install. Real device playback and upgrade verification are separate from CI.

## Get started

1. Set up an existing [Navidrome](https://www.navidrome.org/) server with your music library.
2. Install Rubix Player and open **Connect Server**.
3. Enter the server root URL and your Navidrome credentials (for example `https://music.example.com/navidrome/`, not the `/rest` endpoint).
4. Connect and play. HTTPS and private Tailscale addresses are supported; ensure your device can reach the server.

## Privacy and account features

Windows passwords are stored in Credential Manager. Rubix never changes the original music files. The music connection works without a Rubix account. Connected features such as remote control, handoff, synced history, listening statistics and portable preferences depend on the managed backend; see the [deployment guide](LOVABLE_DEPLOYMENT.md) and [known issues](docs/V0.5.0_KNOWN_ISSUES.md) for deployment and live-validation boundaries.

## Documentation

- [Detailed player manual](docs/PLAYER_MANUAL.md) · [Architecture](docs/ARCHITECTURE.md) · [Changelog](CHANGELOG.md)
- [0.5.1 preview](docs/V0.5.1_PREVIEW.md) · [Connected configuration](docs/V0.5.0_CONFIGURATION.md) · [0.5.0 tests](docs/V0.5.0_TEST_RESULTS.md) · [Performance](docs/V0.5.0_PERFORMANCE.md)
- [Private mobile web setup](docs/MOBILE_SETUP.md) · [Mobile verification](docs/MOBILE_VERIFICATION.md)
- [iOS build](docs/IOS_BUILD_WINDOWS.md) · [Audio architecture](docs/IOS_AUDIO_ARCHITECTURE.md) · [Signing](docs/IOS_SIGNING.md)

## Build and contribute

Windows development requires Node.js 22.12+ (24 recommended), Rust MSVC via rustup, Visual Studio 2022 C++ Build Tools, Windows 10/11 SDK, and WebView2. In PowerShell:

```powershell
npm.cmd ci
npm.cmd run desktop:dev
```

The repository includes [Windows](.github/workflows/windows-build.yml) and [unsigned iOS](.github/workflows/build-ios.yml) native build workflows. Follow the platform notes before compiling. For a useful bug report, include app version, platform, Navidrome version, reproduction steps and a redacted error message. Never share credentials or private server addresses.

## License

Rubix Player is licensed under [GNU GPL v3](LICENSE). Third-party dependencies and bundled fonts retain their own licenses.
