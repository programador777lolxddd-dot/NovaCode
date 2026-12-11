# NovaCode IDE

**Open-source desktop code editor for Windows and Linux.**

Developed by NovaCode Corp+ using Tauri 2 and Rust for the desktop application, with an HTML, CSS and JavaScript interface powered by Monaco Editor.

## Download

[Get the latest release](https://github.com/programador777lolxddd-dot/NovaCode/releases/latest)

| Platform | Packages |
| --- | --- |
| Windows x64 | EXE (NSIS), MSI |
| Linux x64 | RPM, DEB, AppImage |

## Architecture

- `NovaCodeIDE.html` — editor interface and application logic.
- `src-tauri/` — desktop runtime, application configuration and packaging.
- `installer/` — application icons and installer branding.
- `.github/workflows/` — cached cross-platform builds and versioned releases.

NovaCode opens in its own desktop window using the system WebView. The interface is bundled with the application; some editor libraries are loaded from external CDNs.

## Diagram

<p align="left">
  <img width="420" alt="NovaCode-Diagram" src="https://github.com/user-attachments/assets/73992014-2e3e-46b5-b8e0-1fb446bec4dd" />
</p>

## License

Apache License 2.0. See [LICENSE](LICENSE).
