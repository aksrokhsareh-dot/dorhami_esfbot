from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "YOUR_TOKEN_HERE"

chats = {}  # {chat_id: {"message_id": int, "participants": []}}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id

    keyboard = [[InlineKeyboardButton("🔵 اعلام حضور", callback_data="join")]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    sent = await update.message.reply_text("برای اعلام حضور دکمه زیر را بزنید:", reply_markup=reply_markup)

    # ذخیره اطلاعات چت
    chats[chat_id] = {"message_id": sent.message_id, "participants": []}

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user = query.from_user
    chat_id = query.message.chat.id

    await query.answer()

    if chat_id not in chats:
        return

    if user.full_name not in chats[chat_id]["participants"]:
        chats[chat_id]["participants"].append(user.full_name)

    text = "📝 *لیست شرکت‌کنندگان:*\n\n"
    for i, name in enumerate(chats[chat_id]["participants"], start=1):
        text += f"{i}. {name}\n"

    await context.bot.edit_message_text(
        chat_id=chat_id,
        message_id=chats[chat_id]["message_id"],
        text=text,
        parse_mode="Markdown"
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

app.run_polling()
