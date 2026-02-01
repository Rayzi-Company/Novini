from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes, CommandHandler

TOKEN = "8507015424:AAEtOalrIQmm7G2CsSoIICDGmeGLZkfEgS4"
ADMIN_ID = 8192800812

# Автовідповідь при старті / запуску
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привіт, якщо у тебе є новина, просто відправ її мені і я якнайшвидше її опублікую."
    )

# Функція для пересилки всіх повідомлень адміну
async def forward(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        await context.bot.forward_message(
            chat_id=ADMIN_ID,
            from_chat_id=update.message.chat_id,
            message_id=update.message.message_id
        )
        await update.message.reply_text("Ваше повідомлення доставлено ✅")
    except Exception as e:
        print("Помилка:", e)

# Створюємо додаток
app = ApplicationBuilder().token(TOKEN).build()

# Обробник команди /start
app.add_handler(CommandHandler("start", start))

# Обробник всіх інших повідомлень
app.add_handler(MessageHandler(filters.ALL, forward))

print("Бот запущено ✅")
app.run_polling()
