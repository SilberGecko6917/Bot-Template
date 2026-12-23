# Bot-Template

A small Discord bot template based on [py-cord](https://github.com/Pycord-Development/pycord) and
[ezcord](https://github.com/tibue99/ezcord).

## Python versions

Each supported Python version has its own branch. `main` uses Python 3.14.

| Python | Branch        | py-cord                                                       |
|--------|---------------|---------------------------------------------------------------|
| 3.12   | `python-3.12` | 2.8.1                                                         |
| 3.13   | `python-3.13` | 2.8.1                                                         |
| 3.14   | `python-3.14` | 2.8.1                                                         |
| 3.15   | `python-3.15` | development version, as no py-cord release supports 3.15 yet  |

## Setup

1. Clone the branch for your Python version. When using GitHub's **Use this template** button, select
   **Include all branches** if you need a branch other than `main`.

   ```sh
   git clone -b python-3.14 https://github.com/SilberGecko6917/Bot-Template.git
   cd Bot-Template
   ```

2. Create a virtual environment with the same Python version and install the dependencies. Python 3.15
   also needs [Git](https://git-scm.com) for this step.

   ```sh
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and insert your bot token. `ERROR_WEBHOOK_URL` is optional. Error
   reports contain tracebacks and user names, so use a private channel.
4. Enable all **Privileged Gateway Intents** for your bot in the
   [Discord Developer Portal](https://discord.com/developers/applications).
5. Start the bot with `python main.py`.

## Structure

| Path             | Content                                                      |
|------------------|--------------------------------------------------------------|
| `cogs/`          | Commands and events, every file in here is loaded on startup |
| `utils/bot.py`   | Bot settings (intents, language, status)                     |
| `lang/`          | Translations for messages                                    |
| `lang/commands/` | Translations for command names and descriptions              |

Translations are disabled by default. To enable them, uncomment the lines in `utils/i18n.py` and
`utils/bot.py`.

## Development

```sh
pip install -r requirements-dev.txt
prek install          # run all checks before each commit
prek run --all-files  # run all checks now
```

## License

[MIT](LICENSE)
