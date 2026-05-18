import ezcord

from utils.bot import Bot

ezcord.set_log(console=True, log_format=ezcord.LogFormat.color_level_time)


class TheBot(Bot):
    def __init__(self):
        super().__init__()


bot = TheBot()

if __name__ == "__main__":
    bot.run()
