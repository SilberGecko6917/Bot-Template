import discord
import ezcord


class Ping(ezcord.Cog):
    @discord.slash_command(description="Show the latency of the bot")
    async def ping(self, ctx: ezcord.EzContext):
        await ctx.respond(f"Pong! {self.bot.latency * 1000:.0f} ms")


def setup(bot: ezcord.Bot):
    bot.add_cog(Ping(bot))
