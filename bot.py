from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import random
import os

TOKEN = os.getenv("BOT_TOKEN")

katilimcilar = set()

async def katil(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kullanici = update.effective_user
    katilimcilar.add(kullanici.id)
    await update.message.reply_text("Çekilişe katıldınız!")

async def cekilis(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not katilimcilar:
        await update.message.reply_text("Katılımcı yok.")
        return

    kazanan = random.choice(list(katilimcilar))
    await update.message.reply_text(f"Kazanan: {kazanan}")

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("katil", katil))
app.add_handler(CommandHandler("cekilis", cekilis))

app.run_polling()
