import os
import ptbot

from dotenv import load_dotenv
from pytimeparse import parse


def reply(chat_id, text, bot):
    waiting_time = parse(text)
    bot.send_message(chat_id, "Запускаю таймер")
    message_id = bot.send_message(chat_id, "Запускаю таймер")
    bot.create_countdown(
        waiting_time,
        notify,
        chat_id=chat_id,
        message_id=message_id,
        waiting_time=waiting_time,
        bot=bot,
    )
    bot.create_timer(waiting_time, end_reply, chat_id=chat_id, bot=bot)


def render_progressbar(
    total, iteration, prefix="", suffix="", length=30, fill="█", zfill="░"
):
    iteration = min(total, iteration)
    percent = "{0:.1f}"
    percent = percent.format(100 * (iteration / float(total)))
    filled_length = int(length * iteration // total)
    pbar = fill * filled_length + zfill * (length - filled_length)
    return "{0} |{1}| {2}% {3}".format(prefix, pbar, percent, suffix)


def notify(secs_left, chat_id, message_id, waiting_time, bot):
    passed_time = waiting_time - secs_left
    progressbar = render_progressbar(waiting_time, passed_time)
    update_message = f"Осталось {secs_left} секунд \n {progressbar}"
    bot.update_message(
        chat_id,
        message_id,
        update_message,
    )


def end_reply(chat_id, bot):
    bot.send_message(chat_id, "Время вышло")


def main():
    load_dotenv("tg_bot.env")
    TG_TOKEN = os.environ.get("TG_TOKEN")
    bot = ptbot.Bot(TG_TOKEN)
    bot.reply_on_message(reply, bot=bot)
    bot.run_bot()


if __name__ == "__main__":
    main()
