from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)
import random
import os

TOKEN = os.getenv("BOT_TOKEN")

# Katılımcılar
katilimcilar = {}

async def baslat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎉 Çekilişe Katıl", callback_data="katil")]
    ]

    await update.message.reply_text(
        f"🎁 Çekiliş Başladı!\n\n👥 Katılımcı Sayısı: {len(katilimcilar)}",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )

async def katil_buton(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user = query.from_user

    username = (
        f"@{user.username}"
        if user.username
        else user.first_name
    )

    if user.id in katilimcilar:
        await query.answer(
            "Zaten çekilişe katıldınız.",
            show_alert=True,
        )
        return

    katilimcilar[user.id] = username

    await query.answer(
        "Çekilişe başarıyla katıldınız!",
        show_alert=True,
    )

async def cekilis(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(katilimcilar) == 0:
        await update.message.reply_text(
            "Katılımcı bulunamadı."
        )
        return

    kazanan_sayisi = 1

    if context.args:
        try:
            kazanan_sayisi = int(context.args[0])
        except:
            pass

    kazanan_sayisi = min(
        kazanan_sayisi,
        len(katilimcilar)
    )

    kazananlar = random.sample(
        list(katilimcilar.values()),
        kazanan_sayisi,
    )

    mesaj = "🏆 KAZANANLAR 🏆\n\n"

    for i, k in enumerate(kazananlar, start=1):
        mesaj += f"{i}. {k}\n"

    await update.message.reply_text(mesaj)

async def katilimci_sayisi(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"👥 Katılımcı Sayısı: {len(katilimcilar)}"
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("baslatcekilis", baslat))
app.add_handler(CommandHandler("cekilis", cekilis))
app.add_handler(CommandHandler("say", katilimci_sayisi))
app.add_handler(
    CallbackQueryHandler(
        katil_buton,
        pattern="katil",
    )
)

app.run_polling()
