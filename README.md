# prism

iOS application acquisition and static analysis workbench for security and bug-bounty researchers.

Point `prism` at an `.ipa` on disk, or at an App Store bundle id / link, and it extracts the bundle, parses the Mach-O and `Info.plist`, evaluates common hardening and attack-surface signals, and writes a Markdown + JSON report.

## Install

```bash
cd prism
python -m venv .venv
source .venv/bin/activate
pip install -e ".[store]"
```

## Usage

Launch the TUI:

```bash
prism
```

Analyze a local IPA headlessly:

```bash
prism /path/to/app.ipa
```

Download from the App Store (requires your own credentials):

```bash
export PRISM_APPLE_ID="you@example.com"
export PRISM_APPLE_PASSWORD="your-password"
prism com.example.app
```

## What it inspects

- Bundle metadata: identifier, display name, version, platform, minimum iOS
- Mach-O: architectures, FairPlay encryption, PIE, stack canaries, ARC
- Attack surface: custom URL schemes, associated domains / universal links
- App Transport Security: arbitrary loads and per-domain exceptions
- Entitlements from the embedded provisioning profile or `codesign`
- Declared privacy permissions
- Bundled frameworks and plug-ins
- Interesting strings: URLs, API-key-shaped tokens, JWT-shaped values

## Architecture

| Module | Responsibility |
| --- | --- |
| `store` | Resolve App Store targets and drive `ipatool` downloads |
| `ipa` | Extract the bundle and parse the Mach-O executable |
| `analyzer` | Produce the structured analysis result and findings |
| `report` | Render Markdown and JSON reports |
| `pipeline` | Orchestrate acquire to extract to analyze to report |
| `cli` | Headless entry point |
| `tui` | Textual multi-tab workbench |

## Development

```bash
pip install -e ".[dev]"
pytest
```

## Legal

For use only on applications you are authorised to analyse: your own apps, bug-bounty targets within an active program's scope, or apps you have explicit permission to assess. You are responsible for complying with the App Store terms and all applicable law.
