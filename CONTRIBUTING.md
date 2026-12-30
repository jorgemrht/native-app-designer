# Contributing

Contributions are welcome. Before opening a pull request:

- **Keep Markdown concise.** Every line of `skills/native-app-designer/SKILL.md` costs tokens whenever the skill loads. Put detailed guidance in `references/`, under headings that say what they hold: `scripts/guide.py` prints a reference by section, and nobody should have to open a long one whole.
- **Rules, not sources.** Write each rule as the rule: correct for the platform versions the skill covers, with no links, citations, dates of reading or names of pages.
- **No external dependencies in scripts.** Every script in `skills/native-app-designer/scripts/` uses Python 3.9+ standard library only, makes no network requests, and writes only inside its target folder. The one exception is `capture.mjs`: it needs Node 22 and a Chrome or Chromium, with no packages; it talks only to that browser and to its own server on 127.0.0.1, and removes the temporary profile it makes.
- **One Apple palette.** Its values are in `assets/data/apple-palette.json`; the kit and the template hold generated copies. Change them there, run `python3 tools/palette.py sync`, then `check`.
- **Comments only for whoever uses the skill.** A file's first comment says how to use it. No comments that tell measures, how the system draws something or where a value comes from.
- **Validate before submitting.** Run `python3 tools/validate_skill.py skills/native-app-designer` and `python3 skills/native-app-designer/scripts/check_design.py` against the evaluation fixtures. After changing the kit, copy the files `example/filubasel/design.html` loads into its `kit/`. Expected there: `update` passes; `flawed-settings` fails on purpose; `existing-project`, `mac-project` and `resume` fail because their design documents are still to be written.
- **License:** All contributions are licensed under the MIT License. Please follow the [Code of Conduct](CODE_OF_CONDUCT.md).
