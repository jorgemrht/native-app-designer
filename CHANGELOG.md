# Changelog

All notable changes to **Native App Designer** will be documented in this file.

## [1.0.0] - 2026-12-16

### Added
- Initial standalone plugin repository (`native-app-designer`) with manifests for Claude Code, Codex, Cursor, and `skills.sh`.
- Complete `native-app-designer` skill with 26 self-contained platform and process reference files, 5 standard-library Python scripts (`project_facts.py`, `kit.py`, `tokens.py`, `contrast.py`, `check_design.py`), interactive HTML visual guide kit, document templates, and evaluation fixtures.
- Platform floors set to **iOS, iPadOS, and macOS 27+** (SwiftUI, Liquid Glass, Xcode 27.3) and **Android 13 / API 33+** (Material 3 Expressive in Jetpack Compose).
- Verified `ReservedRegion` (iOS 27.1+) against Xcode 27.3 SDK (`SwiftUICore`) and added Material 3 Expressive standard-vs-expressive guidance and 5 window width breakpoints.
- Fixed `kit.py` `configure()` to strip unused `data-component` templates for platforms not in play, added `singleState` support in `check_design.py`, and clarified script paths and whole-run reply ordering in `SKILL.md`.
