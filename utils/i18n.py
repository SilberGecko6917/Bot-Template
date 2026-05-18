import yaml


def load_strings(lang: str) -> dict:
    with open(f"lang/{lang}.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_commands(lang: str) -> dict:
    with open(f"lang/commands/{lang}.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


i18n_strings = {"de": load_strings("de"), "en": load_strings("en")}
i18n_commands = {"de": load_commands("de"), "en": load_commands("en")}

# ezcord.I18N(i18n_strings, prefer_user_locale=True)
