from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Yahan quotes ke andar apna fresh token paste karein
TOKEN  = "9078376258:AAE5KLNI--PoRl8BjbOvYik-ArLncb-Yrvo"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    await update.message.reply_text(f"Bot chal gaya! Aap ki Chat ID: {chat_id}")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("Bot chal raha hai... Telegram par /start dabayein.")
app.run_polling()