import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Салом! Боти ман фаъол аст."
    )

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.text:
        await update.message.reply_text(update.message.text)

def main():
    token = os.environ.get("BOT_TOKEN")
    secret = os.environ.get("WEBHOOK_SECRET")
    render_url = os.environ.get("RENDER_EXTERNAL_URL")
    port = int(os.environ.get("PORT", "10000"))

    if not token or not secret or not render_url:
        print("Missing BOT_TOKEN, WEBHOOK_SECRET or RENDER_EXTERNAL_URL")
        return

    webhook_path = secret
    webhook_url = f"{render_url.rstrip('/')}/{webhook_path}"

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, echo)
    )

    print("Starting Telegram webhook...")
    app.run_webhook(
        listen="0.0.0.0",
        port=port,
        url_path=webhook_path,
        webhook_url=webhook_url,
        secret_token=secret,
    )

if __name__ == "__main__":
    main()
