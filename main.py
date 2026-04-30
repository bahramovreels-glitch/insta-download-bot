import telebot
import instaloader

import os
TOKEN = os.getenv("8786642098:AAGHEmBMKv1vlzgS_2eRtQocmiZ2tlX25Po")

bot = telebot.TeleBot(TOKEN)
L = instaloader.Instaloader()

@bot.message_handler(commands=['start'])
def start(m):
    bot.reply_to(m, "Instagram video linkini yuboring.")

@bot.message_handler(func=lambda m: True)
def download_video(m):
    try:
        url = m.text.strip()
        shortcode = url.split("/")[-2]
        post = instaloader.Post.from_shortcode(L.context, shortcode)

        if post.is_video:
            L.download_post(post, target="downloads")
            for file in os.listdir("downloads"):
                if file.endswith(".mp4"):
                    with open(f"downloads/{file}", "rb") as v:
                        bot.send_video(m.chat.id, v)
                    os.remove(f"downloads/{file}")
        else:
            bot.reply_to(m, "Bu postda video yo'q")
    except:
        bot.reply_to(m, "Xatolik yuz berdi")

bot.polling(none_stop=True)