import sqlite3
conn = sqlite3.connect('bot_data.db')
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY, points INTEGER)')
conn.commit()
from telegram import Update, ReplyKeyboardMarkup
​from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, KeyboardButton
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, ReplyKeyboardMarkup, KeyboardButton

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    cursor.execute('INSERT OR IGNORE INTO users (user_id, points) VALUES (?, 0)', (user_id,))
    conn.commit()
    keyboard = [[KeyboardButton('نقاطي')]]
    await context.bot.send_message(
        chat_id=user_id,
        text='Welcome',
        reply_markup=ReplyKeyboardMarkup(keyboard)
    )

async def add_ad(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    cursor.execute('UPDATE users SET points = points + 10 WHERE user_id = ?', (user_id,))
    conn.commit()
    await update.message.replace_text('https://www.instagram.com/4dd7?cnvx=MWJmc2U4eHRSZnVucA== تم إضافة النقاط')

if __name__ == '__main__':
    application = ApplicationBuilder().token('YOUR_TOKEN_HERE').build()
    
    start_handler = CommandHandler('start', start)
    watch_handler = CommandHandler('watch', add_ad)
    application.add_handler(start_handler)
    application.add_handler(watch_handler)
    application.run_polling()
