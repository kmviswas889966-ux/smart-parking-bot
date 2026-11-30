from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "9204880500:AAECoItcHm_SIK6dCGf_6TY7o3zj8eDWhhs"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        """🚗 SMART PARKING SYSTEM

Welcome!

Available Commands:

/status - View all cities
/tirupati - Tirupati Parking
/bangalore - Bangalore Parking
/hyderabad - Hyderabad Parking
/chennai - Chennai Parking
"""
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        """🚗 SMART PARKING STATUS

📍 Tirupati
Free: 25
Occupied: 15

📍 Bangalore
Free: 120
Occupied: 80

📍 Hyderabad
Free: 75
Occupied: 45

📍 Chennai
Free: 60
Occupied: 40
"""
    )

async def tirupati(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📍 Tirupati\n✅ Free Slots: 25\n❌ Occupied: 15"
    )

async def bangalore(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📍 Bangalore\n✅ Free Slots: 120\n❌ Occupied: 80"
    )

async def hyderabad(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📍 Hyderabad\n✅ Free Slots: 75\n❌ Occupied: 45"
    )

async def chennai(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📍 Chennai\n✅ Free Slots: 60\n❌ Occupied: 40"
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("status", status))
app.add_handler(CommandHandler("tirupati", tirupati))
app.add_handler(CommandHandler("bangalore", bangalore))
app.add_handler(CommandHandler("hyderabad", hyderabad))
app.add_handler(CommandHandler("chennai", chennai))

app.run_polling()
