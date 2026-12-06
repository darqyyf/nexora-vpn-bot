import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 Добро пожаловать в Nexora VPN!\n\n"
        "🌐 Надёжный VPN нового поколения.\n\n"
        "Выбери действие:\n"
        "/plans — Тарифы\n"
        "/help — Помощь"
    )


async def plans(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💎 Тарифы Nexora VPN\n\n"
        "Скоро здесь появятся доступные тарифы!"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📩 Поддержка Nexora VPN\n"
        "Мы скоро будем на связи!"
    )


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is not configured")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("plans", plans))
    app.add_handler(CommandHandler("help", help_command))

    print("Nexora VPN Bot started!")
    app.run_polling()


if __name__ == "__main__":
    main()
