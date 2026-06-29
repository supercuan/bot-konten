from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes
)

from dotenv import load_dotenv
from content_engine import generate_3_contents
import os

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✅ Auto Content Generator Aktif"
    )


async def tiga_konten(update: Update, context: ContextTypes.DEFAULT_TYPE):

    hasil = generate_3_contents()

    await update.message.reply_text(
        hasil
    )


def main():

    app = (
        ApplicationBuilder()
        .token(BOT_TOKEN)
        .build()
    )

    app.add_handler(
        CommandHandler("start", start)
    )

    app.add_handler(
        CommandHandler("3konten", tiga_konten)
    )

    print("BOT RUNNING...")

    app.run_polling()


if __name__ == "__main__":
    main()