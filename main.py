import telebot
#
# bot = telebot.TeleBot("8447766685:AAH8T_bCT2ir4M3cqxf0CDYmrre7esi_Wlw")
#
# @bot.message_handler(commands=['start'])
# def start(m):
#     name = m.from_user.first_name
#     bot.send_message(m.chat.id, f"Саламатсызбы, {name}!\nСколько вам лет?")
#
# bot.infinity_polling()
import telebot

bot = telebot.TeleBot("8447766685:AAH8T_bCT2ir4M3cqxf0CDYmrre7esi_Wlw")

@bot.message_handler(commands=['start'])
def start(message):
    name = message.chat.first_name
    bot.send_message(message.chat.id, f"Саламатсызбы, {name}!\nСколько вам лет?")

bot.infinity_polling()


