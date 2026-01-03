import telebot
import os
import random

# Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot('8229117787:AAH4Iax2KEOinTaSD511ntpM8cbXKH5Xoyg')

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот,которрый поможет тебе научиться правильно сортировать отходы. Напиши что-нибудь!")

@bot.message_handler(commands=['what'])
def send_what(message):
    bot.reply_to(message,'Сортировка мусора — это разделение бытовых отходов на разные категории (пластик, стекло, бумага, органика, металл и т. д.) для их последующей переработки или повторного использования, что снижает нагрузку на свалки, экономит природные ресурсы и уменьшает загрязнение окружающей среды, становясь основой для систем раздельного сбора отходов. ')

@bot.message_handler(commands=['sort'])
def send_sort(message):
    bot.reply_to(message, "Синий: Макулатура (бумага, картон) Зеленый: Стекло. Желтый/Оранжевый: Пластик, упаковка, металл.  Коричневый: Пищевые и органические отходы. Черный: Смешанные или неперерабатываемые отходы")


@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")


 
    
bot.polling()
