import  telebot #сторонний модлуль
from telebot import types

bot = telebot.TeleBot('8134641527:AAEUHQeqXEgDIbW3ick1dbYZF7-G-4nyMyM')


@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    bth1 = types.KeyboardButton('Поздроватся')
    bth2 = types.KeyboardButton('Задать вапрос')
    markup.add(bth1, bth2)
    bot.send_message(message.chat.id, text="Выберите кропки ниже!", reply_markup=markup)


@bot.message_handler(content_types=['text'])
def func(message):
    if (message.text == "Поздороватся"):
        bot.send_message(message.chat.id, text=f"Привет... {message.from_user.first_name
        } Я помошник ментора")

    elif (message.text == "Задать вапрос"):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        bth1 = types.KeyboardButton("Кто мой создатель")
        bth2 = types.KeyboardButton("Что я могу?")
        bth3 = types.KeyboardButton("Вернутся в главную меню")
        markup.add(bth1, bth2, bth3)
        bot.send_message(message.chat.id, text="Выбери вопрос", reply_markup=markup)
    elif (message.text == "Вернутся в главное меню!"):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        bth1 = types.KeyboardButton("Поздороватся")
        bth2 = types.KeyboardButton("Задать вапрос?")
        markup.add(bth1, bth2)
        bot.send_message(message.chat.id, text="Вы вернулись в главное меню:", reply_markup=markup)
    elif (message.text == "Отвечать на вапросы"):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        bth1 = types.KeyboardButton("ваш создатель бог")
        bth2 = types.KeyboardButton("вы ничего можите")
        bth3 = types.KeyboardButton("Вы вернулись в главное меню:")
        markup.add(bth1, bth2, bth3)

bot.polling(none_stop=True)