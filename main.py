import telebot
from google import generativeai as genai

BOT_TOKEN = "8700258325:AAH4laGbdXiSvoV5Xm3L5zk_utYS8aRULH4"
GEMINI_KEY = "AIzaSyBpRxPpNte2BHDfmI5tadxpzsSPNakYAO8"

genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(func=lambda m: True)
def chat(message):
    try:
        response = model.generate_content(message.text)
        bot.reply_to(message, response.text)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    bot.infinity_polling()
