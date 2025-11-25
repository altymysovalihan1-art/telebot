from pyexpat.errors import messages

import  telebot#сторонний модлуль
from telebot import types
from telebot.types import ReplyKeyboardMarkup

# import random

bot = telebot.TeleBot('8134641527:AAEUHQeqXEgDIbW3ick1dbYZF7-G-4nyMyM')
#
# complimndler(content_types=['text'])
# def set_user(message):
#     if message.text == 'Hi':
#         bot.send_message(message.chat.id, 'кандайсын ')
#     elif message.text == 'Pic':
#         bot.send_photo(message.chat.id, open('media/Вставленное изображение.png', 'rb'))
#     else:
#         bot.send_message(message.chat.id, 'мен сизди тушунбой Атам')
#
# @bot.message_handler(content_types=['photo'])
# def handler_photo(message):
#     # compliments =  random.choice(compliment)
#     bot.send_message(message.chat.id,random.choice(compliment))

# @bot.message_handler(content_types=['text'])
# def handler_photo1(message):
#     if message.ent = [
#     'Бетиндин жармы кана!',
#     'маладес',
#     'каякта журосун'
#     'жон журбойсунбу'
#
# ]

#
# @bot.message_handler(commands=['start'])
# def start(message):
#     t = f'Саламатсызбы, {message.from_user.first_name}!'
#     bot.send_message(message.chat.id, t)
#
# @bot.message_hatext == 'Salam':
#         bot.


# bot.polling(none_stop=True)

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
        bth3 = types.KeyboardButton("вернулис главное меню")
        markup.add(bth1, bth2, bth3)
        bot.send_message(message.chat.id, text="Вы вернулись в главное меню:", reply_markup=markup)
    elif (message.text == "Отвечать на вапросы"):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        bth1 = types.KeyboardButton("ваш создатель бог")
        bth2 = types.KeyboardButton("вы ничего можите")
        bth3 = types.KeyboardButton("Вы вернулись в главное меню:")
        markup.add(bth1, bth2, bth3)
        bot.send_message(message.chat.id, text="вы Вышли лавное меню:", reply_markup=markup)


bot.polling(none_stop=True)
