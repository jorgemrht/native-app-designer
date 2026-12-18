# Contributing

Contributions are welcome. Before opening a pull request:

- **Keep Markdown concise.** Every line of `skills/native-app-designer/SKILL.md` costs tokens whenever the skill loads. Put detailed guidance in `references/`.
- **Official sources only.** Apple platform rules must match Apple's Human Interface Guidelines and Xcode 27+ SwiftUI SDK; Android rules must match `developer.android.com` and Material 3 Expressive.
- **No external dependencies in scripts.** Every script in `skills/native-app-designer/scripts/` uses Python 3.9+ standard library only, makes no network requests, and writes only inside its target folder.
- **Validate before submitting.** Run `python3 tools/validate_skill.py skills/native-app-designer` and `python3 skills/native-app-designer/scripts/check_design.py` against `example/` (`--folder .`) and the evaluation fixtures.
- **License:** All contributions are licensed under the MIT License. Please follow the [Code of Conduct](CODE_OF_CONDUCT.md).
