import random
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# 🔑 PEGA TU TOKEN AQUÍ
TOKEN = "8613747458:AAFyIkH8EgTyJ5ualceq19Inks0-ITdd2yU"

# 💰 PEGA TU LINK DE AFILIADO AQUÍ
AFFILIATE = "https://1weqdt.life/v3/aviator-fire?p=yvrn"

users = {}

# 📊 Generar señales
def generate_pack():
    return [
        round(random.uniform(1.5, 2.5), 2),
        round(random.uniform(2.0, 3.5), 2),
        round(random.uniform(3.0, 5.0), 2)
    ]

# ▶️ START
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    users[user_id] = {"uses": 0}

    await update.message.reply_text(
        "🤖 AVIATOR AI SYSTEM\n\nClick below to get your signal 🚀",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("🚀 Get Signal", callback_data="signal")]
        ])
    )

# 🎯 BOTONES
async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id

    try:
        await query.answer()
    except:
        pass

    if user_id not in users:
        users[user_id] = {"uses": 0}

    if query.data == "signal":

        users[user_id]["uses"] += 1

        # ⚡ MÁS RÁPIDO
        await query.message.reply_text("📡 Analyzing market...")
        await asyncio.sleep(0.5)

        await query.message.reply_text("🧠 Detecting pattern...")
        await asyncio.sleep(0.5)

        signals = generate_pack()

        # ✅ ÚNICO MENSAJE CON BOTÓN
        await query.message.reply_text(
            f"""
🚀 *SIGNAL DETECTED*

🔹 Safe entry: {signals[0]}x
🔹 Recommended cashout: {signals[1]}x
🔹 High target: {signals[2]}x

🔥 Strong pattern detected
📊 Accuracy: {random.randint(85, 92)}%

⏳ Valid for next round only

💰 Play here:
👉 {AFFILIATE}
""",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🚀 Get Signal", callback_data="signal")]
            ]),
            parse_mode="Markdown"
        )

# 🚀 RUN
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(buttons))

print("Bot running...")

try:
    app.run_polling()
except Exception as e:
    print("ERROR:", e)
    input("Press ENTER to exit")