from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
from flask import Flask
from threading import Thread

# ======= Настройки бота =======
TOKEN = "8423565164:AAHDzF1o5y0wPjqPN0VD6_pzxP4Xrgq4c7w"

# ID групп
SOURCE_CHAT_ID = -1002868529964   # группа А
DEST_CHAT_ID = -1002852429726     # группа Б

# Хэштеги и соответствующие топики
TOPICS_MAPPING = {
    "#небезпека": {SOURCE_CHAT_ID: 312, DEST_CHAT_ID: 226},
    "#скарга":    {SOURCE_CHAT_ID: 452, DEST_CHAT_ID: 227},
    "#апеляція":  {SOURCE_CHAT_ID: 8,   DEST_CHAT_ID: 228}
}

# ======= Логика пересылки сообщений =======
async def forward_only(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    text = update.message.text.lower()
    for tag, chat_map in TOPICS_MAPPING.items():
        if tag in text and update.message.chat_id in chat_map:
            dest_topic = chat_map[DEST_CHAT_ID]
            await update.message.forward(chat_id=DEST_CHAT_ID, message_thread_id=dest_topic)
            break  # переслали, больше не проверяем

# ======= Мини-сервер для keep-alive =======
app_web = Flask('')

@app_web.route('/')
def home():
    return "Bot is running!"

def run():
    app_web.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# ======= Запуск бота =======
def main():
    keep_alive()  # старт мини-сервера
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.ALL, forward_only))
    app.run_polling()

if __name__ == "__main__":
    main()
