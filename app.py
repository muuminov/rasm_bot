import os
import telebot
from diffusers import StableDiffusionPipeline
import torch
import time

# Secret'dan tokenni olish
TOKEN = os.environ.get("TOKEN")
bot = telebot.TeleBot(TOKEN)

# Modelni yuklash (Xotirani tejash uchun float32)
print("Model yuklanyapti...")
pipe = StableDiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5", torch_dtype=torch.float32)
pipe.to("cpu")
print("Model tayyor!")

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Salom! Men AI rasm chizuvchi botman. Rasm mavzusini yozing (Inglizcha tavsiya etiladi).")

@bot.message_handler(func=lambda message: True)
def generate(message):
    msg = bot.reply_to(message, "Rasm chizishni boshladim (taxminan 30-60 soniya)... 🎨")
    try:
        image = pipe(message.text).images[0]
        image.save("result.png")
        with open("result.png", "rb") as photo:
            bot.send_photo(message.chat.id, photo)
    except Exception as e:
        bot.reply_to(message, f"Xatolik yuz berdi: {e}")

# Tarmoq xatolarini yengish uchun doimiy sikl
while True:
    try:
        print("Bot ishga tushdi...")
        bot.polling(none_stop=True, interval=2, timeout=60)
    except Exception as e:
        print(f"Ulanishda xato: {e}. 15 soniyadan keyin qayta urinamiz...")
        time.sleep(15)