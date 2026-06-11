import telebot
from config import TOKEN
import random
import os
import requests


bot = telebot.TeleBot(TOKEN)
memes = os.listdir('images')

@bot.message_handler(commands=['start'])
def hello(message):
    bot.reply_to(message, "Hi, I can send memes just type /meme")

@bot.message_handler(commands=['meme'])
def meme(message):
    choice_meme = random.choice(memes)
    with open(f"images/{choice_meme}", "rb") as f:
        bot.send_photo(message.chat.id, f)


def get_duck_image_url():    
        url = 'https://random-d.uk/api/random'
        res = requests.get(url)
        data = res.json()
        return data['url']
    
    
@bot.message_handler(commands=['duck'])
def duck(message):
    '''По команде duck вызывает функцию get_duck_image_url и отправляет URL изображения утки'''
    image_url = get_duck_image_url()
    bot.reply_to(message, image_url)
    

bot.polling()