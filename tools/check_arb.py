#!/usr/bin/env python3
"""Check the interface translations in lib/l10n against app_en.arb.

Every locale must have exactly the English keys, and a message may only use
placeholders its English message has (it may leave some out, e.g. an English
plural suffix). Runs without Flutter, so the public translations repository
can check contributions too.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARB_DIR = ROOT / "lib" / "l10n"
IDENTIFIER = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")


def messages(path, errors):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, ValueError) as exc:
        errors.append(f"{path.name}: {exc}")
        return {}
    if not isinstance(data, dict):
        errors.append(f"{path.name}: expected a JSON object")
        return {}
    result = {}
    for key, value in data.items():
        if key.startswith("@"):
            continue
        if not isinstance(value, str):
            errors.append(f"{path.name}: {key} must be a string")
            continue
        result[key] = value
    return result


def placeholders(text):
    """Argument names of an ICU message: `{name}` and `{name, plural, ...}`.

    Plural and select cases (`=1{...}`, `other{...}`) are message text, so
    only the argument that opens each brace group counts; arguments repeated
    inside the cases are collected by recursion.
    """
    found = set()
    i = 0
    while i < len(text):
        if text[i] != "{":
            i += 1
            continue
        depth, j = 1, i + 1
        while j < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[j], 0)
            j += 1
        inner = text[i + 1 : j - 1]
        head, _, rest = inner.partition(",")
        if IDENTIFIER.fullmatch(head.strip()):
            found.add(head.strip())
            if rest:
                # Skip "plural," / "select," and read each case body.
                for body in re.findall(r"\{((?:[^{}]|\{[^{}]*\})*)\}", rest):
                    found |= set(placeholders(body))
        i = j
    return sorted(found)


def main():
    errors = []
    english_path = ARB_DIR / "app_en.arb"
    english = messages(english_path, errors)
    if not english:
        errors.append("app_en.arb: no messages")
    locales = sorted(path for path in ARB_DIR.glob("app_*.arb") if path != english_path)
    for path in locales:
        translated = messages(path, errors)
        missing = sorted(set(english) - set(translated))
        extra = sorted(set(translated) - set(english))
        if missing:
            errors.append(f"{path.name}: missing {', '.join(missing)}")
        if extra:
            errors.append(f"{path.name}: keys not in app_en.arb: {', '.join(extra)}")
        for key in sorted(set(english) & set(translated)):
            expected = placeholders(english[key])
            found = placeholders(translated[key])
            unknown = sorted(set(found) - set(expected))
            if unknown:
                errors.append(f"{path.name}: {key} uses unknown placeholders {unknown}")
            if not translated[key].strip():
                errors.append(f"{path.name}: {key} is empty")
            if "\ufffd" in translated[key]:
                errors.append(f"{path.name}: {key} has a broken character")
    if errors:
        print("\n".join(errors))
        raise SystemExit(f"ARB: {len(errors)} issue(s)")
    print(f"ARB: {len(locales)} locales match app_en.arb ({len(english)} messages)")


if __name__ == "__main__":
    sys.exit(main())
