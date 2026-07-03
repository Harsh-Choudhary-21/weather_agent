import os

from dotenv import load_dotenv

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

from agents.hermes_agent import HermesAgent

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
hermes = HermesAgent()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Weather Prediction Agent is online!" \
        "\n-Powered by Hermes and OpenRouter API" 
    )


async def echo(update, context):
    text = update.message.text

    response = await hermes.ask(text)

    await update.message.reply_text(response)


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

print("Bot is thinking...")

app.run_polling()