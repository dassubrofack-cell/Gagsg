from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# 🔑 अपना BOT TOKEN यहां डालो
BOT_TOKEN = "8216669736:AAH0E7yt7HAijWCBidkz77x4SVzof45V81w"

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["🔎 Enter Number"],
        ["ℹ️ Help"]
    ]

    reply_markup = ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True,
        one_time_keyboard=False
    )

    await update.message.reply_text(
        "👋 Welcome!\nनीचे button दबाओ 👇",
        reply_markup=reply_markup
    )

# Button / text handle
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "🔎 Enter Number":
        await update.message.reply_text("📱 कृपया अपना नंबर भेजो")

    elif text == "ℹ️ Help":
        await update.message.reply_text("🆘 यह एक demo Telegram bot है")

    else:
        await update.message.reply_text(f"आपने लिखा: {text}")

# Main function
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()