import discord
import ezcord

from utils import env

# from utils.i18n import i18n_commands


class Bot(ezcord.Bot):
    def __init__(self):
        super().__init__(
            intents=discord.Intents.all(),
            error_webhook_url=env.ERROR_WEBHOOK_URL,
            language="en",
            default_language="en",
            default_command_contexts={discord.InteractionContextType.guild},
            default_command_integration_types={discord.IntegrationType.guild_install},
        )

        self.load_cogs()
        # self.localize_commands(i18n_commands)
        self.add_status_changer(
            [
                "{user_count} Users",
                "{guild_count} Guilds",
            ]
        )
