import telebot
import requests

TOKEN = "8519253912:AAEJhh1dPYizPPidcpdNwSDB5PhlVaE7TzI"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Hello!\n/dollar - Dollar price\n/euro - Euro price")

@bot.message_handler(commands=['dollar'])
def dollar(message):
    r = requests.get("https://api.exchangerate-api.com/v4/latest/USD")
    data = r.json()
    price = data["rates"]["MAD"]
    bot.reply_to(message, f"1 USD = {price} MAD")

@bot.message_handler(commands=['euro'])
def euro(message):
    r = requests.get("https://api.exchangerate-api.com/v4/latest/EUR")
    data = r.json()
    price = data["rates"]["MAD"]
    bot.reply_to(message, f"1 EUR = {price} MAD")

bot.polling()
