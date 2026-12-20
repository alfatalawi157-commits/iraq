import sqlite3

conn = sqlite3.connect('bot_data.db')
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY, points INTEGER)')
conn.commit()

from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, ReplyKeyboardMarkup, KeyboardButton

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    cursor.execute('INSERT OR IGNORE INTO users (user_id, points) VALUES
