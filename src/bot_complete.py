import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import requests
import base

API_URL = "http://127.0.0.1:8000"

bot = telebot.TeleBot(base.TOKEN)


@bot.message_handler(commands=["start"])
def start(message):
    text = """
سلام 👋

من ربات جستجوی شغل هستم.

دستورهای موجود:
/help
/latest
/stats

یا نام شغل موردنظر را ارسال کنید.
مثال:
python
django
frontend
"""
    bot.send_message(message.chat.id, text)


@bot.message_handler(commands=["help"])
def help_command(message):
    text = """
راهنما:

/latest -> نمایش آخرین آگهی ها
/stats -> نمایش آمار
/help -> راهنما

همچنین می‌توانید نام یک شغل را ارسال کنید.
"""
    bot.send_message(message.chat.id, text)


@bot.message_handler(commands=["stats"])
def stats(message):
    try:
        data = requests.get(f"{API_URL}/stats").json()

        bot.send_message(message.chat.id,f"تعداد کل آگهی ها: {data['total_items']}")
    except:
        bot.send_message(message.chat.id,"خطا در ارتباط با API")


@bot.message_handler(commands=["latest"])
def latest(message):
    try:
        data = requests.get(f"{API_URL}/items").json()

        for item in data[:5]:
            keyboard = InlineKeyboardMarkup()
            keyboard.add(InlineKeyboardButton("مشاهده جزئیات",callback_data=f"job_{item['id']}"))

            bot.send_message(message.chat.id,item["title"],reply_markup=keyboard)

    except:
        bot.send_message(message.chat.id, "خطا در دریافت اطلاعات")


@bot.callback_query_handler(func=lambda call: call.data.startswith("job_"))
def show_details(call):
    try:
        item_id = int(call.data.split("_")[1])

        item = requests.get(f"{API_URL}/item/{item_id}").json()

        text = f"""
عنوان:
{item['title']}

لینک:
{item['link']}
"""

        bot.edit_message_text(text,call.message.chat.id,call.message.message_id)

    except:
        bot.answer_callback_query(call.id,"خطا در دریافت اطلاعات")


@bot.message_handler(func=lambda message: True)
def search(message):
    try:
        data = requests.get(f"{API_URL}/items").json()

        found = False

        for item in data:
            if message.text.lower() in item["title"].lower():
                found = True

                keyboard = InlineKeyboardMarkup()
                keyboard.add(InlineKeyboardButton("جزئیات",callback_data=f"job_{item['id']}"))

                bot.send_message(message.chat.id,item["title"],reply_markup=keyboard)

        if not found:
            bot.send_message(message.chat.id,"موردی پیدا نشد.")

    except:
        bot.send_message(message.chat.id,"خطا در ارتباط با API")


bot.infinity_polling()