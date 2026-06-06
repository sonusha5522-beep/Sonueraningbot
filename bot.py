import telebot

TOKEN = "8376733694:AAFnt5CJO1TztZQqApQI-8IOAXCqI6qKgo4"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Bot chal raha hai!")

bot.infinity_polling()
