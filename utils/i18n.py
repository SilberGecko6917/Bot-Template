from pathlib import Path

import yaml

# import ezcord

LANG_DIR = Path(__file__).parent.parent / "lang"


def load_strings(lang: str) -> dict:
    with open(LANG_DIR / f"{lang}.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def load_commands(lang: str) -> dict:
    with open(LANG_DIR / "commands" / f"{lang}.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


i18n_strings = {"de": load_strings("de"), "en": load_strings("en")}
i18n_commands = {"de": load_commands("de"), "en": load_commands("en")}

# ezcord.I18N(i18n_strings, prefer_user_locale=True)
