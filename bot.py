import sqlite3
conn = sqlite3.connect('bot_data.db')
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY, points INTEGER DEFAULT 0)')
conn.commit()
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
      user_id = update.effective_user.id
      cursor.execute('INSERT OR IGNORE INTO users (user_id, points) VALUES (?, 0)', (user_id,))
conn.commit()
      await context.bot.send_message(chat_id=update.effective_chat.id, text="I'm a bot, please talk to me!")
      
if __name__ == '__main__':
      application = ApplicationBuilder().token('9202962720:AAGq66UlZ4ax80qY3ooKsf_skmEc3ETe17E').build()

      start_handler = CommandHandler('start', start)

application.add_handler(start_handler)
application.run_polling()
