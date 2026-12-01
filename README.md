# DnD Character Tool — Translations and public pages

Translations of [DnD Character Tool](https://play.google.com/store/apps/details?id=com.duartefrugoli.dnd_character_tool),
an app for creating and managing D&D 5e (2014) and 5.5e (2024) characters.

The app is available in English, Portuguese, German, Spanish, French, Italian,
Japanese, Korean, Russian, Turkish and Chinese. Fixes and improvements to any
of these translations are welcome.

## What is here

| Path | What it is | Edit? |
| --- | --- | --- |
| `assets/data/i18n/<locale>/5.1/` | Game content for D&D 2014 (spells, classes, items...) | Yes |
| `assets/data/i18n/<locale>/5.2.1/` | Game content for D&D 2024 | Yes |
| `lib/l10n/app_<locale>.arb` | App interface text | Yes, except `app_en.arb` |
| `assets/data/srd/`, `assets/data/2014/`, `assets/data/2024/` | English source text | No, reference only |
| `lib/l10n/app_en.arb` | English interface text | No, reference only |
| `tools/` | Checks run on every pull request | No |
| `docs/` | Public pages of the app, such as the [privacy policy](https://duartefrugoli.github.io/dnd-character-tool-public/privacy-policy) | No, maintained with the app |

Each translation file is keyed by the English name of the entry. Look the
entry up in the English source to see what to translate.

## Rules that the checks enforce

- **Measures stay as markers.** Text such as `{{distance:30ft}}` or
  `{{distance:15ft|adj}}` is converted by the app to feet, meters or squares.
  Keep every marker with the same value; you may change the form after `|`
  when your language needs it.
- **Dice stay the same.** `2d6`, `1d8 + 3` and similar must match the English
  text.
- **Interface placeholders.** In `.arb` files, keep placeholders such as
  `{count}`; do not add new ones. You may use ICU plural forms.
- **Valid JSON**, UTF-8, no broken characters.

Run the checks locally with Python 3:

```bash
python tools/validate_srd_pack.py 5.1
python tools/validate_srd_pack.py 5.2.1
python tools/check_arb.py
```

## Terminology

Prefer the terms of the official D&D books in your language when they exist,
and keep a term the same across the app. When in doubt, search the existing
translations of your language for how a term is already written.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Contributions are licensed under
CC BY 4.0, see [LICENSE.md](LICENSE.md).

This project is not affiliated with, endorsed, sponsored, or specifically
approved by Wizards of the Coast LLC.
