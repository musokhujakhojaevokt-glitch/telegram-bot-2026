import os
import threading
import telebot
from flask import Flask

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Салом! Бот фаъол шуд ✅")

@bot.message_handler(commands=['help'])
def help(message):
    bot.reply_to(message, "Бот фаъол аст.")

@app.route("/")
def home():
    return "TCHK MINES BOT READY"


def run_bot():
    bot.infinity_polling()

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    print("TELEGRAM BOT STARTED")
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )

