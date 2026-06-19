from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8633611689:AAFUA8hL2_M7WCQSgjyisaa158jmGDIXTAE"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Inline keyboard (Ye blue buttons banayega)
    keyboard = [
        [InlineKeyboardButton("🔥 Menu", callback_data='menu')],
        [InlineKeyboardButton("👤 Profile", callback_data='profile')],
        [InlineKeyboardButton("⚙️ Settings", callback_data='settings')],
        # 2 columns ke liye (Jaise screenshot mein hai)
        [InlineKeyboardButton("➕ Add Channel", callback_data='add_channel'), 
         InlineKeyboardButton("➕ Add Group", callback_data='add_group')]
    ]

    markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Ab yeh buttons message ke neeche **Blue** dikhenge! 👇",
        reply_markup=markup
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

print("Bot Started...")
app.run_polling()